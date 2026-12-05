# 版本更新说明

按发布时间倒序。0.1.0 起的版本号即 git tag；此前的四版以 `R<年>M<月>` 标识，日期取各版 `CHECKSUM_v1.1.0.txt` 内的构建日期。

## 2026-12-05 目录重命名

历史产物归到 `legacy/` 一处，按种类分三个子目录；现用的三个目录用回英文原名：

| 原名 | 现名 | 内容 |
| --- | --- | --- |
| `bin/` | `legacy/bin/` | 2026-12 之前四版的可执行文件，冻结 |
| `archive/` | `legacy/archives/` | 那四版发版时的原始 zip，冻结 |
| `releases/` | `legacy/cases/` | 那四版随包发的算例与项目文件，冻结 |
| `examples/` | `examples/`（不变） | 跨版本共用算例 |
| `docs/` | `docs/`（不变） | 图片、PDF、说明 |
| `tools/` | `tools/`（不变） | 维护脚本 |

全部用 `git mv`，文件历史不断。仓库根 `SHA256SUMS` 的路径列同步改写，十三份文件的哈希未变。

同日先有一版中文目录名（`算例/`、`文档/`、`工具/`、`旧版程序/`、`旧版压缩包/`、`旧版随包算例/`），已撤回，理由是不符合项目内的英文命名习惯；两次改名都在提交历史里。

本文件下方各节写于重命名之前，其中的 `bin/`、`archive/`、`releases/` 按上表换算。`tools/reorganize_releases.py` 是 2026-12 整理的一次性脚本，路径按当时的目录名写死，未改写；现布局下跑它会预检报源缺失，不落任何改动。

## 0.1.0（桌面版首发，2026-12-05）

产物：五平台压缩包与 `.app`，作为 Release 附件发布，不进仓库。构建时间 2026-12-05 14:06（+08:00），构建机 darwin/arm64，Go 1.26.0。

| 目标 | 附件 |
| --- | --- |
| darwin/amd64 | `Tenclay-0.1.0-darwin-amd64.zip` |
| darwin/arm64 | `Tenclay-0.1.0-darwin-arm64.zip` |
| linux/amd64 | `Tenclay-0.1.0-linux-amd64.tar.gz` |
| linux/arm64 | `Tenclay-0.1.0-linux-arm64.tar.gz` |
| windows/amd64 | `Tenclay-0.1.0-windows-amd64.zip` |

界面：从终端界面改为原生窗口承载本地网页界面。此后所有发布采用该形态，终端界面不再维护。

产物缺陷：两个 darwin 目标的 `.dmg` 未产出。构建记录为 `hdiutil create -size 65m -fs HFS+ -volname Tenclay 0.1.0 …` 建空白镜像失败，`hdiutil` 同时提示该写法已废弃，应改用 `diskutil image create from/blank`；报错为「操作不被允许」。macOS 用户此版只能取 zip 包或 `.app`。

清单：五份包的 SHA-256 见附件 `SHA256SUMS`，与 `release.json` 的 `artifacts` 逐条相符。

## R2026M07（稳定版，2026-07-18）

产物：`legacy/bin/R2026M07/`；随包数据与项目文件：`legacy/cases/R2026M07/`。

界面：精简最下方的状态栏，微调左侧的模式切换按钮。

计算模式：删减不必要的操作节点。Source 节点提取模型预测结果与三轴试验结果；Layout 与 Figure 节点设置 Gnuplot 绘图参数；ARTIST 节点完成数据采样与单位变换。该绘图模式可一键生成矢量图。

下一步方向：用户子程序二次开发、多场耦合计算架构、参数自动反演。

## R2026M07 beta（2026-07-14）

对底层架构作了深度调整，重构界面布局与交互流程，降低长时间使用的信息密度与视觉疲劳，同时提升三轴试验数据处理与单元计算的效率。

功能取舍：删除 EIDIPAD（文本编辑）与 PAPERS（文献管理）两个功能页，不再维护非核心的文本与文献管理功能；核心精力集中于 KANBAN（看板）、TRIAX（三轴）与 MANUAL（手册）三个功能页。

