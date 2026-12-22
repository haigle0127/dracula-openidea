<p align="center"><img src="icon.svg" alt="Dracula" width="90" height="90"></p>

<h1 align="center">Dracula For openIDEA</h1>

<p align="center"><a href="README.md">English</a> · <strong>简体中文</strong></p>

<p align="center">把熟悉的那一抹粉紫，带到 OpenIDEA。</p>

<p align="center">
  <a href="https://github.com/haigle0127/dracula-openidea/releases/latest"><strong>下载离线包</strong></a> ·
  <a href="CHANGELOG.md">更新日志</a> ·
  <a href="https://github.com/haigle0127/dracula-openidea/issues">反馈问题</a> ·
  <a href="LICENSE">MIT 许可</a>
</p>

<p align="center">
  <img src="docs/preview.svg" width="100%" alt="同一段 Java 代码在 Dracula、Colorful 和 Alucard 三套配色中的效果">
</p>

[Dracula for JetBrains](https://github.com/dracula/jetbrains) 的独立社区移植版。一个插件，六款主题，覆盖工作台、编辑器、终端、运行控制台和 Git 差异视图。上图由主题文件中的真实色值绘制，底部色条取自控制台 ANSI 调色板。

## 先挑一款

| 配色 | 经典界面 | Islands 界面 | 最容易看出的区别 |
| --- | --- | --- | --- |
| 经典深色 | **Dracula For openIDEA** | · Islands | 深蓝灰底，粉色关键字、青色类型、绿色函数，保留原版蓝灰色注释 |
| 明亮深色 | · Colorful | · Islands Colorful | 注释更亮，橙色字段与浅灰色参数更容易分辨 |
| 暖白浅色 | · Alucard | · Islands Alucard | 暖白底，莓红关键字、紫色类型和绿色字符串 |

带 `·` 的名称都接在 `Dracula For openIDEA` 后面。每行的两款主题共用一套编辑器配色，Islands 版通过底色区分工具窗口和外框。喜欢经典的 Dracula，但觉得注释太暗？可以先试 **Colorful**。

## 安装

1. 打开 [最新发布页](https://github.com/haigle0127/dracula-openidea/releases/latest)，在 **Assets** 中下载以 `.oiplugin` 结尾的文件，无需解压。
2. 在 OpenIDEA 的 **设置 → 插件** 中点击齿轮，选择 **从插件包文件安装**（Install Plugin from Package File…），选中刚下载的文件。
3. 在插件详情中点击你喜欢的主题旁边的 **应用**。以后可从 **设置 → 外观与行为 → 外观 → 主题** 随时切换。

发布者为 [haigle0127](https://github.com/haigle0127)，插件 ID 为 `haigle0127.dracula-openidea`。每个正式版离线包均附带发布者签名及独立的 SHA-256 校验文件。主题只有静态数据，不加载可执行模块，不申请网络、文件访问或进程权限。

**切换后代码颜色没变？** 将 **设置 → 编辑器 → 配色方案** 调回 **主题默认**（Theme default）。如果只想换代码配色，也可以在这里单独选择。自定义强调色会覆盖主题的部分按钮配色。

## 我为什么要移植它

我很喜欢 [OpenIDEA](https://openidea.sh/zh/contribute/setup) 给主题作者留的自由。项目树、编辑器、终端都能细调，界面主题和代码配色还能分开选。最让我惊喜的是，这一切用几份数据文件就能做到。想给每天写代码的地方换个颜色，连一行插件运行时代码都不用写。这个设计很漂亮。

把 Dracula 搬过来，最先对上的当然是 `#282a36`。可背景一对，旁边那条发灰的行号栏反倒更显眼了。再看一段 Java，注解和泛型参数也还没回到熟悉的颜色。于是我又翻回原版 XML，逐项对照，把这些地方一处处补上。

要说这次移植哪里最让我「呕心沥血」，就是那些单看一张截图很难留意的小地方。深色项目树里的 Git 删除标记够不够醒目？Alucard 的光标移到函数上时，函数名会不会和当前行融在一起？我把六款主题各自的前景色和背景色配成对，算过对比度，再回头调色。经典版的注释我还是舍不得改，给喜欢亮一点的朋友保留了 Colorful。

## 致谢

感谢 [Zeno Rocha](https://zenorocha.com/) 和 [Dracula 社区](https://draculatheme.com/about)。我一直觉得 Dracula 最妙的地方，是敢把粉、紫、绿、黄都放在同一屏里，还能让人一眼顺着颜色读懂代码。

特别感谢 [Zihan Ma](https://github.com/WhiteVermouth) 和 [JetBrains 版的贡献者们](https://github.com/dracula/jetbrains/graphs/contributors)。从语言细节到控制台，再到暖白的 Alucard，你们长期打磨的配色，是这份移植最重要的底稿。也感谢 [OpenIDEA 团队](https://github.com/l0ng-ai/openidea) 提供清晰的主题规范、转换工具和开放的插件生态。

本项目由 **haigle0127** 独立移植和维护。原版配色和图标取自 [dracula/jetbrains 的 8498ba7 版本](https://github.com/dracula/jetbrains/tree/8498ba7de549244b4307b30abc8ae0c26d270c38)，保留上游 [MIT 版权声明](LICENSE)。图标的填充样式已转换为 SVG 展示属性。

## 本地修改与打包

对照 [主题插件规范](https://openidea.sh/en/plugins/guides/themes) 修改 `themes/*.theme.json` 中的界面颜色，或修改 `themes/*.scheme.json` 中的编辑器和终端颜色。两者的配对关系写在 [plugin.toml](plugin.toml) 里。可以直接从磁盘安装项目目录。

安装 [OpenIDEA 插件工具](https://openidea.sh/en/plugins/quickstart) 后，在仓库根目录执行以下命令。预览脚本只需要 Python 3.11 或更高版本。

```sh
python scripts/preview.py
openidea-plugin check .
openidea-plugin pack . --out preview.oiplugin
openidea-plugin check preview.oiplugin
```

上面的命令生成本地未签名包。正式发布时按 [签名指南](https://openidea.sh/en/plugins/publishing/packaging) 在本机签名，上传至对应版本的 GitHub Release，再向 [OpenIDEA 社区注册表](https://github.com/l0ng-ai/openidea-plugins) 提交版本、下载地址和 SHA-256。
