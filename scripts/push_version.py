#!/usr/bin/env python3
"""一键发版：推进版本号 -> 上传 GitHub（单次提交）-> 打 tag。
用法: python scripts/push_version.py --version 0.1.1 --msg "改动标题" --note "改动说明"
"""
import argparse, base64, json, os, re, subprocess, sys, urllib.error, urllib.request

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.environ.get("WB_REPO", "absorbed243/cet6-vocab-tool")
BRANCH = "main"
SKIP_DIRS = {".git", "__pycache__", ".dbg"}


def api(method, path, body=None):
    req = urllib.request.Request("https://api.github.com" + path,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 method=method)
    for k, v in {"Authorization": "Bearer " + TOKEN, "Accept": "application/vnd.github+json",
                 "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "wb-skill-push",
                 "Content-Type": "application/json"}.items():
        req.add_header(k, v)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            raw = r.read().decode()
            return json.loads(raw) if raw.strip() else {}
    except urllib.error.HTTPError as e:
        body_txt = e.read().decode()[:400]
        if e.code in (404, 409) and method == "GET":
            return None
        raise SystemExit("HTTP %s %s %s -> %s" % (e.code, method, path, body_txt))


def bump(version, note):
    p = os.path.join(SKILL_DIR, "SKILL.md")
    s = open(p, encoding="utf-8").read()
    s2 = re.sub(r"^version: .*$", "version: " + version, s, count=1, flags=re.M)
    if s2 == s:
        raise SystemExit("SKILL.md 里没找到 version 行")
    open(p, "w", encoding="utf-8").write(s2)

    p = os.path.join(SKILL_DIR, "CHANGELOG.md")
    s = open(p, encoding="utf-8").read()
    entry = "## [%s] - %s\n\n%s\n\n" % (version, __import__("datetime").date.today(), note)
    i = s.find("\n## [")
    open(p, "w", encoding="utf-8").write(s if i < 0 else s[:i + 1] + entry + s[i + 1:])

    p = os.path.join(SKILL_DIR, "VERSION.md")
    s = open(p, encoding="utf-8").read()
    entry = "## v%s（%s）\n\n%s\n\n" % (version, __import__("datetime").date.today(), note)
    i = s.find("\n## v")
    open(p, "w", encoding="utf-8").write(s if i < 0 else s[:i + 1] + entry + s[i + 1:])


def collect():
    out = []
    for root, dirs, names in os.walk(SKILL_DIR):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for n in names:
            full = os.path.join(root, n)
            rel = os.path.relpath(full, SKILL_DIR).replace("\\", "/")
            with open(full, "rb") as f:
                out.append((rel, f.read()))
    return sorted(out)


def upload(message, tag):
    files = collect()
    print("文件 %d 个:" % len(files))
    for rel, b in files:
        print("  %-38s %6dB" % (rel, len(b)))
    ref = api("GET", "/repos/%s/git/ref/heads/%s" % (REPO, BRANCH))
    if ref is None:
        api("PUT", "/repos/%s/contents/README.md" % REPO,
            {"message": "chore: init", "branch": BRANCH,
             "content": base64.b64encode(b"# cet6-vocab-tool\n").decode()})
        ref = api("GET", "/repos/%s/git/ref/heads/%s" % (REPO, BRANCH))
    parent = ref["object"]["sha"] if ref else None
    tree = []
    for rel, b in files:
        blob = api("POST", "/repos/%s/git/blobs" % REPO,
                   {"content": base64.b64encode(b).decode(), "encoding": "base64"})
        tree.append({"path": rel, "mode": "100644", "type": "blob", "sha": blob["sha"]})
    t = api("POST", "/repos/%s/git/trees" % REPO, {"tree": tree})
    c = api("POST", "/repos/%s/git/commits" % REPO,
            {"message": message, "tree": t["sha"], "parents": [parent] if parent else []})
    sha = c["sha"]
    if parent:
        api("PATCH", "/repos/%s/git/refs/heads/%s" % (REPO, BRANCH), {"sha": sha, "force": True})
    else:
        api("POST", "/repos/%s/git/refs" % REPO, {"ref": "refs/heads/" + BRANCH, "sha": sha})
    print("提交: https://github.com/%s/commit/%s" % (REPO, sha))
    if tag:
        old = api("GET", "/repos/%s/git/ref/tags/%s" % (REPO, tag))
        if old:
            api("PATCH", "/repos/%s/git/refs/tags/%s" % (REPO, tag), {"sha": sha, "force": True})
            print("标签 %s 已更新" % tag)
        else:
            o = api("POST", "/repos/%s/git/tags" % REPO,
                    {"tag": tag, "message": tag, "object": sha, "type": "commit"})
            api("POST", "/repos/%s/git/refs" % REPO, {"ref": "refs/tags/" + tag, "sha": o["sha"]})
            print("标签 %s 已创建" % tag)
    return sha


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", required=True)
    ap.add_argument("--msg", required=True)
    ap.add_argument("--note", default="")
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    TOKEN = subprocess.check_output(["gh", "auth", "token"], text=True).strip()
    bump(a.version, a.note or a.msg)
    upload(a.msg, a.tag or ("v" + a.version))
