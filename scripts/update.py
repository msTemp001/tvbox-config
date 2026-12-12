#!/usr/bin/env python3
"""TVBox 私人配置合并脚本（无第三方依赖）。

读取 rules.json → 拉取上游配置 → 按规则保留/删除站点 → 追加自定义站点（B站）
→ 输出 tvbox.json。__REPO__ 占位符在 GitHub Actions 里会自动替换为真实仓库名。
"""
import json
import os
import sys
import urllib.request

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RULES_PATH = os.path.join(BASE, "rules.json")
OUT_PATH = os.path.join(BASE, "tvbox.json")


def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "okhttp/3.15"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def matched(key, patterns):
    return any(key == p or key.startswith(p) for p in patterns)


def main():
    with open(RULES_PATH, encoding="utf-8") as f:
        rules = json.load(f)

    base = None
    for url in rules.get("upstream", []):
        try:
            data = fetch_json(url)
        except Exception as exc:  # 单个上游失败不影响其他
            print("skip upstream:", url, "|", exc)
            continue
        if isinstance(data, dict) and "sites" in data:
            base = data
            break
    if base is None:
        print("ERROR: no usable upstream config", file=sys.stderr)
        sys.exit(1)

    sites = base.get("sites", [])
    keep = rules.get("keep_prefix", [])
    drop = rules.get("drop_contains", [])
    if keep:
        sites = [s for s in sites if matched(str(s.get("key", "")), keep)]
    if drop:
        sites = [s for s in sites if not any(d in str(s.get("key", "")) for d in drop)]

    # 自定义站点按 key 去重，避免与上游重复
    seen = {s.get("key") for s in sites}
    for site in rules.get("custom_sites", []):
        if site.get("key") not in seen:
            sites.append(site)
            seen.add(site.get("key"))

    base["sites"] = sites
    base["warning"] = "私人聚合配置，仅供个人学习交流。"

    # --- 按 rules.json 修复：统一 spider + 替换不可达 jar ---
    if rules.get("spider"):
        base["spider"] = rules["spider"]
    jar_replace = rules.get("jar_replace", {})
    if jar_replace:
        for s in sites:
            j = str(s.get("jar", ""))
            if not j:
                continue
            for bad, good in jar_replace.items():
                if bad in j:
                    s["jar"] = j.replace(bad, good)
                    break

    repo = os.environ.get("GITHUB_REPOSITORY", "msTemp001/tvbox-config").split("/")[-1]
    text = json.dumps(base, ensure_ascii=False, indent=2).replace("__REPO__", repo)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote:", OUT_PATH, "| sites:", len(sites), "| repo:", repo)


if __name__ == "__main__":
    main()
