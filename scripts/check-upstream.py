#!/usr/bin/env python3
"""각 skill의 SOURCE.md에 적힌 원본(GitHub URL + 가져온 커밋)과 원본 레포의 현재 HEAD를 비교하고,
--apply 시 바뀐 skill을 원본 HEAD로 갱신한다.

사용법:
    python3 scripts/check-upstream.py [--cache DIR] [--only PATH_PREFIX] [--diff] [--apply]

- 원본 레포는 --cache(기본 ~/.cache/skills-upstream)에 blobless clone 후 fetch해 재사용한다.
- 결과: SAME(레포 그대로) / NOCHG(레포는 바뀌었지만 skill 경로는 그대로) /
        CHANGED(skill 경로 변경) / GONE(원본에서 경로 삭제·이동) / ERROR
- --diff: CHANGED 항목의 커밋 로그와 변경 파일 목록을 함께 출력한다.
- --apply: CHANGED 항목을 원본 HEAD로 교체하고 SOURCE.md의 커밋·날짜를 갱신한다.
    - 로컬 사본이 가져온 커밋 시점의 원본과 다르면(직접 수정한 사본) 덮어쓰지 않고 SKIPPED로 보고한다.
    - 처음 가져올 때 제외했던 항목(가져온 커밋엔 있었지만 로컬엔 없는 파일·폴더)은 계속 제외한다.
    - 원본 레포의 라이선스 파일이 바뀌었으면 경고한다 (_licenses/ 갱신은 사람이 판단).
    - GONE은 자동 처리하지 않는다. git commit·push도 하지 않는다.
- watch/ 아래 항목은 사본 없이 SOURCE.md만 두는 추적 전용이다. --apply 시 파일을 복사하지 않고
  SOURCE.md의 커밋·"마지막 확인 날짜"만 원본 HEAD로 갱신한다 (= 변경 내용을 확인했음으로 표시).
표준 라이브러리와 git, tar만 사용한다.
"""
import argparse
import datetime
import glob
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL_RE = re.compile(r"https://github\.com/([^/\s]+)/([^/\s]+)/tree/([0-9a-f]{40})/?([^\s>)`]*)")
KEEP = "SOURCE.md"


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


def export(repo_dir, commit, path, dest):
    """원본 레포의 commit 시점 path를 dest 아래에 풀고, 그 폴더 경로를 돌려준다."""
    tar = os.path.join(dest, "x.tar")
    subprocess.run(["git", "-C", repo_dir, "archive", "-o", tar, commit, path or "."], check=True)
    out = os.path.join(dest, "tree")
    os.makedirs(out)
    subprocess.run(["tar", "-x", "-f", tar, "-C", out], check=True)
    return os.path.join(out, path) if path else out


def files(base, excluded=()):
    result = {}
    for dp, dns, fns in os.walk(base):
        rel_dir = os.path.relpath(dp, base)
        if rel_dir == ".":
            dns[:] = [x for x in dns if x not in excluded]
            fns = [x for x in fns if x not in excluded and x != KEEP]
        for fn in fns:
            rel = os.path.normpath(os.path.join(rel_dir, fn))
            with open(os.path.join(dp, fn), "rb") as fh:
                result[rel] = fh.read()
    return result


