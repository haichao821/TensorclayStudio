# Tenclay

TensorClay主要用于模拟土体单元试验并研究其本构关系。该工具最初是我在攻读博士学位期间编写的命令行程序；工作后，我将其改写为TUI程序，在终端中构建了一套较为高效的操作界面。为进一步提升用户体验，我借助自主开发的AI编程工具，使用JavaScript对整个系统进行了重写。

近期，我已在交流群中发布TensorClay预览版，并同步上线了官方网站。后续将对GitHub仓库进行改进，以便大家下载和测试。自洛阳会议以来，我一直致力于此项工作，期间经历了不少困难。不过，看到交流群日渐活跃、系统逐步完善，且公众号持续运营，我仍觉得所有付出都是值得的。

如今，官方网站已完成繁琐的审批和建站流程，正式上线。后续将逐步完善网站文档，帮助大家更好地了解TensorClay这一工具。在我看来，TensorClay的主要优势体现在以下几个方面：

- 内置专业求解器，可用于实现不同类型的本构模型，并开展多应力路径单元试验；
- 提供统一的数据格式，用于描述土体三轴试验数据及本构模型计算结果。该格式可用于解析不同厂家三轴仪采集的数据，相关功能模块已完成测试，并计划在TensorClay后续版本中正式启用；
- 内置AI智能体，可通过对话形式分析计算结果，这是TensorClay的一项主要特色。后续还可考虑将AI智能体与本构模型的应力积分算法相结合，在理论研究方面开展一些有趣的探索；
- 更为重要的是，TensorClay提供直观的操作界面，用户无需输入复杂指令即可完成计算和绘图任务，因此在《高等土力学》等课程的教学中具有良好的应用前景。

回顾TensorClay的早期版本，我未曾想到它会发展至今天的形态，也未曾想到自己会为此投入如此多的时间和精力。尽管TensorClay已取得长足进步，但若要成为实用的科研工具，仍需构建用户子程序开发模块。我此前已进行过一些尝试，从技术角度看，这一设想完全可行。

可执行文件在 `release/<版本>/` 目录内，按平台取一个包，解压后即可使用。官方网站 <https://www.tensorclay.com>；安装包与源码内的产品名是 Tenclay，官网与文档写作 TensorClay，指同一产品。源码不公开。

## 界面

自 0.1.0 起，界面由原生窗口承载的本地网页构成。下列三张是 0.1.0 的界面截图。

![三轴计算模块：工程、土体与本构模型、加载路径，右侧为应力应变曲线](docs/ui-triax.png)

![语义交互：自然语言驱动的模型匹配与参数建议](docs/ui-ai.png)

![数据展示与出图：试验数据与计算曲线同图比较，矢量导出](docs/ui-data.png)

## 在程序里做什么

| 步骤 | 内容 |
| --- | --- |
| 建工程 | 一个工程一个 `.triax` 文件，记录土体、模型、参数、加载路径与初始状态 |
| 定土体与模型 | 从模型表选定本构模型，参数逐项填写，可存为参数组 |
| 设路径与初始状态 | 选定加载路径；初始孔隙比、前期固结压力、吸力等初值在同一处给定 |
| 计算 | 沿指定路径积分，输出应力、应变、孔压、体变随加载的变化 |
| 对图 | 导入 `.sdb` 试验数据，试验曲线与计算曲线同图；可导出 Gnuplot 脚本改稿 |
| 交付 | 矢量图 SVG 与 PDF；Paraview 帧集；计算报告网页 |

输入文件包括：工程文件 `.triax`、试验数据文件 `.sdb`、输入卡文件 `.inp`。

| 项 | 内容 |
| --- | --- |
| 本构模型 | 临界状态、UH 系列、广义塑性、亚塑性、下加载面、非饱和、THM 耦合等类，另有用户子程序模型 |
| 加载路径 | 三轴、$K_0$、定 $p$、定 $q$、非饱和、双轴、单剪、等向压缩、一般应变控制 |
| 平台 | macOS arm64/amd64、Linux amd64/arm64、Windows amd64 |
| 获取 | 可执行文件在 `release/<版本>/`；算例与历史产物在仓库内 |

版权所有：lihaichao，中国民航大学交通科学与工程学院。

## 仓库结构

