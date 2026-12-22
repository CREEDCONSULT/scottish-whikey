"""Read-only Run 1 handoff verification. Never generate assets or write Git refs."""
import io
from pathlib import Path
import re
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
TARGET = "https://github.com/CREEDCONSULT/scottish-whikey.git"
ARCHIVE = "dist/scottish-whiskey-icm-run1.zip"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, timeout=35)


def verify(revision):
    def blob(path):
        return git("show", revision + ":" + path)

    state = blob("02_handoffs/RUN_STATE.md").decode()
    report = blob("02_handoffs/WALK_TEST_REPORT.md").decode()
    results = [line.split("|")[-2].strip() for line in report.splitlines()
               if line.startswith("|")][2:]
    checks = [
        ("Run 1 completion marker", re.findall(r"^STATUS: (.+)$", state, re.M) == ["RUN_1_COMPLETE"]),
        ("Walk test", "status: passed" in report.splitlines() and len(results) >= 13
         and all(result == "PASS" for result in results)),
    ]
    names = set(git("ls-tree", "-rz", "--name-only", revision).decode().strip("\0").split("\0"))
    names.remove(ARCHIVE)
    with zipfile.ZipFile(io.BytesIO(blob(ARCHIVE))) as z:
        checks.append(("ZIP integrity and full committed file match",
                       z.testzip() is None and sorted(z.namelist()) == sorted(names)
                       and all(z.read(path) == blob(path) for path in names)))
    for label, ok in checks:
        print("PASS" if ok else "BLOCKED", label, flush=True)
    try:
        ref = git("ls-remote", "--exit-code", TARGET, "refs/heads/main").decode().split()
        published = ref == [revision, "refs/heads/main"]
    except (subprocess.SubprocessError, OSError):
        published = False
    print("PASS" if published else "BLOCKED", "Published main matches", revision)
    return published and all(ok for _, ok in checks)


if __name__ == "__main__":
    if git("status","--porcelain").strip():
        sys.exit("BLOCKED uncommitted files")
    sys.exit(0 if verify(git("rev-parse","HEAD").decode().strip()) else 1)
