<p align="center"><img src="icon.svg" alt="Dracula" width="90" height="90"></p>

<h1 align="center">Dracula For openIDEA</h1>

<p align="center"><strong>English</strong> · <a href="README.zh-CN.md">简体中文</a></p>

<p align="center">Bring Dracula’s signature pink and purple to OpenIDEA.</p>

<p align="center">
  <a href="https://github.com/haigle0127/dracula-openidea/releases/latest"><strong>Download the plugin</strong></a> ·
  <a href="CHANGELOG.md">Changelog (Chinese)</a> ·
  <a href="https://github.com/haigle0127/dracula-openidea/issues">Report an issue</a> ·
  <a href="LICENSE">MIT license</a>
</p>

<p align="center">
  <img src="docs/preview.svg" width="100%" alt="The same Java code in Dracula, Colorful, and Alucard">
</p>

An independent community port of [Dracula for JetBrains](https://github.com/dracula/jetbrains). One plugin gives you six themes for the workbench, editor, terminal, run console, and Git diffs. The preview uses colors from the theme files, with a strip of ANSI console colors along the bottom of each panel.

## Pick a theme

| Palette | Classic UI | Islands UI | What stands out |
| --- | --- | --- | --- |
| Dracula | **Dracula For openIDEA** | · Islands | Pink keywords, cyan types, green functions, and the original blue-gray comments on a dark background |
| Colorful | · Colorful | · Islands Colorful | Brighter comments, orange fields, and light gray parameters |
| Alucard | · Alucard | · Islands Alucard | Berry-red keywords, purple types, and green strings on a warm ivory background |

In OpenIDEA, each name starting with `·` follows `Dracula For openIDEA`. Both themes in each row share an editor color scheme. The Islands variant uses separate background colors for tool windows and the surrounding frame.

Love classic Dracula but find the comments a little dim? Try **Colorful** first.

## Install

1. Open the [latest release](https://github.com/haigle0127/dracula-openidea/releases/latest). Under **Assets**, download the file ending in `.oiplugin`. No need to unpack it.
2. In OpenIDEA, go to **Settings → Plugins**, click the gear icon, and choose **Install Plugin from Package File…**. Select the file you downloaded.
3. On the plugin details page, click **Apply** next to your preferred theme. You can switch later under **Settings → Appearance & Behavior → Appearance → Theme**.

[haigle0127](https://github.com/haigle0127) publishes this plugin as `haigle0127.dracula-openidea`. Each release includes a signed package and a separate SHA-256 checksum file. The plugin contains only static theme data and assets. It runs no code and requests no permissions.

**Did the UI change while your code colors stayed the same?** Set **Settings → Editor → Color Scheme** to **Theme default**. You can also choose a scheme there to change just the editor colors. A custom accent color can override some button colors.

## Why I ported Dracula

One thing I love about [OpenIDEA](https://openidea.sh/en/contribute/setup) is how much control it gives theme authors. I can fine-tune the project tree, editor, and terminal, and you can mix your favorite UI with a different editor scheme. The best part? A few data files do it all. I didn’t have to write a single line of runtime code to change the look of the place where I spend my day writing code.

The first color I matched was Dracula’s familiar background, `#282a36`. That made the gray gutter behind the line numbers stand out. Java annotations and generic type parameters still looked off, too. So I went back to the original XML and matched the colors one by one.

I poured the most care into details you might miss in a screenshot. Can you spot a deleted file in a dark project tree? In Alucard, can you still read a function name when the cursor lands on its line? I checked foreground and background contrast across all six themes and adjusted the colors. I couldn’t bring myself to change Dracula’s classic comments, so I kept Colorful for anyone who likes them brighter.

## Credits

Thank you to [Zeno Rocha](https://zenorocha.com/) and the [Dracula community](https://draculatheme.com/about). What I’ve always loved about Dracula is how pink, purple, green, and yellow can share a screen and still guide your eye through the code.

Special thanks to [Zihan Ma](https://github.com/WhiteVermouth) and the [JetBrains theme contributors](https://github.com/dracula/jetbrains/graphs/contributors). Your work on language-specific highlighting, console colors, and the warm Alucard palette gave me a wonderful starting point. Thanks also to the [OpenIDEA team](https://github.com/l0ng-ai/openidea) for the clear theme guide, the conversion tools, and an open plugin ecosystem.

**haigle0127** independently ported and maintains this project. The original colors and icon come from [dracula/jetbrains at 8498ba7](https://github.com/dracula/jetbrains/tree/8498ba7de549244b4307b30abc8ae0c26d270c38). The [MIT license](LICENSE) preserves the upstream copyright notice. I converted the icon’s fill styles to SVG presentation attributes.

## Customize and package locally

Edit `themes/*.theme.json` for UI colors and `themes/*.scheme.json` for editor and terminal colors. [plugin.toml](plugin.toml) pairs each theme with its editor scheme. See the [OpenIDEA theme guide](https://openidea.sh/en/plugins/guides/themes) for the available settings. You can install the project directory directly from disk.

To regenerate the preview and build a local package, install the [OpenIDEA plugin CLI](https://openidea.sh/en/plugins/quickstart) and run these commands from the repository root. The preview script requires Python 3.11 or later.

```sh
python scripts/preview.py
openidea-plugin check .
openidea-plugin pack . --out preview.oiplugin
openidea-plugin check preview.oiplugin
```

These commands produce an unsigned local package. For a public release, [sign the package locally](https://openidea.sh/en/plugins/publishing/packaging), upload it to the corresponding GitHub Release, and submit the version, download URL, and SHA-256 checksum to the [OpenIDEA community registry](https://github.com/l0ng-ai/openidea-plugins).
