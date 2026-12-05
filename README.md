# Tenclay

三轴单元试验的数值试验台。给定本构模型与参数、给定加载路径，算出应力应变响应，把计算结果与室内试验数据绘入同一组图，并输出可重复的矢量图件与后处理数据。

官方网站 <https://www.tensorclay.com>。安装包与源码内的产品名是 Tenclay，官网与文档沿用的品牌写作 TensorClay，两者指同一产品。

可执行文件自 2026-12 起通过 [GitHub Releases](https://github.com/haichao821/TensorclayStudio/releases) 分发，不再进 git 历史；仓库内保留案例，以及 2026-12 之前四版的产物作历史存档。0.1.0 是首个桌面版，此前的四版为终端界面。源码不公开。

| 项 | 内容 |
| --- | --- |
| 定位 | 本构模型的标定、应力路径验证与图件生产 |
| 本构模型 | 内建登记 50 个条目，界面分 14 栏 |
| 加载路径 | 19 个路径实现 |
| 工程与数据 | 工程 `.triax`；试验数据 `.sdb`；输入卡 `.inp` |
| 输出 | 矢量图 SVG 与 PDF；Paraview 帧集；计算报告网页 |
| 平台 | macOS arm64/amd64、Linux amd64/arm64、Windows amd64 |
| 获取 | 可执行文件见 Releases；案例与历史产物在仓库内 |

版权所有：lihaichao，中国民航大学交通科学与工程学院。

## 界面

自 0.1.0 起，界面是原生窗口承载的本地网页界面。下列两张图是上一代（TensorClay）的配置界面，0.1.0 的截图待补。

![本构模型参数配置界面](docs/TensorClay-本构模型参数配置界面.png)

![专业绘图模式配置界面](docs/TensorClay-专业绘图模式配置界面.png)

## 单元试验为什么值得单独做一个程序

本构模型的错靠什么发现，决定这个程序的形状。

边值问题的解把模型的错与边界条件、网格、求解设置的错混在一起。要在可控条件下判断一个模型能不能用，必须回到单元试验这一层：应力路径是指定的，边界条件是均一的，唯一的不确定项是模型与参数。多数本构论文的验证停在这一层，原因就在这里。

一条三轴曲线不足以约束一个模型。参数退化与实现错误可以给出同样好看的应力应变曲线，区别出现在别的路径上：定 $p$ 的体变、$K_0$ 的侧压力系数、单剪的剪胀、非饱和土的吸力变化、循环荷载的滞回。路径越多、越接近真实工况，参数的辨识与实现的正确性才越能被分开。

结论要能被别人重算。这一条要求输入可文本化（工程与输入卡都是文本）、图件是矢量且版式可复现、算例能独立交付。三者缺一，工具就只能在自己的机器上出结论。程序按这三条长出来：模型族要宽，路径要多，积分按模型类型分流，出图与后处理不依赖外部工具。

## 本构模型

内建登记 50 个条目，界面按 14 栏组织：

| 栏 | 前缀 | 栏 | 前缀 |
| --- | --- | --- | --- |
| Critical State Models (Cam-Clay) | CSM | Non-orthogonal Elastoplasticity Models | NOEP |
| UH Series Models (Clay & Sand) | UH | Non-orthogonal Generalized Plasticity Models | NOGP |
| Simsand Series Models (Sand) | SIM | Generalized Plasticity Models | GPM |
| CASM Series Models (Unified) | CASM | Structured & Cemented Soils | STR |
| Bounding Surface Models | BSM | Unsaturated Soil Mechanics | UNS |
| Subloading Surface Models | SSM | THM Coupled Models | THM |
| Hypoplasticity Models | HYPO | User Subroutine Models | USR |

按来源族分布（计数取自模型注册表）：

| 族 | 条目 | 说明 |
| --- | --- | --- |
| 经典临界状态 | 5 | 原始剑桥、修正剑桥、MCC-$p_0$、CASM、ExCASM（Li 2024） |
| UH 系列（黏土与砂） | 3 | UH-Clay（Yao 2012）、CSUH（Yao 2019）、UH-Sand（Li 2025） |
| 分数阶与非正交广义塑性 | 7 | FSH 黏土与砂、NOGP-$\beta$、FSGP 砂与混合土、NSGP 边界面、FNGP 破碎砂 |
| 下加载面与张锋/Hashiguchi 系列 | 5 | 剑桥下加载与超加载、修正剑桥下加载、Hashiguchi-CC、胶结下加载面 |
| 广义塑性与粗粒土 | 3 | Pastor–Zienkiewicz 砂（1987）、粗粒土（Guo 2018、2025） |
| 结构性与特殊土 | 5 | MICP 加固砂（Xiao 2022）、CCS 黏土（Li 2025）、Simsand、SANISAND-MD2004、HASP 黏土（Jockovic 2017） |
| 亚塑性 | 11 | Màsin 黏土五个变体（各向异性、结构性、显式、软化、低角度）、Huang 2006、Softclay、von Wolffersdorff 砂与软化版、Màsin 砂 |
| 改良土 | 1 | UH-Clay-Cemented（Sun 2018） |
| ZSOIL25 LTYPE2 约定 | 9 | 原剑桥、剑桥下加载、修正剑桥下加载、超加载、tij 下加载（Nakai SMP）、tij 岩石、修正剑桥超加载、循环运动硬化超加载、TS 运动硬化超加载 |
| THM 耦合 | 1 | THM 试验砂 |

模型表受可见性判据约束：标记为 private 的模型需持有相应授权才出现在下拉与参数面板中，隐藏件数可核对而名称不外列。参数表与应力张量规约对 ZSOIL25 LTYPE2 约定那一栏按该约定取值。

## 加载路径

19 个实现：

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

步进器按模型类型分流：率型与亚塑性各有子步与动力步，另有内部状态步与 THM 子步；静力与动力加载分开施加。这一层不开一条通用积分器去套所有模型，因为显式率型积分与弹塑性一致性切线对步长与收敛的要求不同，混在一起会把模型的错记到积分器账上。

## 输出

图件。内建矢量出图内核直接写 SVG 与 PDF，版式、字号、线宽由印宽推算，同一输入重跑得同一张图；另可导出 Gnuplot 脚本，供外部渲染或改稿。

后处理。Paraview 帧集（`Simulation_Index.pvd` 与逐帧 VTK），时间轴与 ParaView 自身索引同一份。

报告。计算报告渲染为网页，在窗口内或系统浏览器查看。

## 用户子程序

两种形态：Go 插件（ABI v2）与运行时脚本模型。脚本件并入模型表，落在 User Subroutine Models 一栏，与内建件一样参与参数配置与出图。

## 窗口与单实例

程序是原生窗口承载本地网页界面，不提供命令行子命令，只认 `--version`、`--help`、`--replace` 三个参数。缺省不接管：另一个实例在跑时，新进程把它监听的地址报出来然后退出；显式给 `--replace` 才终止在跑的实例。这一条不是便利性选项——接管按记录里的 pid 投信号，配置目录共用时可能杀到别的程序。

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

## 案例

`examples/` 收跨版本共用的算例，约定见 [examples/README.md](examples/README.md)；随某一版分发的算例在该版 `releases/<版本>/` 内，同样自带一份 `README.md`。每个算例说明写四件事：对象与土性来源、模型与参数出处、路径与边界条件、附图的判读口径。

案例是源码不公开时唯一的范本。一个算例目录能独立回答「这组数从哪来、这张图该读什么」，使用者就不必猜。

## 获取与发版方式

两个同名不同事的东西先分开：**GitHub 的 Releases 页**是可执行文件的分发处，一个版本一个页面；**仓库内的 `releases/` 目录**放该版随包的案例与项目文件，是 git 里的普通目录。前者装二进制，后者装可打开的东西。

可执行文件走 Release 附件，不进 git。理由在体积：一版五平台包合计 66 MB，进历史就再也删不掉。附件单文件上限 2 GB，下载不需 clone 整个仓库。

案例留在 git 里。案例是文本与数据（`.triax`、`.sdb`、`.inp`）加渲染产物（PDF、SVG），一版几十 MB 量级；留在仓库里能检索、能 diff、能被直接引用。

tag 与版本号同名：0.1.0 起的版本号即 tag（`0.1.0`），附件的包名 `Tenclay-<版本>-<平台>-<架构>.<后缀>` 也由它派生。历史四版用的是 `R<年>M<月>` 形式且未打 tag，不作为今后的命名规则。

## 版本索引

| 版本 | 发布日期 | 产物位置 | 案例 | 说明 |
| --- | --- | --- | --- | --- |
| 0.1.0 | 2026-12-05 | Releases 页（五平台） | — | 首个桌面版：原生窗口取代终端界面 |
| R2026M07（stable） | 2026-07-18 | `bin/R2026M07/`（历史存档） | `releases/R2026M07/` | TensorClay 终端界面时代最后一版 |
| R2026V07S01 | 2026-07-06 | `bin/R2026V07S01/`（历史存档） | `releases/R2026V07S01/` | 原版更新说明未随仓库保存 |
| R2026V05S02 | 2026-05-25 | `bin/R2026V05S02/`（历史存档） | `releases/R2026V05S02/` | 引入 Gnuplot 专业绘图模式 |
| R2026V05 | 2026-05-11 | `bin/R2026V05/`（历史存档） | `releases/R2026V05/` | 最初归档的一版 |

上列四版属 TensorClay 产品线，产物结构与 0.1.0 不同：项目文件为 `.json`，界面在终端内。它们的可执行文件已在 git 历史里，作为历史存档保留，不重复上传到 Release。0.1.0 起不再在仓库内为可执行文件留位置。

M07 的 beta 版（2026-07-14）目录副本已删除，压缩包保留在 `archive/Tensorclay-R2026M07_beta-0714.zip`，核对方式见 CHANGELOG 的「2026-12 仓库整理」。各版改动见 [CHANGELOG.md](CHANGELOG.md)。

## 校验

仓库根的 `SHA256SUMS` 覆盖 `bin/` 与 `archive/` 共 13 份文件。这批文件自 2026-12 起冻结，清单不再变动。在仓库根执行：

```
shasum -a 256 -c SHA256SUMS
```

0.1.0 及以后的版本，摘要随附件发布：下载全部附件与 `SHA256SUMS` 到同一目录，在该目录执行 `shasum -a 256 -c SHA256SUMS`（macOS/Linux）或 `certutil -hashfile <文件名> SHA256`（Windows 逐个比对）。

各版 `releases/<版本>/CHECKSUM_v1.1.0.txt` 是发版时生成的构建清单，其内路径写作 `build/Tensorclay-cli.exe` 与 `build/Tensorclay-cli-mac`，即构建机上的路径，与本仓库的文件名不同，核对时按哈希值比对，不能直接交给 `shasum -c`。八份历史可执行文件的哈希与各自版本的清单逐条相符。清单内 `Version` 字段五份均写作 v1.1.0，只有 `Date` 不同；产品版本号以目录名标识为准。

## 目录约定

| 路径 | 内容 | 约定 |
| --- | --- | --- |
| `releases/<版本>/` | 该版随包的案例、项目文件、出图脚本与渲染产物 | **仓库内的目录，与 GitHub 的 Releases 页无关**：这里放能直接打开的东西，二进制不在这里。目录与文件名保持发版时的原名；项目文件内含绝对路径，换机器需按本机路径调整 |
| `examples/` | 跨版本共用的算例 | 一个子目录一个算例，自带 `README.md` 说明对象、参数出处与判读口径 |
| `bin/<版本>/` | 历史存档：2026-12 之前的可执行文件 | 冻结，不再新增；0.1.0 起可执行文件不入库 |
| `archive/` | 历史存档：发版时的原始压缩包 | 冻结，只读 |
| `docs/` | 跨版本共用的说明材料 | 同一文件在多个版本中逐字节相同时只保留一份 |
| `tools/` | 维护脚本 | `reorganize_releases.py` 记录 2026-12 这次目录收敛的全部规则 |

上表只有六个路径，没有产物暂存目录。构建输出（`build/`、`dist/`、`dist-test/`）是工具自己的工作目录，不属于仓库结构，已在 `.gitignore` 里挡住。

## 收录范围

本仓库收两样东西：案例（项目文件、试验数据、出图脚本与渲染产物），以及 2026-12 之前的可执行文件存档。新的可执行文件不入库，走 Release 附件。

不入库的东西：源码、构建输出（`build/`、`dist/`、`dist-test/`）、数据中心库（`data/*.db` 及其 `-shm`/`-wal`）、临时目录、位图与 tif 这类可由上层文件再生的中间产物。

判定看两件：解压后使用者能不能直接打开；这个文件是否只能由源码或构建过程再生。后者不入库。

## 新增版本时

1. 出产物：`./build.sh --version <版本>`。输出在 `dist/<版本>/`（构建目录，不入库）：各平台压缩包、`SHA256SUMS`、`release.json`，macOS 另有 `.app` 与 dmg。
2. 核产物：在该目录内跑 `shasum -a 256 -c SHA256SUMS`，并确认 `release.json` 的 `artifacts` 与目录内文件逐条对得上。有未产出的目标（例如 dmg）要当缺陷记入 CHANGELOG。
3. 打 tag，与版本号同字：`git tag <版本>`，`git push origin <版本>`。
4. 建 Release，标题写 `Tenclay <版本>`，附件传各平台压缩包、`SHA256SUMS`、`release.json`。`.app` 是 darwin 包的展开形态，需要时一并附上。
5. 案例进 `releases/<版本>/`，只放文本、数据与 PDF/SVG；每个算例目录补一份 `README.md`。
6. `CHANGELOG.md` 顶部补一节，写明改动、产物缺陷与构建时间。
7. 版本索引表加一行，产物位置写该版 Release 链接。仓库根 `SHA256SUMS` 不动。

## 文档

- [系统配置说明](docs/TensorClay-系统配置说明.pdf)
- [本构模型参数配置界面](docs/TensorClay-本构模型参数配置界面.png)、[专业绘图模式配置界面](docs/TensorClay-专业绘图模式配置界面.png)
