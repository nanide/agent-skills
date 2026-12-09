import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import urlsplit
import zipfile

from markdown_it import MarkdownIt

SOURCE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SOURCE / "scripts"))
import package_plugin as package_cli


class StandalonePackageTests(unittest.TestCase):
    @unittest.skipUnless((SOURCE / ".git").exists(), "Building the release requires a Git checkout")
    def test_relocated_marketplace_sources_reach_their_workflows_and_adapter(self):
        providers = (
            ("codex", "Codex", ".agents/plugins/marketplace.json", ".codex-plugin/plugin.json"),
            ("cursor", "Cursor", ".cursor-plugin/marketplace.json", ".cursor-plugin/plugin.json"),
            ("claude", "Claude Code", ".claude-plugin/marketplace.json", ".claude-plugin/plugin.json"),
        )
        with tempfile.TemporaryDirectory() as directory:
            workspace = Path(directory).resolve()
            archive = package_cli.write_package(package_cli.collect_package(SOURCE), workspace / "release")
            with zipfile.ZipFile(archive) as release:
                manifests = [name for name in release.namelist() if Path(name).name == "plugin.json"]
                self.assertCountEqual(manifests, [provider[3] for provider in providers])
                for name in json.loads((SOURCE / "skill-names.json").read_text()).values():
                    member = f"skills/{name}/SKILL.md"
                    self.assertEqual(release.read(member), (SOURCE / member).read_bytes())
                self.assertFalse(any(name.endswith("/agents/openai.yaml") for name in release.namelist()))
                for provider, _, _, _ in providers:
                    release.extractall(workspace / provider)
            shutil.rmtree(archive.parent)

            for provider, label, catalog_path, manifest_path in providers:
                with self.subTest(provider=provider):
                    relocated = workspace / provider
                    catalog = json.loads((relocated / catalog_path).read_text())
                    entry, = catalog["plugins"]
                    source = entry["source"]
                    if isinstance(source, dict):
                        source = source["path"]
                    plugin = (relocated / source).resolve(strict=True)
                    self.assertEqual(plugin, relocated)
                    manifest = json.loads((plugin / manifest_path).read_text())
                    self.assertEqual(f"{manifest['name']}@{catalog['name']}", "nanide@nanide")

                    public = ("mode", "goal", "audit", "help", "setup")
                    if provider == "cursor":
                        self.assertEqual(manifest["skills"], [])
                        self.assertFalse((plugin / "skills/cursor").exists())
                        commands = [f"./providers/cursor/commands/nanide-{name}.md" for name in public]
                        self.assertEqual(manifest["commands"], commands)
                        for name, command in zip(public, commands):
                            text = (plugin / command).read_text().replace("${CURSOR_PLUGIN_ROOT}", str(plugin))
                            self.assertIn(str(plugin / "skills" / name / "SKILL.md"), text)
                    else:
                        paths = entry["skills"] if provider == "claude" else manifest["skills"]
                        self.assertCountEqual(paths, [f"./skills/{name}" for name in public])
                        for path in paths:
                            self.assertTrue((plugin / path / "SKILL.md").is_file())

                    index = plugin / "providers/README.md"
                    for skill in ("mode", "setup", "goal"):
                        workflow = plugin / "skills" / skill / "SKILL.md"
                        self.assertEqual(package_cli.skills.frontmatter(workflow)["name"], skill)
                        self.assertIn(index, self.local_links(workflow))
                    helper = plugin / "skills/how/SKILL.md"
                    self.assertIn(helper, self.local_links(plugin / "skills/mode/SKILL.md"))
                    self.assertEqual(package_cli.skills.frontmatter(helper)["name"], "how")

                    target, = re.findall(rf"^\| {label} \| \[[^]]+\]\(([^)]+)\)", index.read_text(), re.MULTILINE)
                    adapter = (index.parent / target).resolve(strict=True)
                    self.assertEqual(adapter, plugin / "providers" / provider / "README.md")
                    self.assertEqual(adapter.read_bytes(), (SOURCE / "providers" / provider / "README.md").read_bytes())

                    defaults = plugin / "agent-config.json"
                    self.assertIn(defaults, self.local_links(index))
                    self.assertEqual(package_cli.skills.config(defaults), {
                        "default_model": "inherit-parent", "roles": {}, "panel_size": 2,
                    })

                    result = subprocess.run(
                        [sys.executable, plugin / "scripts/skills.py", "validate"],
                        cwd=plugin, capture_output=True, text=True,
                    )
                    self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def local_links(self, document):
        targets = set()
        for token in MarkdownIt().parse(document.read_text()):
            for child in token.children or []:
                if child.type == "link_open":
                    url = urlsplit(child.attrGet("href"))
                    if url.path and not (url.scheme or url.netloc):
                        targets.add((document.parent / url.path).resolve())
        return targets


class PackageTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.base = Path(self.temporary.name)
        self.root = self.base / "checkout"
        self.root.mkdir()
        self.git("init", "--quiet")
        identity = {"name": "nanide", "version": "0.2.0"}
        public = [f"./skills/{name}" for name in package_cli.skills.ENTRY_POINTS]
        self.write_json(".codex-plugin/plugin.json", {
            **identity, "skills": public,
            "interface": {"logo": "./assets/icon.svg", "composerIcon": "./assets/icon.svg"},
        })
        self.write_json(".cursor-plugin/plugin.json", {
            **identity, "skills": [],
            "commands": [f"./providers/cursor/commands/nanide-{name}.md" for name in package_cli.skills.ENTRY_POINTS],
        })
        self.write_json(".claude-plugin/plugin.json", identity)
        for path in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json", ".cursor-plugin/marketplace.json"):
            source = {"source": "local", "path": "./"} if path.startswith(".agents/") else "./"
            catalog = {"name": "nanide", "plugins": [{"name": "nanide", "source": source}]}
            if path.startswith(".agents/"):
                catalog["plugins"][0]["policy"] = {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}
            else:
                catalog["owner"] = {"name": "Maintainer"}
            if path.startswith(".claude-plugin/"):
                catalog["plugins"][0]["skills"] = public
            self.write_json(path, catalog)
        self.write("assets/icon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32"/></svg>\n')
        self.write("skills/mode/SKILL.md", "---\nname: mode\ndescription: Test skill.\n---\n\n[Helper](references/pr-titles.md)\n")
        self.write("skills/mode/scripts/check-plan.mjs", "export {};\n")
        for name in ("pr-titles.md", "pr-descriptions.md", "pr-metadata.md"):
            self.write(f"skills/mode/references/{name}", "# Reference\n")
        self.write("README.md", "# Test collection\n\n[Skill](skills/mode/SKILL.md)\n")
        self.write("LICENSE", "MIT\n")
        self.write("prompts/example.md", "# Prompt\n")
        self.write("docs/example.md", "[Prompt](../prompts/example.md)\n")
        self.write("requirements.txt", (SOURCE / "requirements.txt").read_text())
        self.write_json("agent-config.json", {"default_model": "inherit-parent", "roles": {}, "panel_size": 2})
        for name in package_cli.skills.ENTRY_POINTS:
            if name != "mode":
                self.write(f"skills/{name}/SKILL.md", f"---\nname: {name}\ndescription: Test skill.\n---\n")
        self.write_json("skill-names.json", {f"poteto-{name}": name for name in package_cli.skills.ENTRY_POINTS})
        package_cli.skills.generate_launchers(self.root)
        self.write_json("upstream.json", {"source": "https://example.com/upstream", "commit": "b" * 40})
        for name in ("package_plugin.py", "skills.py", "plugin.schema.json"):
            self.write(f"scripts/{name}", (SOURCE / "scripts" / name).read_text())
        self.git("add", ".")

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.root), *args], check=True, capture_output=True, text=True)

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path

    def write_json(self, name, value):
        return self.write(name, json.dumps(value) + "\n")

    def run_cli(self, *args, success=True):
        result = subprocess.run(
            [sys.executable, str(self.root / "scripts/package_plugin.py"), *args],
            capture_output=True, text=True, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
        )
        self.assertEqual(result.returncode, 0 if success else 1, result.stdout + result.stderr)
        return result

    def test_archive_contains_tracked_working_tree_files_and_preserves_caller_files(self):
        self.write("docs/untracked.md", "untracked\n")
        self.write("scratch.txt", "unselected\n")
        self.git("add", "scratch.txt")
        self.write("docs/example.md", "working tree change\n")
        package = package_cli.collect_package(self.root)
        output = self.base / "release"
        output.mkdir()
        sentinel = output / "keep.txt"
        sentinel.write_text("keep\n")
        archive = package_cli.write_package(package, output)
        self.assertEqual(archive.name, "nanide-0.2.0.zip")
        with zipfile.ZipFile(archive) as release:
            names = set(release.namelist())
            self.assertNotIn("plugin.json", names)
            self.assertIn("prompts/example.md", names)
            self.assertIn(".agents/plugins/marketplace.json", names)
            self.assertNotIn("docs/untracked.md", names)
            self.assertNotIn("scratch.txt", names)
            self.assertEqual(release.read("docs/example.md"), b"working tree change\n")
        self.assertEqual(sentinel.read_text(), "keep\n")
        sidecar = archive.with_suffix(".zip.sha256").read_text()
        self.assertEqual(sidecar, f"{hashlib.sha256(archive.read_bytes()).hexdigest()}  {archive.name}\n")

    def test_repeated_build_is_deterministic_with_normalized_modes_and_snapshot_bytes(self):
        script = self.root / "scripts/skills.py"
        script.chmod(0o755)
        self.git("add", "scripts/skills.py")
        package = package_cli.collect_package(self.root)
        first = package_cli.write_package(package, self.base / "first")
        original = first.read_bytes()
        self.write("README.md", "changed after collection\n")
        for path in self.root.rglob("*"):
            if path.is_file() and ".git" not in path.parts:
                os.utime(path, (1700000000, 1700000000))
        second = package_cli.write_package(package, self.base / "second")
        self.assertEqual(original, second.read_bytes())
        with zipfile.ZipFile(second) as release:
            self.assertEqual(release.namelist(), sorted(release.namelist()))
            self.assertEqual({info.date_time for info in release.infolist()}, {(1980, 1, 1, 0, 0, 0)})
            self.assertEqual(stat.S_IMODE(release.getinfo("scripts/skills.py").external_attr >> 16), 0o755)
            self.assertEqual(stat.S_IMODE(release.getinfo("README.md").external_attr >> 16), 0o644)
            self.assertIn(b"Test collection", release.read("README.md"))
        self.write("README.md", "# Test collection\n\n[Skill](skills/mode/SKILL.md)\n")
        third = package_cli.write_package(package_cli.collect_package(self.root), self.base / "third")
        self.assertEqual(original, third.read_bytes())

    def test_tracked_private_content_is_rejected_even_outside_selected_roots(self):
        for name in (
            "providers/codex/config.local.json", "codex-config.local.json",
            "providers/codex/.preserve-config-partial", "docs/.env.example", "outside/.env",
            "docs/node_modules/file", ".nanide-skills/demo/plan.md", "docs/.nanide-skills/state",
            ".nanide/plans/legacy/plan.md", "dist/old.zip", ".audit/state",
            "scripts/__pycache__/file.pyc", ".venv/file", "docs/.cache/file",
        ):
            with self.subTest(path=name):
                self.write(name, "private\n")
                self.git("add", "-f", name)
                with self.assertRaisesRegex(package_cli.Invalid, "Forbidden tracked"):
                    package_cli.collect_package(self.root)
                self.git("rm", "--cached", "--", name)

    def test_untracked_private_configuration_is_omitted(self):
        self.write("providers/codex/config.local.json", "private\n")
        package = package_cli.collect_package(self.root)
        self.assertNotIn("providers/codex/config.local.json", {str(file.path) for file in package.files})

    def test_historical_import_receipt_stays_outside_the_package(self):
        self.write("import-receipt.json", "{}\n")
        self.git("add", "import-receipt.json")
        archive = package_cli.write_package(package_cli.collect_package(self.root), self.base / "release")
        with zipfile.ZipFile(archive) as release:
            self.assertNotIn("import-receipt.json", release.namelist())
            self.assertIn("upstream.json", release.namelist())
            self.assertIn("skill-names.json", release.namelist())

    def test_file_symlinks_become_regular_files_in_archive(self):
        link = self.root / "docs/alias.md"
        link.symlink_to("example.md")
        self.git("add", ".")
        archive = package_cli.write_package(package_cli.collect_package(self.root), self.base / "release")
        with zipfile.ZipFile(archive) as release:
            info = release.getinfo("docs/alias.md")
            self.assertEqual(stat.S_IFMT(info.external_attr >> 16), stat.S_IFREG)
            self.assertEqual(release.read(info), b"[Prompt](../prompts/example.md)\n")

    def test_unsafe_symlinks_are_rejected(self):
        external = self.base / "external.md"
        external.write_text("outside\n")
        self.write("scratch.txt", "excluded\n")
        self.git("add", "scratch.txt")
        self.write("providers/codex/config.local.json", "private\n")
        self.write("docs/untracked.md", "untracked\n")
        link = self.root / "docs/link.md"
        for target in (str(external), "../scratch.txt", "../providers/codex/config.local.json", "missing.md", "untracked.md", "../skills", "link.md"):
            with self.subTest(target=target):
                link.symlink_to(target)
                self.git("add", "docs/link.md")
                with self.assertRaises(package_cli.Invalid):
                    package_cli.collect_package(self.root)
                link.unlink()
                self.git("rm", "--cached", "docs/link.md")

    def test_missing_tracked_file_fails_before_release_write(self):
        (self.root / "README.md").unlink()
        with self.assertRaisesRegex(package_cli.Invalid, "Missing"):
            package_cli.collect_package(self.root)

    def test_portable_override_is_rejected_even_when_untracked(self):
        self.write_json("plugin.json", {"name": "nanide"})
        with self.assertRaisesRegex(package_cli.Invalid, "root plugin.json"):
            package_cli.collect_package(self.root)

    def test_claude_native_skills_cannot_override_marketplace(self):
        path = ".claude-plugin/plugin.json"
        native = json.loads((self.root / path).read_text())
        native["skills"] = ["./skills/how"]
        self.write_json(path, native)
        with self.assertRaisesRegex(package_cli.Invalid, "claude"):
            package_cli.collect_package(self.root)

    def test_public_commands_must_be_tracked(self):
        self.git("rm", "--cached", "providers/cursor/commands/nanide-help.md")
        with self.assertRaisesRegex(package_cli.Invalid, "nanide-help"):
            package_cli.collect_package(self.root)

    def test_extra_helper_cannot_be_exposed_by_any_provider(self):
        for path in (".codex-plugin/plugin.json", ".cursor-plugin/plugin.json", ".claude-plugin/marketplace.json"):
            with self.subTest(path=path):
                original = (self.root / path).read_text()
                data = json.loads(original)
                entry = data["plugins"][0] if "plugins" in data else data
                entry["skills"].append("./skills/how")
                self.write_json(path, data)
                with self.assertRaises(package_cli.Invalid):
                    package_cli.collect_package(self.root)
                self.write(path, original)

    def test_manifest_drift_and_missing_assets_are_rejected(self):
        mutations = (
            (".claude-plugin/plugin.json", {"name": "nanide", "version": "9.0.0"}),
            (".claude-plugin/plugin.json", {"name": "other", "version": "0.2.0"}),
            (".claude-plugin/marketplace.json", {"name": "other", "plugins": []}),
            (".agents/plugins/marketplace.json", {"name": "nanide", "plugins": [{"name": "nanide", "source": "./"}]}),
            (".cursor-plugin/marketplace.json", {"name": "nanide", "plugins": [{"name": "nanide", "source": "../"}]}),
        )
        for path, value in mutations:
            original = (self.root / path).read_text()
            with self.subTest(path=path):
                self.write_json(path, value)
                with self.assertRaises(package_cli.Invalid):
                    package_cli.collect_package(self.root)
            self.write(path, original)
        (self.root / "assets/icon.svg").unlink()
        self.git("rm", "--cached", "assets/icon.svg")
        with self.assertRaisesRegex(package_cli.Invalid, "missing logo"):
            package_cli.collect_package(self.root)

    def test_openai_interface_requires_both_existing_local_icon_files(self):
        original = (self.root / ".codex-plugin/plugin.json").read_text()
        for key in ("logo", "composerIcon"):
            for value in (None, "", "assets/icon.svg", "https://example.com/icon.svg", "./assets/missing.svg", "./assets/../../outside.svg", "./assets"):
                with self.subTest(key=key, value=value):
                    data = json.loads(original)
                    interface = data["interface"]
                    if value is None:
                        del interface[key]
                    else:
                        interface[key] = value
                    self.write_json(".codex-plugin/plugin.json", data)
                    with self.assertRaisesRegex(package_cli.Invalid, key):
                        package_cli.collect_package(self.root)
        data = json.loads(original)
        del data["interface"]
        self.write_json(".codex-plugin/plugin.json", data)
        with self.assertRaisesRegex(package_cli.Invalid, "interface"):
            package_cli.collect_package(self.root)

    def test_optional_onboarding_requires_a_local_existing_file(self):
        original = (self.root / ".codex-plugin/plugin.json").read_text()
        for value in (None, "skills/mode/SKILL.md", "./skills/mode", "./skills/missing/SKILL.md", "./../outside.md"):
            with self.subTest(value=value):
                data = json.loads(original)
                data["onboardingSkill"] = value
                self.write_json(".codex-plugin/plugin.json", data)
                with self.assertRaisesRegex(package_cli.Invalid, "onboardingSkill"):
                    package_cli.collect_package(self.root)
        data["onboardingSkill"] = "./skills/mode/SKILL.md"
        self.write_json(".codex-plugin/plugin.json", data)
        package_cli.collect_package(self.root)

    def test_marketplace_owner_and_installation_policy_are_required(self):
        for path in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json", ".cursor-plugin/marketplace.json"):
            original = (self.root / path).read_text()
            with self.subTest(path=path):
                data = json.loads(original)
                if path.startswith(".agents/"):
                    del data["plugins"][0]["policy"]
                    expected = "policy"
                else:
                    data["owner"] = {"name": " "}
                    expected = "owner.name"
                self.write_json(path, data)
                with self.assertRaisesRegex(package_cli.Invalid, expected):
                    package_cli.collect_package(self.root)
                self.write(path, original)

    def test_check_writes_no_release_and_cli_build_validates_relocated_collection(self):
        output = self.base / "release"
        self.run_cli("--check", "--output-dir", str(output))
        self.assertFalse(output.exists())
        self.run_cli("--output-dir", str(output))
        relocated = self.base / "relocated"
        with zipfile.ZipFile(output / "nanide-0.2.0.zip") as release:
            release.extractall(relocated)
        shutil.rmtree(self.root)
        result = subprocess.run([sys.executable, str(relocated / "scripts/skills.py"), "validate"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Validated 5 skills", result.stdout)
        native = relocated / "skills/mode/SKILL.md"
        self.assertIn("name: mode\n", native.read_text())
        self.assertTrue((relocated / "providers/cursor/commands/nanide-mode.md").is_file())
        self.assertIn("[Helper](references/pr-titles.md)", native.read_text())
        self.assertTrue((native.parent / "references/pr-titles.md").is_file())

    def test_cli_rejects_missing_local_dependency_before_output_creation(self):
        self.write("docs/example.md", "[Missing](missing-helper.md)\n")
        output = self.base / "release"
        result = self.run_cli("--output-dir", str(output), success=False)
        self.assertIn("missing local link", result.stderr)
        self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
