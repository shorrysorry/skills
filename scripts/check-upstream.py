#!/usr/bin/env python3
"""각 skill의 SOURCE.md에 적힌 원본(GitHub URL + 가져온 커밋)과 원본 레포의 현재 HEAD를 비교한다.

사용법:
    python3 scripts/check-upstream.py [--cache DIR] [--only PATH_PREFIX] [--diff]

- 원본 레포는 --cache(기본 ~/.cache/skills-upstream)에 blobless clone 후 fetch해 재사용한다.
- 결과: SAME(레포 그대로) / NOCHG(레포는 바뀌었지만 skill 경로는 그대로) /
        CHANGED(skill 경로 변경) / GONE(원본에서 경로 삭제·이동) / ERROR
- --diff: CHANGED 항목의 커밋 로그와 변경 파일 목록을 함께 출력한다.
- 원본 갱신을 반영할 때는 skill 폴더를 원본 HEAD로 다시 복사하고 SOURCE.md의 커밋·날짜를 고친다.
표준 라이브러리와 git만 사용한다.
"""
import argparse
import glob
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL_RE = re.compile(r"https://github\.com/([^/\s]+)/([^/\s]+)/tree/([0-9a-f]{40})/?([^\s>)`]*)")


def git(cwd, *args):
    r = subprocess.run(["git", "-C", cwd, *args], capture_output=True, text=True)
    return r.returncode, r.stdout.rstrip()


def sync_repo(cache, owner, repo, done):
    d = os.path.join(cache, f"{owner}__{repo}")
    if d in done:
        return d
    if os.path.isdir(d):
        git(d, "fetch", "-q", "origin")
        git(d, "remote", "set-head", "origin", "--auto")
    else:
        os.makedirs(cache, exist_ok=True)
        r = subprocess.run(["git", "clone", "-q", "--filter=blob:none", "--no-checkout",
                            f"https://github.com/{owner}/{repo}", d], capture_output=True, text=True)
        if r.returncode != 0:
            return None
    done.add(d)
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default=os.path.expanduser("~/.cache/skills-upstream"))
    ap.add_argument("--only", default="", help="이 경로 접두사로 시작하는 skill만 검사 (예: dev/testing)")
    ap.add_argument("--diff", action="store_true")
    a = ap.parse_args()

    synced, counts = set(), {}
    for f in sorted(glob.glob(os.path.join(ROOT, "**", "SOURCE.md"), recursive=True)):
        rel = os.path.relpath(os.path.dirname(f), ROOT)
        if rel.startswith("_templates") or not rel.startswith(a.only):
            continue
        m = URL_RE.search(open(f, encoding="utf-8").read())
        if not m:
            print(f"ERROR   {rel}: SOURCE.md에 커밋 고정 GitHub URL이 없음")
            counts["ERROR"] = counts.get("ERROR", 0) + 1
            continue
        owner, repo, commit, path = m.groups()
        d = sync_repo(a.cache, owner, repo, synced)
        if not d:
            status, msg = "ERROR", f"{owner}/{repo} clone 실패"
        else:
            _, head = git(d, "rev-parse", "refs/remotes/origin/HEAD")
            if head == commit:
                status, msg = "SAME", ""
            elif path and not git(d, "ls-tree", head, "--", path)[1]:
                status, msg = "GONE", f"{owner}/{repo}:{path} 가 {head[:7]}에 없음"
            else:
                _, stat = git(d, "diff", "--shortstat", commit, head, "--", path or ".")
                if not stat:
                    status, msg = "NOCHG", f"{commit[:7]} -> {head[:7]}"
                else:
                    _, n = git(d, "rev-list", "--count", f"{commit}..{head}", "--", path or ".")
                    status, msg = "CHANGED", f"{commit[:7]} -> {head[:7]}, {n} commits, {stat}"
                    if a.diff:
                        _, log = git(d, "log", "--format=        %h %cs %s", f"{commit}..{head}", "--", path or ".")
                        _, names = git(d, "diff", "--name-status", commit, head, "--", path or ".")
                        msg += "\n" + log + "\n" + "\n".join("          " + x for x in names.splitlines())
        counts[status] = counts.get(status, 0) + 1
        print(f"{status:<8}{rel}" + (f"  ({msg})" if msg and "\n" not in msg else (f"  {msg}" if msg else "")))
    print("\n" + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    return 1 if counts.get("CHANGED") or counts.get("GONE") or counts.get("ERROR") else 0


if __name__ == "__main__":
    sys.exit(main())
