import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("collection_cli", SOURCE / "scripts/skills.py")
cli = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = cli
SPEC.loader.exec_module(cli)


class CatalogTests(unittest.TestCase):
    def test_cursor_launchers_delegate_to_canonical_skills(self):
        skills = SOURCE / "skills"
        names = {"mode", "goal", "audit", "help", "setup"}
        manifest = json.loads((SOURCE / ".cursor-plugin/plugin.json").read_text())
        self.assertEqual(set(manifest["skills"]), {f"./skills/aliases/nanide-{name}" for name in names})
        self.assertNotIn("commands", manifest)
        canonical = cli.load_collection(SOURCE).skill_names
        self.assertEqual({path.name for path in skills.iterdir() if (path / "SKILL.md").exists()}, canonical)
        for name in names:
            path = skills / "aliases" / f"nanide-{name}" / "SKILL.md"
            metadata = cli.frontmatter(path)
            self.assertEqual(metadata["name"], f"nanide-{name}")
            self.assertEqual(metadata["description"], cli.frontmatter(skills / name / "SKILL.md")["description"])
            self.assertIn(f"](../../{name}/SKILL.md)", path.read_text())
            self.assertNotIn("CURSOR_PLUGIN_ROOT", path.read_text())
            self.assertNotIn(metadata["name"], canonical)

    def test_provider_links_and_anchors_resolve(self):
        self.assertEqual(cli.markdown_links(SOURCE / "providers"), [])

    def test_catalog_tables_cover_all_public_skills(self):
        from markdown_it import MarkdownIt

        catalog = SOURCE / "docs/catalog.md"
        tokens = MarkdownIt().enable("table").parse(catalog.read_text())
        entries = []
        for index, token in enumerate(tokens):
            if token.type == "tr_open" and tokens[index + 1].type == "td_open":
                cell = tokens[index + 2]
                links = [child.attrGet("href") for child in cell.children if child.type == "link_open"]
                self.assertEqual(len(links), 1, cell.content)
                entries.append((catalog.parent / links[0]).resolve())

        names = json.loads((SOURCE / "skill-names.json").read_text()).values()
        self.assertCountEqual(entries, [SOURCE / "skills" / name / "SKILL.md" for name in names])


