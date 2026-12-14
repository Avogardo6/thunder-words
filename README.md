# 雷霆词语生成器

把字库换成「西瓜奶茶」，点一下，抽出了「茶奶西西瓜」。点 **认真解释**，还能看它怎么自圆其说。

[下载 Android 安装包](https://github.com/Avogardo6/thunder-words/releases/latest/download/thunder-words.apk) ｜ [下载离线 HTML](https://github.com/Avogardo6/thunder-words/releases/latest/download/thunder-words.html) ｜ [32 秒操作演示](https://github.com/Avogardo6/thunder-words/releases/latest/download/demo.mp4)

![像素雷云下的四条生成结果和操作按钮](docs/preview.png)

## 玩法

用浏览器打开下载好的 HTML，或从源码目录打开 `index.html`。首次显示一组示例，点 **再来一组** 或按空格键抽新词。

| 格式 | 示例 |
| --- | --- |
| AB | 霆尿 |
| ABC | 鬼蒸咪 |
| ABCCD | 痞绷球球蛋 |
| AB是个啥CD | 阴尿是个啥飞麻 |

- **编辑字库** 至少填四个不同的汉字。偏爱词组有机会直接成为开头的 AB。只想用自己填的单字时，记得清空偏爱词组。
- **认真解释** 用本地模板为四个词编释义，纯属虚构。
- **复制** 点词条右侧图标复制一个，或点「复制全部」一次带走四个。
- **历史记录** 保留最近的 30 组不同结果，点选即可恢复。字库和音效开关也保存在本机。

网页和 Android 版都能离线使用，不需要账号、服务器或 API 密钥。Android 版使用系统 WebView，最低系统版本为 Android 8.0，建议使用更新的 WebView。清理应用数据或浏览器站点数据会清掉本地记录。

## 修改页面

页面模板和交互逻辑在 [tools/interface.html](tools/interface.html)，点阵字标、雷云和天空由 [tools/pixels.py](tools/pixels.py) 绘制。改动后在仓库根目录执行以下命令，重新生成 `index.html` 和 `android/icon.png`。

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install Pillow==13.0.0
python3 tools/build.py
```

## 构建 Android 版

在 macOS 或 Linux 上准备 JDK 17、Android SDK Platform 35、Build Tools 35.0.0，以及 Bash、OpenSSL、zip、unzip。将 `ANDROID_HOME` 指向 SDK，确保能调用 `java`、`javac` 和 `keytool`。

```sh
bash android/build.sh
```

输出文件为 `build/thunder-words.apk`。脚本会验证签名、检查对齐，并比较 APK 中的 HTML 与仓库文件。首次构建会在本地 `.sign/` 中生成独立签名材料，请勿提交该目录。自行构建的 APK 与发布版签名不同，无法直接覆盖安装。

## 运行测试

测试使用 Node.js 和 Playwright，在离线环境下检查六种窗口尺寸、复制、解释、字库校验、100 轮抽词和历史恢复。

```sh
npm install --no-save --package-lock=false playwright
npx playwright install chromium
node tests/smoke.cjs
```

已有 Chrome 时，可跳过下载 Chromium，改用 `CHROME_CHANNEL=chrome node tests/smoke.cjs`。

## 许可

[MIT](LICENSE)
