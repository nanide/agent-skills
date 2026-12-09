# Reproduce a CI wakeup with a merge conflict

Run this from the repository root with Bun, the [watcher dependencies](../../skills/mode/scripts/package.json), and Python 3. The recipe copies [the fixture](job-forge.py) to an executable named `gh` ahead of the real CLI on `PATH`. The fixture uses `JOB_FORGE_STATE` for its current response and appends target reads to `JOB_FORGE_LOG`.

```sh
python3 - <<'PY'
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as temporary:
	root = Path(temporary)
	gh = root / "gh"
	shutil.copyfile("tests/fixtures/job-forge.py", gh)
	gh.chmod(0o700)
	state = root / "state"
	log = root / "forge.log"
	state.write_text("pending\n")
	env = {
		**os.environ,
		"PATH": f"{root}{os.pathsep}{os.environ['PATH']}",
		"JOB_FORGE_STATE": str(state),
		"JOB_FORGE_LOG": str(log),
	}
	command = [
		"bun", "skills/mode/scripts/watch-pr/watch-pr",
		"--owner", "fixture", "--repo", "jobs", "--pr", "42",
		"--interval", "1", "--timeout", "10", "--max-query-errors", "1",
	]
	with subprocess.Popen(command, env=env, stdout=subprocess.PIPE, text=True) as watcher:
		first = json.loads(watcher.stdout.readline())
		assert first["kind"] == "WAITING", first
		print(first["kind"], flush=True)
		next_state = state.with_name("state.next")
		next_state.write_text("conflict\n")
		print("CI check succeeded for fixture/jobs#42", flush=True)
		next_state.replace(state)
		output, _ = watcher.communicate(timeout=12)
		last = json.loads(output.splitlines()[-1])
		assert last["kind"] == "BLOCKER", last
		assert last["blocker"]["kind"] == "merge-conflicts", last
		assert last["blocker"]["pr"] == {"owner": "fixture", "repo": "jobs", "number": 42}, last
		assert watcher.returncode == 2, watcher.returncode
		print(last["kind"], last["blocker"]["kind"], "exit", watcher.returncode)
	assert "fixture/jobs#42 conflict view\n" in log.read_text()
PY
```

Expect `WAITING`, the simulated CI-success notification, then `BLOCKER merge-conflicts exit 2`. The same watcher reads the new forge state on its next scheduled poll after the state file is replaced.