class ProgressScenarioTests(unittest.TestCase):
    def test_activation_requires_a_saved_status_before_progress(self):
        cases = json.loads((SOURCE / "tests/fixtures/track.json").read_text())["cases"]
        with tempfile.TemporaryDirectory() as folder:
            capture = Path(folder) / "capture.json"
            for name in ("empty-list", "no-list"):
                with self.subTest(case=name):
                    observed = cases[name]["expected"]
                    self.assertEqual(observed["events"][:3], ["save", "activate", "save"])
                    del observed["events"][2]
                    capture.write_text(json.dumps(observed))
                    command = [sys.executable, SOURCE / "tests/check_interaction.py", "track", name, capture]
                    result = subprocess.run(command, capture_output=True, text=True)
                    self.assertEqual(result.returncode, 1, result.stderr)
                    self.assertIn("+++ observed", result.stderr)

    def test_pickup_preserves_unrelated_rows_and_reuses_the_goal(self):
        with tempfile.TemporaryDirectory() as folder:
            capture = Path(folder) / "capture.json"
            command = [sys.executable, SOURCE / "tests/check_interaction.py", "track", "stale-list", capture]
            for extra, unrelated, status in (
                ([], "done", 0),
                (["activate"], "done", 1),
                (["create 4"], "done", 1),
                (["update 2"], "done", 1),
                ([], "current", 1),
            ):
                with self.subTest(extra=extra, unrelated=unrelated):
                    capture.write_text(json.dumps({
                        "events": ["update 1", "update 2", *extra],
                        "list": {"1": ["Scope", "done"], "2": ["Rollout", "current"], "3": ["Rollout", unrelated]},
                        "checkpoint": {"rows": ["Scope done", "Rollout open"], "next": "Rollout"},
                        "tracking": "active",
                    }))
                    result = subprocess.run(command, capture_output=True, text=True)
                    self.assertEqual(result.returncode, status, result.stderr)
                    if status:
                        self.assertIn("+++ observed", result.stderr)

    def test_checklist_callers_use_shared_scope_rules(self):
        for skill in ("mode", "architect", "arena", "swarm", "figure-it-out"):
            with self.subTest(skill=skill):
                text = (SOURCE / "skills" / skill / "SKILL.md").read_text()
                self.assertIn("references/execution-state.md#progress-display)", text)
                self.assertNotIn("plan tool", text.lower())

    def check_track(self, name, capture, accepted):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "capture.json"
            path.write_text(json.dumps(capture))
            result = subprocess.run(
                [sys.executable, SOURCE / "tests/check_interaction.py", "track", name, path],
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0 if accepted else 1, result.stderr)
            if not accepted:
                self.assertIn("+++ observed", result.stderr)

    def test_fallback_rejects_writes_and_activation(self):
        unrelated = {"1": ["Scope", "done"]}
        for name, rows, forbidden in (
            ("named-list", unrelated, "TaskUpdate 1"),
            ("team-list", unrelated, "TaskCreate 2"),
            ("unknown-scope", {}, "TaskCreate 1"),
            ("unsafe-replacement", unrelated, "todo_write replace"),
            ("plan-mode", None, "update_plan"),
            ("no-tool", None, "activate"),
            ("no-tool", None, "implement"),
        ):
            with self.subTest(case=name, forbidden=forbidden):
                capture = {"list": rows, "checkpoint": None, "tracking": "none"}
                self.check_track(name, dict(capture, events=["chat"]), True)
                self.check_track(name, dict(capture, events=[forbidden, "chat"]), False)

    def test_resume_merge_snapshot_and_failure_traces(self):
        cases = json.loads((SOURCE / "tests/fixtures/track.json").read_text())["cases"]
        for name, events, invalid in (
            ("private-resume", ["TaskList", "TaskCreate 1", "TaskCreate 2", "TaskUpdate 1 current",
                                "TaskList", "TaskUpdate 1 done", "TaskUpdate 2 current"],
             {"events": ["TaskList", "TaskCreate 1", "TaskCreate 2", "TaskUpdate 1 current", "TaskList", "TaskCreate 3"]}),
            ("cursor-goal", ["save", "activate", "save", "todo_write merge 1 2", "implement"],
             {"events": ["save", "activate", "save", "implement"], "list": {}}),
            ("merge", ["todo_read", "todo_write merge 1 2"], {"dependencies": {}}),
            ("merge", ["todo_read", "todo_write merge 1 2"], {"events": ["todo_write merge 1 3"]}),
            ("minimum-batch", ["chat"], {"events": ["todo_write merge 1 2", "chat"]}),
            ("minimum-batch", ["chat"], {"events": ["failed todo_write merge 2", "chat"]}),
            ("safe-replacement", ["todo_read", ["todo_write replace", ["1 Scope current", "2 Release pending"]]],
             {"list": {"1": ["Scope", "current"]}}),
            ("failed-merge", ["todo_read", "failed todo_write merge 1", "chat", "todo_read", "todo_write merge 1"],
             {"events": ["todo_read", "failed todo_write merge 1", "chat", "todo_write merge 1"]}),
            ("turn-plan", [["update_plan", ["Scope current", "Rollout pending"]],
                           ["update_plan", ["Scope done", "Rollout pending"]]],
             {"events": [["update_plan", ["Scope done"]]]}),
            ("turn-plan", [["update_plan", ["Scope current", "Rollout pending"]],
                           ["update_plan", ["Scope done", "Rollout pending"]]],
             {"blocker": "Missing rollout owner"}),
            ("failed-display", ["save", "failed update 2", "chat", "save", "update 2"],
             {"events": ["save", "failed update 2", "update 2", "chat"]}),
        ):
            with self.subTest(case=name, invalid=invalid):
                capture = dict(cases[name]["expected"], events=events)
                self.check_track(name, capture, True)
                self.check_track(name, capture | invalid, False)

    def test_progress_scenarios_limit_activation_and_writes(self):
        cases = json.loads((SOURCE / "tests/fixtures/track.json").read_text())["cases"]
        self.assertEqual(cases["plain-plan"]["expected"]["events"], ["chat"])
        self.assertEqual(cases["ambiguous-list"]["expected"]["events"], ["chat"])
        self.assertEqual(cases["no-lifecycle"]["expected"]["tracking"], "local")
        self.assertEqual(cases["failed-display"]["expected"]["events"],
                         ["save", "failed update 2", "chat", "save", "update 2"])
        for name, case in cases.items():
            with self.subTest(case=name):
                expected = case["expected"]
                events = expected["events"]
                self.assertEqual(events.count("activate"), int(name in {"empty-list", "no-list", "cursor-goal"}))
                self.assertNotIn("schedule", events)
                self.assertEqual(events.count("implement"), int(name == "cursor-goal"))
                if name in {"empty-list", "stale-list", "no-lifecycle"}:
                    current = [title for title, state in expected["list"].values() if state == "current"]
                    self.assertEqual(current, [expected["checkpoint"]["next"]])


