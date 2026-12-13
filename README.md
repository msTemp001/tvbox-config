# TVBox 私人精选配置

经联想小新Pad（平板）实测可用的最终配置，**人工维护，禁用自动更新**。

## 文件

| 文件 | 说明 |
|---|---|
| `tvbox.json` | 主配置，9 个精选源（无重复、无片单/广告） |
| `jar/fan.txt` | 饭太硬核心 jar，md5 `260ed9feb9da3e76147be7ee9e017005` |
| `jar/newwex.jar` | newwex 核心 jar，md5 `0820e221d17afac4239893ffea24e065` |

## 9 个源

- fty 系（jar=fan.txt）：玩偶、厂长、花生、荐片、新6V
- newwex 系（jar=newwex.jar）：配置中心、师兄、柚子、漫短小红

## 使用

配置里 spider/jar 用 `clan://localhost/jar/xxx` 本地协议。使用前先把两个 jar 放到设备的 `/sdcard/jar/`：

```powershell
adb -s <设备> push jar/fan.txt /sdcard/jar/fan.txt
adb -s <设备> push jar/newwex.jar /sdcard/jar/newwex.jar
adb -s <设备> push tvbox.json /sdcard/finalr.json
```

然后在 TVBox 配置地址填 `clan://localhost/finalr.json`。

## 维护

- **不要**启用自动更新：tvbox.json 是人工筛选的精选源，自动合并会覆盖成不可用的一大堆。
- 增删源：本地改好 tvbox.json 后 `git push` 即可。
- jar 丢失可从 GitHub 重新下载（见文件 md5）。

## 其他可用方案（不在本配置内）

- 淘片直连：`https://taopianapi.com/cjapi/mc/vod/json.html`（纯 API，不需 jar）
- BBLL：B站客户端，扫码登录，播放/刷新正常