界面：最上方增加独立一行，全局展示当前项目名称。菜单栏拆分布置，「打开项目」「保存项目」「计算」「中止」移到左上角独立区域；「Add Case」「Add Plot」移到左侧项目树顶部并简化为纯图标。右侧面板拆成两部分，上半部分随中间面板所选的本构模型、初始条件与实验类型展示相关信息，下半部分输出内置求解器的实时运行信息。

Case 节点：取消点击 Case 节点时弹出的操作窗，改为点击后中间面板与右侧面板同步刷新。中间面板展示对应 `.inp` 文件内容，原弹窗中的操作项转为中间面板上方的局部菜单，含导入内置求解器计算与重置参数。

DATA 节点：支持直接读取 GDS 等主流三轴设备采集的原始试验结果文件；新增「Open」按钮导入特定格式数据并自动转换为内置 `.sdb` 格式；中间面板下部增加表格预览。

本版目录与其稳定版逐字节相同，仓库中只保留稳定版目录，压缩包保留在 `legacy/archives/Tensorclay-R2026M07_beta-0714.zip`。

## R2026V07S01（2026-07-06）

产物：`legacy/bin/R2026V07S01/`；随包内容：`legacy/cases/R2026V07S01/`，含三份 `.sdb`、典型案例 JSON、四组 `workspace_plot_260525_00x` 的 `.plt` 与渲染 pdf，以及两张界面截图（已归入 `docs/`）。

本版处在 V05S02 与 M07 之间，构建日期 2026-07-06，两份产物的哈希与清单一致。原版更新说明未随仓库保存，改动内容待补记。

## R2026V05S02（2026-05-25）

正式实现专业绘图能力：在工作区左侧切换至画图模式，配置多个子图后生成 plt 脚本，点 Gnuplot 按钮输出 pdf。使用前需安装 Gnuplot。

修改界面布局并调整部分配色。

调整三轴试验结果导入方式，随包提供 `TensorClay典型案例-Gnuplot绘图模式.json` 作为示例项目。

## R2026V05（2026-05-11）

首次归档的版本，提供 Windows 与 macOS 两个平台的可执行文件，随包三轴试验数据集（`C5_G01`—`C5_G03` 的 `.sdb`）、示例项目 `土三轴压缩试验结果案例.json` 与 `Tensorclay Matrix Report.pdf`。

原说明：程序在终端中打开，建议将终端设为浅色主题；项目文件中的 DATA 路径需按个人环境调整。

## 2026-12 仓库整理

可执行文件从各版目录移入 `bin/<版本>/`（现 `legacy/bin/<版本>/`）并统一命名，八份哈希与各自版本的 `CHECKSUM_v1.1.0.txt` 逐条相符。

`Tensorclay-mac-R2026V07S01.exe` 实测为 PE32+ x86-64，即 Windows 产物，哈希等于该版清单的 `Tensorclay-cli.exe`，原文件名带 `-mac-` 属笔误，已更名为 `Tensorclay-R2026V07S01-windows-x86_64.exe`。

`Tensorclay-R2026M07_beta-版本测试文件.json` 更名为 `Tensorclay-R2026M07-版本测试文件.json`，去掉与所在稳定版不符的 beta 字样。

`Tensorclay-R2026M07_beta版本更新0714/` 整个目录删除：其 76 个文件与 `Tensorclay-R2026M07_stable版本更新0718/` 的对应文件逐字节相同（`.DS_Store` 除外），比对规则见 `tools/reorganize_releases.py`；压缩包留在 `legacy/archives/`。

删除 11 个 `.DS_Store` 与空目录 `tensorumats`。

删除根目录 `Tensorclay-R2026V05版本更新说明.md`：与 `releases/R2026V05/版本更新说明.md`（现 `legacy/cases/R2026V05/`）内容相同。

删除 `releases/R2026V05S02/`（现 `legacy/cases/R2026V05S02/`）内两张界面截图：与 `docs/` 保留的两份逐字节相同。

README 原有的一节标题写作 `Tensorclay-R2026V05S01版本更新`，仓库内无该版本目录；`Tensorclay-R2026V05版本更新/版本更新说明.md` 自身的标题为 `Tensorclay-R2026V05版本更新`。此处以版本目录名为准，S01 字样未沿用。

## SHA256SUMS 现状

仓库根清单的十三行与 `legacy/bin/`、`legacy/archives/` 逐条对应，路径列随 2026-12-05 的目录重命名同步改写。新增版本不向该清单追加条目。
