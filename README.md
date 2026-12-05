# Tenclay

土的本构模型计算程序。在程序里建一个三轴工程，指定土体、本构模型与参数、加载路径，算出单元试验的应力应变响应；导入室内三轴试验数据，把试验曲线与计算曲线绘在同一组图上比较；图件导出为 SVG 与 PDF，计算结果另存为 Paraview 帧集。

可执行文件在仓库的 `release/<版本>/` 目录内，按平台取一个包，解压后即可使用。

官方网站 <https://www.tensorclay.com>。安装包与源码内的产品名是 Tenclay，官网与文档写作 TensorClay，指同一产品。

可执行文件随仓库分发：一个版本一个 `release/<版本>/` 目录，内含各平台包、`SHA256SUMS` 与 `release.json`。算例在 `examples/`；2026-12 之前四版的产物在 `legacy/` 作历史存档。0.1.0 是首个桌面版，此前四版为终端界面。源码不公开。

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

`legacy/` 下的三个目录是历史存档，只读，不写入任何新版本；`examples/`、`docs/`、`tools/`、`release/` 还在更新。可执行文件在 `release/<版本>/`。

## 界面

自 0.1.0 起，界面由原生窗口承载的本地网页构成。下列两张图是上一代（TensorClay）的配置界面，0.1.0 的截图待补。

![本构模型参数配置界面](docs/TensorClay-本构模型参数配置界面.png)

![专业绘图模式配置界面](docs/TensorClay-专业绘图模式配置界面.png)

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

各模型带简短标识（如 UH-Clay、CSUH、CASM、SANISAND-MD2004、Màsin 系列），参数表与应力张量规约逐模型给出。

模型表受可见性判据约束：标记为 private 的模型需持有相应授权才出现在下拉与参数面板中，隐藏件数可核对而名称不外列。参数表与应力张量规约对 ZSOIL25 LTYPE2 约定那一栏按该约定取值。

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
- Bardet 试验数据库路径与 THM 数据库路径

## 求解

步进器按模型类型分流：率型与亚塑性各有子步与动力步，另有内部状态步与 THM 子步；静力与动力加载分开施加。显式率型积分与弹塑性一致性切线对步长与收敛的要求不同，因此不采用一条通用积分器适用于所有模型。

## 输出

图件。内建矢量出图内核，直接输出 SVG 与 PDF；版式、字号、线宽由印宽推算，同一输入重跑可得同一张图；另可导出 Gnuplot 脚本，供外部渲染或改稿。

后处理。Paraview 帧集（`Simulation_Index.pvd` 与逐帧 VTK），时间轴与 ParaView 自身的索引一致。

报告。计算报告渲染为网页，可在窗口内或在系统浏览器中查看。

## 用户子程序

两种形态：Go 插件（ABI v2）与运行时脚本模型。脚本件并入模型表，落在 User Subroutine Models 一栏，与内建件一样参与参数配置与出图。

## 窗口与单实例

程序以原生窗口承载本地网页界面，不提供命令行子命令，只识别 `--version`、`--help`、`--replace` 三个参数。缺省不接管：另一个实例在运行时，新进程会把监听的地址报出来然后退出；只有显式使用 `--replace` 才会终止正在运行的实例。接管按记录里的 pid 投信号，配置目录共用时可能误杀到其他程序。

窗口进程没有终端可依附，启动失败时先读启动记录：macOS 上 `~/Library/Application Support/tenclay/launch.log`。

## 数据落点

按下列次序定根，靠前者赢：`TENSORCLAY_APP_DIR`；数据中心注入的家根；`<home>/Documents/TensorStation`；`<home>/Documents/Tenclay`；由可执行文件位置逐级上溯（需通过骨架校验）；`os.UserConfigDir()/tenclay`；末档 `.`。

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

`examples/` 收不绑版本、要长期给人看的算例，约定见 [examples/README.md](examples/README.md)。一个子目录对应一个算例，自带一份 `README.md`，写清：对象与土性来源、模型与参数出处、路径与边界条件、附图的判读口径。

旧版随包发的算例在 `legacy/cases/<版本>/` 内，目录名即老版本号，内容保持发版时的原样。

## 获取与发版方式

可执行文件随仓库分发，放在 `release/<版本>/` 内：各平台压缩包、`SHA256SUMS`、`release.json`，macOS 另有 `Tenclay.app` 与 dmg。在网页上点开目录取单个文件即可，无需 clone。

体积代价写在明处：一版五平台包合计 66 MB，进入 git 历史后无法删除，克隆与拉取都要带上它。2026-12 之前用 Release 附件分发、不进 git，是为此；现行做法改为入库。

算例留在 git 里。算例是文本与数据（`.triax`、`.sdb`、`.inp`）加渲染产物（PDF、SVG），一版几十 MB 量级；留在仓库里能检索、能 diff、能被直接引用。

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

## 新增版本时

1. 出产物：`./build.sh --version <版本>`，产物落在构建目录 `dist/<版本>/`：各平台压缩包、`SHA256SUMS`、`release.json`，macOS 另有 `.app` 与 dmg。`dist/` 不入库。
2. 核产物：在该目录内运行 `shasum -a 256 -c SHA256SUMS`，并确认 `release.json` 的 `artifacts` 与目录内文件逐条对应。有未产出的目标（例如 dmg）要作为缺陷记入 CHANGELOG。
3. 把该目录整体拷到 `release/<版本>/`，删掉 `.DS_Store` 与上传残留，提交入库。
4. 打 tag，与版本号同字：`git tag <版本>`，`git push origin <版本>`。
5. 值得长期保留的算例放入 `examples/<对象名>/`，每个目录补一份 `README.md`。
6. 在 `CHANGELOG.md` 顶部补一节，说明改动、产物缺陷与构建时间。
7. 版本索引表加一行，程序位置写 `release/<版本>/`。仓库根目录 `SHA256SUMS` 不动。

## 文档

- [系统配置说明](docs/TensorClay-系统配置说明.pdf)
- [本构模型参数配置界面](docs/TensorClay-本构模型参数配置界面.png)、[专业绘图模式配置界面](docs/TensorClay-专业绘图模式配置界面.png)