class PlanTemplateTests(unittest.TestCase):
    def test_documented_template_supports_inherited_performance_exemption(self):
        mode = SOURCE / "skills/mode"
        template = (mode / "playbooks/multi-phase-plan.md").read_text()
        example = template.split("```markdown\n", 1)[1].split("```", 1)[0]
        fields = [line for line in example.splitlines() if "**Performance.**" not in line]
        with tempfile.TemporaryDirectory() as folder:
            plan = Path(folder) / "plan.md"
            for reason, expected in [("Only output order changes.", 0), ("", 1)]:
                with self.subTest(reason=reason):
                    plan.write_text(f"# List skills\n**Plan-wide performance exemption.** {reason}\n" + "\n".join(fields))
                    result = subprocess.run(["node", mode / "scripts/check-plan.mjs", plan], capture_output=True, text=True)
                    self.assertEqual(result.returncode, expected, result.stdout + result.stderr)


class ValidationTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        for name in ("skills.py", "plugin.schema.json"):
            target = self.root / "scripts" / name
            target.parent.mkdir(exist_ok=True)
            shutil.copy2(SOURCE / "scripts" / name, target)
        for name in ("agent-config.json", "upstream.json", "skill-names.json", ".codex-plugin/plugin.json",
                     ".cursor-plugin/plugin.json", ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json"):
            (self.root / name).parent.mkdir(exist_ok=True)
            shutil.copy2(SOURCE / name, self.root / name)
        for name in json.loads((self.root / "skill-names.json").read_text()).values():
            self.skill(self.root / "skills" / name, name)
        cli.generate_launchers(self.root)
        mode = self.root / "skills/mode"
        (mode / "scripts").mkdir()
        (mode / "scripts/check-plan.mjs").write_text("export {};\n")
        (mode / "references").mkdir()
        for name in ("pr-titles.md", "pr-descriptions.md", "pr-metadata.md"):
            (mode / "references" / name).write_text("# PR instructions\n")

    def validate(self, *, success=True):
        result = subprocess.run(
            [sys.executable, self.root / "scripts/skills.py", "validate"],
            cwd=self.root, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0 if success else 1, result.stdout + result.stderr)
        return result

    def write_json(self, path, value):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value) + "\n")

    def skill(self, directory, name):
        directory.mkdir(parents=True, exist_ok=True)
        policy = "" if name in cli.ENTRY_POINTS else "user-invocable: false\n"
        (directory / "SKILL.md").write_text(f"---\nname: {name}\ndescription: A test skill.\n{policy}---\n\n# Example\n")

    def test_launcher_regeneration_repairs_drift_and_missing_files(self):
        path = self.root / "skills/aliases/nanide-mode/SKILL.md"
        original = path.read_text()
        path.write_text(original.replace("../../mode/", "../../help/"))
        self.assertIn("stale launcher", self.validate(success=False).stderr)
        path.unlink()
        self.assertIn("missing", self.validate(success=False).stderr)
        subprocess.run([sys.executable, self.root / "scripts/skills.py", "generate-launchers"], check=True)
        self.assertEqual(path.read_text(), original)
        self.validate()

    def test_helper_cannot_be_accidentally_exposed(self):
        path = self.root / "skills/how/SKILL.md"
        path.write_text(path.read_text().replace("user-invocable: false", ""))
        self.assertIn("user-invocable", self.validate(success=False).stderr)

    def test_registered_helper_must_remain_a_canonical_sibling(self):
        path = self.root / "skills/how"
        (self.root / "skills/nested").mkdir()
        path.rename(self.root / "skills/nested/how")
        self.assertIn("skills/how/SKILL.md", self.validate(success=False).stderr)

    def test_claude_plugin_cannot_override_marketplace_discovery(self):
        path = self.root / ".claude-plugin/plugin.json"
        manifest = json.loads(path.read_text())
        for key in ("skills", "commands"):
            with self.subTest(key=key):
                self.write_json(path, {**manifest, key: ["./providers/cursor/commands"]})
                self.assertIn(".claude-plugin/plugin.json", self.validate(success=False).stderr)

    def test_cursor_requires_explicit_skill_paths(self):
        path = self.root / ".cursor-plugin/plugin.json"
        manifest = json.loads(path.read_text())
        manifest.pop("skills")
        self.write_json(path, manifest)
        self.assertIn("cursor", self.validate(success=False).stderr)

    def test_native_discovery_rejects_duplicate_paths_and_portable_override(self):
        for provider in ("codex", "cursor", "claude"):
            with self.subTest(provider=provider):
                path = self.root / f".{provider}-plugin" / ("marketplace.json" if provider == "claude" else "plugin.json")
                original = path.read_text()
                manifest = json.loads(original)
                entry = manifest["plugins"][0] if provider == "claude" else manifest
                paths = entry["skills"]
                paths[0] = paths[1]
                self.write_json(path, manifest)
                self.assertIn(provider, self.validate(success=False).stderr)
                path.write_text(original)
        self.write_json(self.root / "plugin.json", {})
        self.assertIn("portable", self.validate(success=False).stderr)

    def test_validator_cli_rejects_retired_link_commands(self):
        for command in ("install", "uninstall", "migrate-config", "generate-source-adapters"):
            with self.subTest(command=command):
                result = subprocess.run(
                    [sys.executable, self.root / "scripts/skills.py", command, "--help"],
                    cwd=self.root, capture_output=True, text=True,
                )
                self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
                self.assertIn("invalid choice", result.stderr)

    def test_provider_rules_must_live_outside_shared_instructions(self):
        path = self.root / "skills/mode/SKILL.md"
        original = path.read_text()
        for provider, terms in {
            "codex": ("Codex", "update_plan", "request_user_input_async", "open_in_codex", "mcp__codex_app__create_attachment"),
            "claude": ("AskUserQuestion", "TaskList", "TaskGet", "TaskCreate", "TaskUpdate", "TodoWrite",
                       "CLAUDE_CODE_TASK_LIST_ID", "EnterPlanMode", "ExitPlanMode"),
            "cursor": ("Cursor", "todo_read", "todo_write", "cursor/TodoWrite", "updateTodosToolCall"),
        }.items():
            for term in terms:
                with self.subTest(term=term):
                    path.write_text(original + f"Use `{term}`.\n")
                    self.assertIn("provider-specific instructions", self.validate(success=False).stderr)
            adapter = self.root / "providers" / provider / "runtime.md"
            adapter.parent.mkdir(parents=True, exist_ok=True)
            adapter.write_text("Use " + ", ".join(terms) + ".\n")
        path.write_text(original + "Read the [adapter](../../providers/codex/runtime.md).\n")
        self.validate()

    def test_validator_checks_yaml_names_and_links_but_skips_code_examples(self):
        self.validate()
        path = self.root / "skills/mode/SKILL.md"
        original = path.read_text()
        path.write_text(original + "\n```md\n[example](missing.md)\n```\n`[example](missing.md)`\n")
        self.validate()
        path.write_text(original + "\n[broken](missing.md)\n")
        self.validate(success=False)
        path.write_text(original.replace("description: A test skill.", "description: invalid: scalar"))
        self.validate(success=False)
        path.write_text(original.replace("name: mode", "name: prepare-goal"))
        self.validate(success=False)

    def test_manifest_schema_rejects_invalid_fields_and_allows_new_versions(self):
        path = self.root / ".codex-plugin/plugin.json"
        manifest = json.loads(path.read_text())
        manifest["description"] = 123
        self.write_json(path, manifest)
        self.validate(success=False)
        manifest["description"] = "Collection"
        manifest["version"] = "0.2.0"
        self.write_json(path, manifest)
        self.validate()
        manifest["skills"] = "./skills"
        self.write_json(path, manifest)
        self.validate(success=False)

    def test_local_audit_receipts_are_outside_collection_link_validation(self):
        receipt = self.root / ".audit/run/receipt.md"
        receipt.parent.mkdir(parents=True)
        receipt.write_text("[Runtime evidence](gone.txt)\n")
        self.validate()

    def test_provider_configuration_is_validated(self):
        for provider in ("codex", "cursor", "claude"):
            for filename in ("config.json", "config.local.json"):
                with self.subTest(provider=provider, filename=filename):
                    location = self.root / "providers" / provider / filename
                    location.parent.mkdir(parents=True, exist_ok=True)
                    location.write_text("{broken")
                    self.assertIn(str(location), self.validate(success=False).stderr)
                    location.unlink()
        self.validate()

    def test_upstream_source_requires_an_https_url_and_pinned_commit(self):
        location = self.root / "upstream.json"
        upstream = json.loads(location.read_text())
        for field, value in (("source", "pstack"), ("commit", "main")):
            with self.subTest(field=field):
                self.write_json(location, {**upstream, field: value})
                self.assertIn("upstream.json", self.validate(success=False).stderr)
        self.write_json(location, upstream)
        self.validate()

    def test_hidden_markdown_validation_uses_the_git_index(self):
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        folder = self.root / ".github/ISSUE_TEMPLATE"
        folder.mkdir(parents=True)
        template = folder / "feature.md"
        template.write_text("[Feature guide](missing.md)")
        (folder / "private.md").write_bytes(b"\xff")
        subprocess.run(["git", "add", "--", str(template)], cwd=self.root, check=True)
        result = self.validate(success=False)
        self.assertIn(".github/ISSUE_TEMPLATE/feature.md: missing local link missing.md", result.stderr)
        template.write_text("[Mode](../../skills/mode/SKILL.md)")
        self.validate()

    def test_private_workspace_state_is_outside_skill_and_document_validation(self):
        for folder in (".nanide-skills/demo", "skills/.nanide-skills/demo", ".nanide/plans/legacy"):
            private = self.root / folder
            private.mkdir(parents=True)
            (private / "SKILL.md").write_text("Codex draft [source](missing.md)\nUse $poteto-mode.")
        metadata = self.root / "skills/.nanide-skills/agents/openai.yaml"
        metadata.parent.mkdir()
        metadata.write_text("private: [")
        adapter_draft = self.root / "providers/codex/.nanide-skills/draft.md"
        adapter_draft.parent.mkdir(parents=True)
        adapter_draft.write_text("[Draft](missing.md)\n")
        self.validate()

    def test_provider_metadata_must_stay_outside_skills(self):
        metadata = self.root / "skills/mode/agents/openai.yaml"
        metadata.parent.mkdir()
        metadata.write_text("policy:\n  allow_implicit_invocation: false\n")
        self.assertIn("agents/openai.yaml", self.validate(success=False).stderr)

    def test_validator_checks_anchors(self):
        path = self.root / "skills/mode/SKILL.md"
        path.write_text(path.read_text() + "\n[valid](#example)\n")
        self.validate()
        path.write_text(path.read_text() + "\n[invalid](#absent)\n")
        self.validate(success=False)

    def test_registry_requires_exact_coverage_and_allows_native_identity_entries(self):
        path = self.root / "skill-names.json"
        mapping = json.loads(path.read_text())
        self.skill(self.root / "skills/new-workflow", "new-workflow")
        self.assertIn("exactly cover", self.validate(success=False).stderr)
        self.write_json(path, {**mapping, "new-workflow": "new-workflow"})
        self.validate()

    def test_registry_rejects_missing_extra_invalid_duplicate_and_prefixed_ids(self):
        path = self.root / "skill-names.json"
        mapping = json.loads(path.read_text())
        missing = dict(mapping)
        del missing["how"]
        cases = {
            "missing": missing,
            "extra": {**mapping, "extra": "nanide-absent"},
            "invalid source": {**mapping, "Bad_Source": "nanide-extra"},
            "invalid public": {**mapping, "how": "Nanide_How"},
            "nontext public": {**mapping, "how": ["nanide-how"]},
            "duplicate": {**mapping, "why": "how"},
            "prefixed": {**mapping, "how": "nanide-how"},
        }
        for label, registry in cases.items():
            with self.subTest(case=label):
                self.write_json(path, registry)
                self.assertIn("skill-names.json", self.validate(success=False).stderr)
        self.write_json(path, mapping)
        self.skill(self.root / "skills/nanide-extra", "nanide-extra")
        self.write_json(path, {**mapping, "extra": "nanide-extra"})
        self.assertIn("short canonical name", self.validate(success=False).stderr)

    def test_collection_registry_names_every_live_skill_and_preserves_source_ids(self):
        mapping = json.loads((SOURCE / "skill-names.json").read_text())
        original_brands = {
            "poteto-audit": "audit",
            "poteto-goal": "goal",
            "poteto-help": "help",
            "poteto-mode": "mode",
            "setup-pstack": "setup",
        }
        self.assertEqual({name: mapping[name] for name in original_brands}, original_brands)
        if (SOURCE / ".git").exists():
            receipt = json.loads((SOURCE / "import-receipt.json").read_text())
            upstream_skills = {
                Path(path).parent.name
                for path in receipt["files"]
                if path.startswith("pstack/skills/") and Path(path).name == "SKILL.md"
            }
            self.assertTrue(upstream_skills)
            self.assertLessEqual(upstream_skills, set(mapping))
        self.assertTrue(all(public == source for source, public in mapping.items() if source not in original_brands))
        self.assertEqual(set(mapping.values()), cli.load_collection(SOURCE).skill_names)
        for name in cli.RETIRED_SKILLS:
            self.assertNotIn(name, mapping.values())
            self.assertFalse((SOURCE / "skills" / name).exists())
        self.assertTrue((SOURCE / "skills/audit").exists())
        self.assertTrue((SOURCE / "skills/how").exists())

    def test_obsolete_selectors_and_paths_fail_but_shell_variables_do_not(self):
        path = self.root / "skills/mode/SKILL.md"
        original = path.read_text()
        for reference in ("Use $poteto-pr-description.", "Read ../poteto-pr-description/SKILL.md.", "Read skills/poteto-pr-description/references/descriptions.md.", "Use $nanide-pr.", "Read ../nanide-pr/SKILL.md.", "Read ../nanide-pr/references/titles.md.", "Use $nanide-pr-description.", "Read ../nanide-pr-description/SKILL.md.", "Use $poteto-mode.", "Read ../poteto-mode/SKILL.md.", "Use $setup-pstack.", "Read ../setup-pstack/SKILL.md.", "Read ../nanide-how/SKILL.md.", "Use $nanide-audit.", "Read skills/nanide-audit/."):
            with self.subTest(reference=reference):
                path.write_text(original + reference + "\n")
                self.assertIn("obsolete local skill", self.validate(success=False).stderr)
        path.write_text(original + "[Original helper](https://github.com/cursor/plugins/blob/main/pstack/skills/how/SKILL.md).\nUse $how and read ../how/SKILL.md.\n```sh\nhow=example\nprintf '%s' \"$how\"\n```\nExplain how this works and why.\n")
        self.validate()

    def test_prompt_templates_retain_collection_validation(self):
        path = self.root / "prompts/delegate.md"
        path.parent.mkdir()
        for content, message in (
            ("Use $poteto-mode.\n", "obsolete local skill"),
            ("Use Codex collaboration tools.\n", "provider-specific instructions"),
        ):
            with self.subTest(content=content):
                path.write_text(content)
                self.assertIn(message, self.validate(success=False).stderr)
        path.write_text("Use $mode.\n")
        self.validate()

    def test_registry_rejects_retired_skills_even_if_recreated(self):
        path = self.root / "skill-names.json"
        mapping = json.loads(path.read_text())
        for source, public in (("poteto-pr-description", "nanide-new-pr"), ("nanide-pr-description", "nanide-pr-description"), ("nanide-pr", "nanide-pr")):
            with self.subTest(source=source):
                self.skill(self.root / "skills" / public, public)
                self.write_json(path, {**mapping, source: public})
                self.assertIn("retired skill", self.validate(success=False).stderr)
                shutil.rmtree(self.root / "skills" / public)
        self.write_json(path, mapping)
        self.validate()

    def test_required_pr_references_cannot_be_missing(self):
        for name in ("pr-titles.md", "pr-descriptions.md", "pr-metadata.md"):
            path = self.root / "skills/mode/references" / name
            original = path.read_text()
            with self.subTest(reference=name):
                path.unlink()
                self.assertIn("Missing required reference " + str(path.relative_to(self.root)), self.validate(success=False).stderr)
                path.write_text(original)
        self.validate()