```
examples/           跨版本共用的算例（现用）
docs/               图片、PDF、说明（现用）
tools/              维护脚本（现用）
release/            各版本可执行文件与校验清单（现用）
legacy/bin/         2026-12 之前四版的可执行文件（冻存）
legacy/archives/    那四版发版时的原始 zip（冻存）
legacy/cases/       那四版随包发的算例与项目文件（冻存）
```

`legacy/` 下的三个目录是历史存档，只读，不写入任何新版本；`examples/`、`docs/`、`tools/`、`release/` 还在更新。可执行文件在 `release/<版本>/` 目录下。

## 本构模型

模型按类分栏列在下拉与参数面板中，每栏对应一个前缀：

| 栏 | 前缀 | 栏 | 前缀 |
| --- | --- | --- | --- |
| Critical State Models (Cam-Clay) | CSM | Non-orthogonal Elastoplasticity Models | NOEP |
| UH Series Models (Clay & Sand) | UH | Non-orthogonal Generalized Plasticity Models | NOGP |
| Simsand Series Models (Sand) | SIM | Generalized Plasticity Models | GPM |
| CASM Series Models (Unified) | CASM | Structured & Cemented Soils | STR |
| Bounding Surface Models | BSM | Unsaturated Soil Mechanics | UNS |
| Subloading Surface Models | SSM | THM Coupled Models | THM |
| Hypoplasticity Models | HYPO | User Subroutine Models | USR |

各模型带简短标识（如 UH-Clay、CSUH、CASM、SANISAND-MD2004、Màsin 系列），参数表与应力张量规约按模型逐一给出。

模型表受可见性判据约束：标记为 private 的模型需持有相应授权后才出现在下拉与参数面板中，隐藏件数可核对，但名称不外露。参数表与应力张量规约对 ZSOIL25 LTYPE2 约定那一栏按该约定取值。

## 加载路径

实现的加载路径：

- 三轴：排水、不排水
- $K_0$：常规、应力控制、非饱和
- 定围压：定 $p$、定 $q$、应力方向控制、恒温
- 非饱和：定吸力、膨胀压力
- 双轴：排水、不排水
- 单剪：排水、不排水
- 等向压缩
- 一般应变控制（全张量）
- Bardet 试验数据库路径与 THM 数据库路径 （温控模块尚在开发过程中）

## 求解

步进器按模型类型分流：率型与亚塑性各有子步与动力步，另有内部状态步与 THM 子步；静力与动力加载分开施加。显式率型积分与弹塑性一致性切线对步长与收敛的要求不同，因此不采用一条通用积分器适用于所有模型。

## 输出

图件。内建矢量出图内核，直接输出 SVG 与 PDF；版式、字号、线宽由印宽推算，同一输入重跑可得同一张图；另可导出 Gnuplot 脚本，供外部渲染或改稿。

后处理。Paraview 帧集（`Simulation_Index.pvd` 与逐帧 VTK），时间轴与 ParaView 自身的索引一致。

报告。计算报告渲染为网页，可在窗口内或在系统浏览器中查看。

## 窗口与单实例

该程序通过原生窗口呈现本地网页界面，不提供命令行子命令，仅识别 `--version`、`--help` 和 `--replace` 三个参数。默认情况下，程序不会接管已运行的实例：若另一个实例正在运行，新启动的进程将输出该实例的监听地址后退出。只有显式指定 `--replace` 参数时，程序才会终止当前正在运行的实例。接管操作会根据记录的 PID 发送信号；若多个程序共用同一配置目录，可能会误将其他程序终止。

窗口进程无法附加到终端。若启动失败，请先查看启动日志：macOS 上的路径为 `~/Library/Application Support/tenclay/launch.log`。

## 数据落点

按以下顺序确定根目录，优先级较高者胜出：`TENSORCLAY_APP_DIR`；由数据中心注入的家目录；`<home>/Documents/TensorStation`；`<home>/Documents/Tenclay`；从可执行文件所在位置逐级向上查找（须通过骨架校验）；`os.UserConfigDir()/tenclay`；最后使用 `.`。

