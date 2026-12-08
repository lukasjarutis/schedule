from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parent
git = (
    Path.home()
    / ".cache/codex-runtimes/codex-primary-runtime"
    / "dependencies/native/git/cmd/git.exe"
)
baseline = "5944bc7c56f6e48b4599464cf2bddfde1a314fe5"

tests = [
    "test_at_formats.py",
    "test_at_timezone.py",
    "test_job_display.py",
    "test_get_jobs.py",
    "test_at.py",
    "test_run_pending.py",
]

source = subprocess.check_output(
    [str(git), "show", f"{baseline}:schedule/__init__.py"],
    cwd=root,
)

with tempfile.TemporaryDirectory(dir=root.parent) as folder:
    temporary = Path(folder)
    package = temporary / "schedule"
    package.mkdir()
    (package / "__init__.py").write_bytes(source)

    for name in tests:
        shutil.copy2(root / name, temporary / name)

    result = subprocess.run(
        [sys.executable, "-m", "pytest", *tests, "-v"],
        cwd=temporary,
    )

sys.exit(result.returncode)