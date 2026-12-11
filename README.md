# 私人 TVBox 聚合配置（含 B 站）

仓库：`msTemp001/tvbox-config`（public）。App 配置地址填：

```
https://raw.githubusercontent.com/msTemp001/tvbox-config/main/tvbox.json
```

国内若 raw 慢/不通，换镜像前缀（任选一个可用的）：

```
https://gh-proxy.com/https://raw.githubusercontent.com/msTemp001/tvbox-config/main/tvbox.json
https://cdn.jsdelivr.net/gh/msTemp001/tvbox-config@main/tvbox.json
```

## 文件说明

| 文件 | 作用 |
|---|---|
| `tvbox.json` | App 直接订阅的主配置 |
| `rules.json` | **你主要改这个**：上游地址、保留/删除规则、自定义站点 |
| `biliext/Bili.json` | B站分类（首页推荐用） |
| `biliext/Bangumi.json` | B站追番分类 |
| `cookie.example.txt` | cookie 模板，**不要上传真实 cookie** |
| `scripts/update.py` | 合并脚本，无第三方依赖 |
| `.github/workflows/update.yml` | 每天 02:00 / 14:00 自动更新 |

## 增删改站点

全部在 `rules.json` 里做：

- **加站点**：往 `custom_sites` 里加一条（从别的 JSON 整条复制，注意带 `jar`）。
- **删站点**：把它的 key 前缀加进 `drop_contains`，或在 `keep_prefix` 里去掉。
- **换上游**：改 `upstream` 数组，第一个能拉到 `sites` 的生效。

改完 push，工作流会重新生成 `tvbox.json`；也可以到 Actions 里点 **Run workflow** 手动触发。

占位符已替换为真实仓库名 `tvbox-config`。

## B 站 cookie（关键，且必须放电视本地）

cookie 含登录态，**绝不能进 public 仓库**。做法：

1. 浏览器登录 bilibili.com → F12 → Network → 刷新 → 点任意 `api.bilibili.com` 请求 → Request Headers → Cookie，复制整行。
2. 按 `cookie.example.txt` 的格式，存成纯文本，放到电视 `/sdcard/XYQTVBox/bilicookie.txt`。
   - 用 TVBox 推送网页 `http://192.168.123.18:9978/` 上传，或 `adb push`。
3. `Bili.json` 里的 `clan://XYQTVBox/bilicookie.txt` 就是指向这个文件，无需改。
4. SESSDATA 约 1 个月过期，过期后 B站源失效，重复第 1 步更新即可。

## "刷新"怎么实现

B站条目设了 `"changeable": 1`，在 TVBox 首页对应位置按**换一换/刷新**键即可换一批内容。
注意这是 TVBox 的影视列表机制，不是 B站 App 的推荐信息流。

## 已知限制

- B站源走 App 内置 `csp_Bili` 类（在 spider.jar 里）。个别分支若没这个类会空白，届时换分支或换 jar。
- 配置里的 `jar` 指向饭太硬 `spider.jar`（经 gh-proxy 加速）。电视若访问 gh-proxy 不通，需换成电视能直连的 jar 地址。
- 上游失效时合并脚本会保留 `custom_sites`（B站），不会把你的配置清空。
