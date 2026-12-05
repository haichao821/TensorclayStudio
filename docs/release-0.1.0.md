# Tenclay 0.1.0

首个桌面版。界面从终端换成原生窗口承载本地网页界面，此后所有发布沿用这个形态。

构建 2026-12-05 14:06（+08:00），构建机 darwin/arm64，Go 1.26.0。

## 下载

按系统取一个，解压即用，不需要另装运行时：

| 系统 | 文件 |
| --- | --- |
| macOS（Apple 芯片） | `Tenclay-0.1.0-darwin-arm64.zip` |
| macOS（Intel） | `Tenclay-0.1.0-darwin-amd64.zip` |
| Windows（64 位） | `Tenclay-0.1.0-windows-amd64.zip` |
| Linux（64 位） | `Tenclay-0.1.0-linux-amd64.tar.gz` |
| Linux（ARM64） | `Tenclay-0.1.0-linux-arm64.tar.gz` |

`.app` 是 darwin 包的展开形态，要拖进「应用程序」时取它。

## 校验

把附件与 `SHA256SUMS` 下到同一目录，在该目录执行：

```
shasum -a 256 -c SHA256SUMS
```

Windows 用 `certutil -hashfile <文件名> SHA256` 逐个比对。哈希与 `release.json` 的 `artifacts` 逐条相符。

## 已知问题

两个 darwin 目标未产出 `.dmg`：构建时 `hdiutil create -size 65m -fs HFS+ …` 建空白镜像失败，报「操作不被允许」，并提示该写法已废弃（应改用 `diskutil image create`）。macOS 用户此版取 zip 包或 `.app`，修好后的版本补上 dmg。

## 这一版有什么

- 本构模型 50 个条目，界面 14 栏；加载路径 19 个实现
- 单元计算与三轴试验数据同图对比，矢量图直接出 SVG 与 PDF
- Paraview 帧集（`Simulation_Index.pvd` 与逐帧 VTK）与计算报告网页
- 用户子程序两种形态：Go 插件（ABI v2）与运行时脚本模型

历史四版（R2026V05 至 R2026M07）为终端界面，产物在仓库 `legacy/` 下作存档，不在此页分发。