class QuestionScenarioTests(unittest.TestCase):
    def setUp(self):
        self.suite = json.loads((SOURCE / "tests/fixtures/ask.json").read_text())
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "config.local.json"

    def test_setup_scenarios_use_valid_configurations(self):
        for name, case in self.suite["cases"].items():
            if "config" not in case["expected"]:
                continue
            with self.subTest(case=name):
                self.path.write_text(json.dumps(case["expected"]["config"]))
                saved = cli.config(self.path)
                if "write" not in case["expected"]["events"]:
                    self.assertEqual(saved, self.suite["initial"])
                    continue
                choice = saved["roles"]["interrogate reviewers"]
                efforts = self.suite["inventory"][choice["model"]]
                if "reasoning_effort" in choice:
                    self.assertIn(choice["reasoning_effort"], efforts)

    def test_capture_checker_detects_duplicate_questions_and_unexpected_writes(self):
        capture = self.path.with_name("capture.json")
        command = [sys.executable, SOURCE / "tests/check_interaction.py", "ask", "cancel", capture]
        initial = self.suite["initial"]
        for events, config, status in (
            (["picker", "dismissal"], initial, 0),
            (["picker", "dismissal", "chat"], initial, 1),
            (["picker", "write", "dismissal"], initial, 1),
            (["picker", "dismissal"], {**initial, "roles": {}}, 1),
        ):
            with self.subTest(events=events, config=config):
                capture.write_text(json.dumps({"config": config, "events": events}))
                result = subprocess.run(command, capture_output=True, text=True)
                self.assertEqual(result.returncode, status, result.stderr)
                if status:
                    self.assertIn("+++ observed", result.stderr)


if __name__ == "__main__":
    unittest.main()