| 变量 | 作用 |
| --- | --- |
| `TENSORCLAY_APP_DIR` | 主目录根，优先级最高 |
| `TENSORCLAY_DATA_DIR` | 数据目录根 |
| `TENSORCLAY_DATAMAP_DB` | 数据中心数据库路径 |
| `TENSORCLAY_TRIAX_DIR` | 三轴工程根 |
| `TENSORCLAY_DESKTOP_STATE_DIR` | 界面状态目录 |
| `TENSORCLAY_LOG_LEVEL` | 日志等级 |
| `TENSORCLAY_NO_BROWSER` | 报告不拉起系统浏览器 |

## 算例

`examples/` 收不绑版本、要长期给人看的算例，约定见 [examples/README.md](examples/README.md)。一个子目录对应一个算例，自带一份 `README.md`，写清：对象与土性来源、模型与参数来源、路径与边界条件、附图的判读口径。

旧版随包发的算例在 `legacy/cases/<版本>/` 内，目录名即老版本号，内容保持发版时的原样。

## 获取与发版方式

可执行文件随仓库分发，放在 `release/<版本>/` 内：各平台压缩包、`SHA256SUMS`、`release.json`，macOS 另有 `Tenclay.app` 与 dmg。在网页上点开目录，即可下载单个文件，无需 clone。

tag 与版本号同名：0.1.0 起的版本号即 tag（`0.1.0`），包的命名 `Tenclay-<版本>-<平台>-<架构>.<后缀>` 也由它派生。历史四版使用 `R<年>M<月>` 格式且未打 tag，不作为今后的命名规则。

## 版本索引

| 版本 | 发布日期 | 程序位置 | 算例位置 | 说明 |
| --- | --- | --- | --- | --- |
| 0.1.0 | 2026-12-05 | `release/0.1.0/` | — | 首个桌面版：原生窗口取代终端界面 |
| R2026M07（stable） | 2026-07-18 | `legacy/bin/R2026M07/` | `legacy/cases/R2026M07/` | TensorClay 终端界面时代最后一版 |
| R2026V07S01 | 2026-07-06 | `legacy/bin/R2026V07S01/` | `legacy/cases/R2026V07S01/` | 原版更新说明未随仓库保存 |
| R2026V05S02 | 2026-05-25 | `legacy/bin/R2026V05S02/` | `legacy/cases/R2026V05S02/` | 引入 Gnuplot 专业绘图模式 |
| R2026V05 | 2026-05-11 | `legacy/bin/R2026V05/` | `legacy/cases/R2026V05/` | 最初归档的一版 |

上列四版属 TensorClay 产品线，产物结构与 0.1.0 不同：项目文件为 `.json`，界面在终端内。它们的可执行文件已在 git 历史里，作为历史存档保留。0.1.0 起的产物放 `release/<版本>/`。

M07 的 beta 版（2026-07-14）目录副本已删除，压缩包保留在 `legacy/archives/Tensorclay-R2026M07_beta-0714.zip`，核对方式见 CHANGELOG 的「2026-12 仓库整理」。各版改动见 [CHANGELOG.md](CHANGELOG.md)。

## 校验

仓库根的 `SHA256SUMS` 覆盖 `legacy/bin/` 与 `legacy/archives/` 共 13 份文件。这批文件自 2026-12 起冻结，内容不再变动；目录重命名时只改了清单里的路径列，哈希未改。在仓库根执行：

```
shasum -a 256 -c SHA256SUMS
```

`release/<版本>/SHA256SUMS` 覆盖该版本目录内的平台包与载件。进入该目录执行 `shasum -a 256 -c SHA256SUMS`（macOS/Linux）；Windows 用 `certutil -hashfile <文件名> SHA256` 逐个比对。

各版 `legacy/cases/<版本>/CHECKSUM_v1.1.0.txt` 是发版时生成的构建清单，其内路径写作 `build/Tensorclay-cli.exe` 与 `build/Tensorclay-cli-mac`，即构建机上的路径，与本仓库的文件名不同，核对时按哈希值比对，不能直接交给 `shasum -c`。八份历史可执行文件的哈希与各自版本的清单逐条相符。清单内 `Version` 字段五份均写作 v1.1.0，只有 `Date` 不同；产品版本号以目录名标识为准。

## 文档

- [系统配置说明](docs/TensorClay-系统配置说明.pdf)
- 上一代界面：[本构模型参数配置界面](docs/TensorClay-本构模型参数配置界面.png)、[专业绘图模式配置界面](docs/TensorClay-专业绘图模式配置界面.png)
