# Annular600 · 明显环状纹样数量编辑数据集

**600 对 / 1,200 张 / 1024 × 1024。** 面向同心环带纹样结构解析、实例计数与数量编辑的程序化合成数据集。

每对仅修改一个外围环的重复组数，保留中心、背景、其他环，以及目标环同类基元的外观和尺寸。基元通过刚性旋转构图，支持单基元旋转、AB 与 ABC 交替。花心独立，背景不计图元或环。

![数据集效果](preview.jpg)

## 下载与演示

- **[完整数据集下载（Release v1.0.0）](https://github.com/123love2003/Annular600/releases/tag/v1.0.0)**
- **[在线演示](https://123love2003.github.io/Annular600/)**：15 对代表性案例，展示编辑前后、各环图元、数量、花心及掩码。
- 完整包解压后双击 `demo/index.html`，可离线查看全部 600 对，无需 Python、服务器或 GPU。

下载 Release 中的三个 ZIP，并**解压到同一个文件夹**：

| 文件 | 内容 |
| --- | --- |
| `Annular600-base.zip` | 基元库、花心资产、模板、说明、演示、元数据与重建脚本 |
| `Annular600-train.zip` | 训练集 400 对 / 800 张及逐实例、逐环、逐对 GT |
| `Annular600-val-test.zip` | 验证集 100 对 + 测试集 100 对，共 400 张及完整 GT |

也可以运行仓库中的下载工具：

```bash
python tools/download_dataset.py --output ./Annular600_data
```

工具下载三个包，检查 SHA-256，再安全解压。GitHub 的绿色 Code → Download ZIP **只包含文档、示例与代码，不包含全部数据**。

## 数据概况

| 项目 | 数量 / 规则 |
| --- | --- |
| 编辑对 | 600 对，均为前后成对图像 |
| 目标环排列 | 单基元旋转 300 对；AB 180 对；ABC 120 对 |
| 外围环数 | 2–6 环；花心不计入 |
| 基础基元 | 58 种：38 种真实风格来源基元 + 20 种完整新绘闭合基元 |
| 派生基元资产 | 1,740 个：58 × 6 种形状版本 × 5 种配色 / 表面版本；花心资产另计 |
| 来源 / 设计家族 | 15 个；按家族隔离训练、验证和测试 |
| 划分 | train 400 对；val 100 对；test 100 对 |
| 花心 | 960 张有花心、240 张无花心 |
| 表面 | 平涂、渐变、叶脉、等高装饰线、细颗粒、弧线；随基元整体变换 |

**这是已知构造过程的合成 GT，不是真实纹样自动解析结果，也不是真实图像人工像素 GT。** `repeat_count` 表示重复组数，`instance_count` 表示独立图元实例总数，二者在 AB / ABC 情况下不同。保存的重复组合并不宣称已经证明为视觉上唯一、不可再约简的最小周期。

## 文档与复现

- [标注规范与字段字典](docs/01_annotation_schema.md)
- [构建与数量编辑方式](docs/02_construction_and_editing.md)
- [Demo 使用与重建复现](docs/03_demo_and_replay.md)
- [数据集卡片、划分与限制](docs/04_dataset_card.md)
- [下载、校验与分享说明](docs/05_download_and_share.md)

```bash
pip install -r requirements.txt
python tools/replay_pair.py --dataset ./dataset --pair N203_V1_C07 --output ./replay_output
```

该命令分别重建 before / after，并与保存的图像逐像素比较。CPU 即可；不下载任何神经网络权重。

## 标注原则

1. 花心可有可无，单独标记和编辑，不占外围环号。
2. 从花心以外第一组旋转图元开始编号 R01，向外依次增加。
3. 连续底色、圆形边线与环间填充属于背景，不计实例和环数。
4. 同一环同一类图元的所有副本尺寸一致；编辑前后使用同一 RGBA 资产与尺度。A 与 B 是不同类型，二者不要求同尺寸。
5. 一个组合含多个独立图元：AB × 8 表示 8 组、每组 2 个，共 16 个实例；ABC × 6 表示 18 个实例。
6. 接触与遮挡允许存在；完整 Alpha、可见 Alpha、绘制顺序分别保存。

## 验证与来源

已校验 600 对、1,200 个唯一图像、计数、尺寸、掩码文件、非目标结构参数，以及目标编辑区域外像素不变；另有 30 张独立渲染复核。检查结果随数据提供。美观性尚不等于人工逐张验收。

Q / M 家族来自用户提供的纹样资料及人工圈选 / 视觉参考，N201–N205 为新绘设计家族。来源信息在 `dataset/source_provenance.json`；20 个完整新绘基元编号 NC001–NC020。未纳入曾撤下的切片候选。

维护者：[123love2003](https://github.com/123love2003)。当前发布用于公开查看与下载；未额外指定开源代码或数据许可，第三方原始纹样的权利不因本次发布而转移。引用时请注明仓库、版本 v1.0.0 和访问日期。本项目没有附造的论文引用或 DOI。

---

**English overview.** Annular600 contains 600 synthetic count-edit pairs of concentric ornaments. Each image has deterministic construction metadata, RGBA assets, complete/visible instance alpha, ring masks, a separate optional core, and background. Counts refer to repeat groups; AB/ABC groups contain two/three individual primitives. This is synthetic construction ground truth, not real-image parsing ground truth. Download all three archives from the release into one directory, or use the downloader. A browser-only local demo and a CPU renderer are included. Source/design families are kept disjoint across splits.
