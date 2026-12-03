# Tensorclay

土的本构理论研究所用的土体单元试验计算程序。以三轴压缩试验为对象，按指定的本构模型与参数计算排水与不排水条件下的应力一应变响应，并把计算结果与室内试验数据绘入同一组图作比较。

| 项 | 内容 |
| --- | --- |
| 计算对象 | 土体单元试验。随包示例覆盖等围压排水、等围压不排水与等 $p$ 排水（试验、计算与出图） |
| 输入 | 三轴试验数据（`.sdb`）与项目文件（`.json`，含本构模型、参数与绘图设置） |
| 输出 | 应力、应变、剪胀三组子图；导出数据（`.txt`）、Gnuplot 脚本（`.plt`）与其渲染产物（`.pdf`/`.svg`/`.tif`）、Prism 工程（`.pzfx`） |
| 平台 | macOS arm64、Windows x86-64；程序在终端内运行 |
| 获取 | 官方网站 <https://www.tensorclay.com>；本仓库归档各版产物 |

版权所有：lihaichao，中国民航大学交通科学与工程学院。

## 界面

本构模型参数与绘图模式均在程序界面内配置，不经命令行参数。

![本构模型参数配置界面](docs/TensorClay-本构模型参数配置界面.png)

![专业绘图模式配置界面](docs/TensorClay-专业绘图模式配置界面.png)

## 一次计算的产物

以 `releases/R2026M07/` 为例，一个项目目录内的文件构成如下：

```text
Tensorclay2026-三轴试验数据测试文档-基础功能/
  C5_G01.sdb … C5_G03.sdb                试验数据
  Tensorclay-R2026M07-版本测试文件.json    项目文件
  Subplot_plot_stress_Export/
    Data_Ctx100_Idx1_….txt              试验数据导出
    Data_Ctx101_Idx1_Sim_….txt          模型计算结果
    workspace_plot_stress_render.plt     Gnuplot 脚本
    workspace_plot_stress_render.pdf     渲染产物
    Prism_Project_….pzfx                 Prism 工程
```

`Idx1`—`Idx3` 对应 σ₃ = 50、100、200 kPa 三档围压（依文件名中的 `sigc-50/100/200 kPa` 标注）。`Subplot_plot_stress_Export`、`Subplot_plot_strain_Export`、`Subplot_plot_dilation_Export` 分别出应力、应变与剪胀图。

同版另含 `Tensorclay2026-不同应力路径的土单元试验测试结果0715_OC黏土/`，为等围压排水、等围压不排水与等 $p$ 排水三条路径的模拟结果与报告。

## 版本索引

| 版本 | 清单日期 | 可执行文件 | 其余产物 | 说明 |
| --- | --- | --- | --- | --- |
| R2026M07（stable） | 2026-07-18 | `bin/R2026M07/` | `releases/R2026M07/` | 当前稳定版 |
| R2026V07S01 | 2026-07-06 | `bin/R2026V07S01/` | `releases/R2026V07S01/` | 原版更新说明未随仓库保存 |
| R2026V05S02 | 2026-05-25 | `bin/R2026V05S02/` | `releases/R2026V05S02/` | 引入 Gnuplot 专业绘图模式 |
| R2026V05 | 2026-05-11 | `bin/R2026V05/` | `releases/R2026V05/` | 最初归档的一版 |

M07 的 beta 版（2026-07-14）目录副本已删除，其压缩包保留在 `archive/Tensorclay-R2026M07_beta-0714.zip`，核对方式见 CHANGELOG 的「2026-12 仓库整理」。各版改动见 [CHANGELOG.md](CHANGELOG.md)。

## 运行

macOS（Apple Silicon）：

```
./bin/R2026M07/Tensorclay-R2026M07-macos-arm64
```

Windows：

```
bin\R2026M07\Tensorclay-R2026M07-windows-x86_64.exe
```

程序在终端内运行，浅色终端主题下文字与曲线的对比最好。可执行文件若从压缩包重新解出，先确认执行位（`chmod +x`）；带 macOS 隔离属性标记的文件首次运行需在系统设置中允许。

各版只提供 arm64 的 macOS 产物与 x86-64 的 Windows 产物，没有其他平台或架构的组合。

## 校验

仓库根的 `SHA256SUMS` 覆盖 `bin/` 与 `archive/` 共 13 份文件，在仓库根执行：

```
shasum -a 256 -c SHA256SUMS
```

各版 `releases/<版本>/CHECKSUM_v1.1.0.txt` 是发版时生成的构建清单，其内路径写作 `build/Tensorclay-cli.exe` 与 `build/Tensorclay-cli-mac`，即构建机上的路径，与本仓库的文件名不同，核对时按哈希值比对，不能直接交给 `shasum -c`。八份可执行文件的哈希与各自版本的清单逐条相符。清单内 `Version` 字段五份均写作 v1.1.0，只有 `Date` 不同；产品版本号以目录名中的 `R<年>M<月>` 标识为准，清单内 v1.1.0 与目录名版本的对应关系未在任何文件中说明。

## 目录约定

| 路径 | 内容 | 约定 |
| --- | --- | --- |
| `bin/<版本>/` | 可执行文件，唯一存放处 | 命名 `Tensorclay-<版本>-<平台>-<架构>[.exe]`。平台与架构取 `file(1)` 实测结果：`macos-arm64` 为 Mach-O 64-bit arm64，`windows-x86_64.exe` 为 PE32+ x86-64 |
| `releases/<版本>/` | 该版随包分发的试验数据与项目文件、Gnuplot 脚本与渲染产物、Prism 工程，以及 `CHECKSUM_v1.1.0.txt` | 目录与文件名保持发版时的原名。项目文件内含数据文件的绝对路径，换机器后需按本机路径调整 |
| `docs/` | 跨版本共用的说明材料 | 同一文件在多个版本中逐字节相同时只保留一份 |
| `archive/` | 发版时的原始压缩包 | 只增不改，包内目录结构即当时的分发形态 |
| `tools/` | 维护脚本 | `reorganize_releases.py` 记录 2026-12 这次目录收敛的全部规则，可作下个版本的整理参照 |

## 新增版本时

1. 建 `bin/<版本>/`，放该版两个平台的产物，命名照上表约定，平台与架构用 `file` 确认，不用文件名的后缀推断。
2. 建 `releases/<版本>/`，放随包数据、项目文件与发版时的 `CHECKSUM_v1.1.0.txt`。
3. 原始压缩包放进 `archive/`，文件名用 `<产品>-<版本>.zip`。
4. 在 `CHANGELOG.md` 顶部补该版一节，写明改动与清单日期。
5. 重算摘要：`shasum -a 256 bin/*/* archive/* | sort -k2 > SHA256SUMS`。

## 文档

- [系统配置说明](docs/TensorClay-系统配置说明.pdf)
- [本构模型参数配置界面](docs/TensorClay-本构模型参数配置界面.png)、[专业绘图模式配置界面](docs/TensorClay-专业绘图模式配置界面.png)