def apply_update(skill_dir, repo_dir, owner, repo, old, new, path):
    """skill_dir을 new 시점 원본으로 교체한다. (status, 메시지) 반환."""
    real = os.path.realpath(skill_dir)
    if not real.startswith(os.path.realpath(ROOT) + os.sep) or real == os.path.realpath(ROOT):
        return "ERROR", f"skill 경로가 레포 밖: {skill_dir}"
    with tempfile.TemporaryDirectory() as t_old, tempfile.TemporaryDirectory() as t_new:
        old_src = export(repo_dir, old, path, t_old)
        local_top = set(os.listdir(skill_dir))
        excluded = {x for x in os.listdir(old_src) if x not in local_top}
        if files(old_src, excluded) != files(skill_dir):
            return "SKIPPED", "로컬 사본이 가져온 커밋 시점 원본과 다름 (직접 수정한 사본) — 수동 병합 필요"
        new_src = export(repo_dir, new, path, t_new)
        for entry in os.listdir(skill_dir):
            if entry == KEEP:
                continue
            p = os.path.join(skill_dir, entry)
            shutil.rmtree(p) if os.path.isdir(p) and not os.path.islink(p) else os.remove(p)
        for entry in os.listdir(new_src):
            if entry in excluded or entry == KEEP:
                continue
            s, d = os.path.join(new_src, entry), os.path.join(skill_dir, entry)
            shutil.copytree(s, d, symlinks=True) if os.path.isdir(s) else shutil.copy2(s, d)
    src_md = os.path.join(skill_dir, KEEP)
    text = open(src_md, encoding="utf-8").read().replace(old, new)
    today = datetime.date.today().isoformat()
    text = re.sub(r"^- 가져온 날짜: .*$", f"- 가져온 날짜: {today} (최초 가져옴 후 원본 갱신 반영)", text, count=1, flags=re.M)
    open(src_md, "w", encoding="utf-8").write(text)
    _, lic = git(repo_dir, "diff", "--name-only", old, new, "--", ":(glob)**/LICENSE*", ":(glob)**/LICENCE*",
                 ":(glob)**/THIRD_PARTY*", ":(glob)LICENSE*", ":(glob)THIRD_PARTY*")
    note = f"{old[:7]} -> {new[:7]} 반영"
    if excluded:
        note += f", 계속 제외: {', '.join(sorted(excluded))}"
    if lic:
        note += f"\n        ⚠️ 원본 라이선스 파일 변경: {', '.join(lic.splitlines())} — _licenses/ 갱신 여부 확인"
    return "UPDATED", note


def ack_watch(src_md, old, new):
    """추적 전용(watch/) 항목: 파일은 건드리지 않고 SOURCE.md의 커밋·확인 날짜만 갱신한다."""
    text = open(src_md, encoding="utf-8").read().replace(old, new)
    today = datetime.date.today().isoformat()
    text = re.sub(r"^- 마지막 확인 날짜: .*$", f"- 마지막 확인 날짜: {today}", text, count=1, flags=re.M)
    open(src_md, "w", encoding="utf-8").write(text)
    return "UPDATED", f"{old[:7]} -> {new[:7]} 확인 표시 (watch: 사본 없음)"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default=os.path.expanduser("~/.cache/skills-upstream"))
    ap.add_argument("--only", default="", help="이 경로 접두사로 시작하는 skill만 검사 (예: dev/testing)")
    ap.add_argument("--diff", action="store_true")
    ap.add_argument("--apply", action="store_true", help="CHANGED skill을 원본 HEAD로 갱신")
    a = ap.parse_args()

    synced, counts = set(), {}
    for f in sorted(glob.glob(os.path.join(ROOT, "**", "SOURCE.md"), recursive=True)):
        skill_dir = os.path.dirname(f)
        rel = os.path.relpath(skill_dir, ROOT)
        if rel.startswith("_templates") or not rel.startswith(a.only):
            continue
        # 가져온 skill 안에 원본 파일로 들어 있는 SOURCE.md(예: 템플릿)는 추적 대상이 아니다
        parent = os.path.dirname(skill_dir)
        nested = False
        while parent != ROOT and parent.startswith(ROOT + os.sep):
            if os.path.isfile(os.path.join(parent, "SOURCE.md")):
                nested = True
                break
            parent = os.path.dirname(parent)
        if nested:
            continue
        m = URL_RE.search(open(f, encoding="utf-8").read())
        if not m:
            print(f"ERROR   {rel}: SOURCE.md에 커밋 고정 GitHub URL이 없음")
            counts["ERROR"] = counts.get("ERROR", 0) + 1
            continue
        owner, repo, commit, path = m.groups()
        d = sync_repo(a.cache, owner, repo, synced)
        extra = ""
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
                        extra = "\n" + log + "\n" + "\n".join("          " + x for x in names.splitlines())
                    if a.apply and rel.split(os.sep)[0] == "watch":
                        status, msg = ack_watch(f, commit, head)
                    elif a.apply:
                        status, msg = apply_update(skill_dir, d, owner, repo, commit, head, path)
        counts[status] = counts.get(status, 0) + 1
        print(f"{status:<8}{rel}" + (f"  ({msg})" if msg else "") + extra)
    print("\n" + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    return 1 if any(counts.get(k) for k in ("CHANGED", "GONE", "ERROR", "SKIPPED")) else 0


if __name__ == "__main__":
    sys.exit(main())
