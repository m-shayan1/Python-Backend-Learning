import os
import re
import shutil
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

MAIN_DIR = Path("main-repo")
QUEUE_DIR = Path("queue-repo")
PLAN_PATH = QUEUE_DIR / "DAILY_UPLOAD_PLAN.txt"
SRC_ROOT = QUEUE_DIR / "Python-Backend-Learning"

README_CHECKBOX_MAP = {
    33: "- [ ] Python Fundamentals, File Handling, Exception Handling, OOP, Functions & Decorators",
    44: "- [ ] FastAPI (CRUD, Dependencies, Middleware)",
    57: "- [ ] Databases (SQL, PostgreSQL, SQLAlchemy)",
    69: "- [ ] Authentication (Password Hashing, JWT, Refresh Tokens, RBAC)",
    71: "- [ ] Mini Projects for each section + Final Task Manager API",
}


def run_git(repo: Path, *args: str) -> str:
    res = subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True,
        text=True,
        capture_output=True,
    )
    return res.stdout.strip()


def parse_next_day(plan_lines: list[str]) -> tuple[int, int, list[str], bool]:
    """Return (line_idx, day_num, relative_paths, update_readme) for first [ ] entry."""
    pattern = re.compile(r"^\[\s*\]\s+Day\s+(\d+):\s+(.+)$")
    for idx, line in enumerate(plan_lines):
        m = pattern.match(line.strip())
        if not m:
            continue
        day_num = int(m.group(1))
        rest = m.group(2)
        update_readme = "(Update README checkbox!)" in rest or "(Final README update!)" in rest
        clean_rest = re.sub(r"\([^)]*\)", "", rest).strip()

        files: list[str] = []
        # Handle "requirements.txt + FastAPI/..." or "README.md, .gitignore + ..."
        segments = [seg.strip() for seg in clean_rest.split("+")]
        for seg in segments:
            parts = [p.strip() for p in seg.split(",") if p.strip()]
            # If segment has "Folder/Sub/file1.py, file2.py", propagate directory prefix
            current_dir = ""
            for p in parts:
                if "/" in p:
                    current_dir = p.rsplit("/", 1)[0]
                    files.append(p)
                elif p in ("requirements.txt", "README.md", ".gitignore"):
                    files.append(p)
                elif current_dir:
                    files.append(f"{current_dir}/{p}")
                else:
                    files.append(p)

        return idx, day_num, files, update_readme

    raise SystemExit("All 71 days are already marked [DONE]. Nothing to upload.")


def already_uploaded_today_pkt() -> bool:
    """Return True if a practice script commit was already made today (UTC+5)."""
    pkt = timezone(timedelta(hours=5))
    today_pkt = datetime.now(pkt).date()
    log = run_git(MAIN_DIR, "log", "-n", "10", "--format=%ct|%s")
    for entry in log.splitlines():
        ts_str, _, msg = entry.partition("|")
        if msg.startswith("Add ") and msg.endswith(" practice script"):
            commit_date = datetime.fromtimestamp(int(ts_str), tz=pkt).date()
            if commit_date == today_pkt:
                return True
    return False


def main() -> None:
    if os.environ.get("GITHUB_EVENT_NAME") == "schedule" and already_uploaded_today_pkt():
        print("Already uploaded a practice script today (PKT). Skipping duplicate run.")
        return

    lines = PLAN_PATH.read_text(encoding="utf-8").splitlines(keepends=True)
    idx, day_num, rel_paths, update_readme = parse_next_day(lines)
    print(f"Processing Day {day_num}: {rel_paths}")

    run_git(MAIN_DIR, "config", "user.name", os.environ["GIT_AUTHOR_NAME"])
    run_git(MAIN_DIR, "config", "user.email", os.environ["GIT_AUTHOR_EMAIL"])
    run_git(QUEUE_DIR, "config", "user.name", os.environ["GIT_AUTHOR_NAME"])
    run_git(QUEUE_DIR, "config", "user.email", os.environ["GIT_AUTHOR_EMAIL"])

    for rel in rel_paths:
        src = SRC_ROOT / rel
        dst = MAIN_DIR / rel
        if not src.exists():
            raise FileNotFoundError(f"Missing source file in queue: {src}")
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        run_git(MAIN_DIR, "add", rel)
        filename = Path(rel).name
        run_git(MAIN_DIR, "commit", "-m", f"Add {filename} practice script")

    if update_readme and day_num in README_CHECKBOX_MAP:
        readme_path = MAIN_DIR / "README.md"
        readme_text = readme_path.read_text(encoding="utf-8")
        target_line = README_CHECKBOX_MAP[day_num]
        checked_line = target_line.replace("- [ ] ", "- [x] ", 1)
        if target_line in readme_text:
            readme_path.write_text(readme_text.replace(target_line, checked_line, 1), encoding="utf-8")
            run_git(MAIN_DIR, "add", "README.md")
            run_git(MAIN_DIR, "commit", "-m", f"Update README progress for Day {day_num}")

    # Mark [DONE] in DAILY_UPLOAD_PLAN.txt on queue branch
    lines[idx] = re.sub(r"^\[\s*\]\s+", "[DONE] ", lines[idx], count=1)
    PLAN_PATH.write_text("".join(lines), encoding="utf-8")
    run_git(QUEUE_DIR, "add", "DAILY_UPLOAD_PLAN.txt")
    run_git(QUEUE_DIR, "commit", "-m", f"Mark Day {day_num} as DONE")
    print(f"Day {day_num} committed and marked [DONE].")


if __name__ == "__main__":
    main()
