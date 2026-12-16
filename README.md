## Annular6000 · [v3.0.0](https://github.com/123love2003/Annular600/releases/tag/v3.0.0)

[在线审查 6,000 对](https://annular6000.zjf20465.chatgpt.site/#all) · [双环对照](https://annular6000.zjf20465.chatgpt.site/#linked) · [图元](https://annular6000.zjf20465.chatgpt.site/#assets) · [标注与重放手册](annular6000/README.md) · [分卷下载](https://annular6000.zjf20465.chatgpt.site/#download) · [6 对小样](https://github.com/123love2003/Annular600/releases/download/v3.0.0/annular6000-mini.zip)

The latest release includes 12,000 images with 1,026,392 peripheral instances. The [download script](annular6000/download_annular6000.py) supports parallel transfers, resumption and SHA-256 verification. Historical Annular700 materials follow below.

---

# Annular700 · 明显环状纹样数量与形状编辑数据集

**700 对 / 1,400 张 / 1024 × 1024 · v2.0.0。** 包含外围环、独立图元、重复组合、可选花心、背景及逐实例完整 / 可见 Mask 的程序化合成数据集。

本版在 Annular600 基础上扩展 100 对 AAB / ABA 排列，并重新修复全部 700 对编辑结果：改变组数时，先调整目标图元的角向宽度，再用同一个派生 RGBA 刚性旋转生成同类实例。径向高度、非目标环、花心与背景参数保持不变。

**这是“数量＋角向形状调整”，不再是前后图元外观完全不变的纯计数编辑。** 每张图内的同类副本仍共享同一资产与尺寸。真实图片人工 GT、真实来源 01—03 及其演变不包含在本发行包中。

![Annular700示例](preview.jpg)

## 下载与演示

- **[完整数据集 v2.0.0](https://github.com/123love2003/Annular600/releases/tag/v2.0.0)**
- **[在线演示：20 对代表案例](https://123love2003.github.io/Annular600/)**，包含 A、AB、ABC、AAB，显示每个重复槽位，第二个 A 不会被去重。
- 解压完整包后打开 `demo/index.html`，可离线浏览全部 700 对，无需 Python 或 GPU。
- 仓库地址保留 `Annular600` 以兼容旧链接；首页和默认下载已经升级为 Annular700。历史 [v1.0.0](https://github.com/123love2003/Annular600/releases/tag/v1.0.0) 保留用于旧实验复现。

下载四个 ZIP，按内容分包解压至**同一个新文件夹**：

| 文件 | 内容 |
| --- | --- |
| `Annular700-base.zip` | RGBA 资产、完整索引、说明、离线 Demo、渲染器与核验报告 |
| `Annular700-train-a.zip` | 训练集前 250 对及完整实例 / 环带 / 编辑 GT |
| `Annular700-train-b.zip` | 训练集后 250 对及完整 GT |
| `Annular700-val-test.zip` | 验证集 100 对 + 测试集 100 对及完整 GT |

这些是独立内容包，不是二进制分卷；不要把新包覆盖混入旧 v1 文件夹。**Code → Download ZIP 只有代码、文档和示例，不是完整数据。**

```bash
python tools/download_dataset.py --output ./Annular700_data
python Annular700_data/tools/verify_files.py --root ./Annular700_data
```

下载工具自动获取四个包，检查 SHA-256 并安全解压。`SHA256SUMS.txt` 核验 ZIP；`files.sha256` 核验解压后的文件。

## 数据组成

| 项目 | 数量 / 规则 |
| --- | --- |
| 编辑对 / 图像 | 700 对 / 1,400 张 |
| 按目标环排列计 | A 300 对；AB 180 对；ABC 120 对；AAB 100 对 |
| 外围环数 | 每图 2—6 环；花心不计环 |
| 数据划分 | train 500 对；val 100 对；test 100 对 |
| 来源 / 设计家族 | 15 个；T201—T205 继承 N201—N205 的训练来源 |
| 外围 RGBA 资产 | 3,560 个派生资产：原 2,340 个 + 本轮 1,220 个角向适配资产；花心资产另计 |
| AAB 语义 | 2 种素材、3 个槽位，n 组 = 2n 个 A + n 个 B |
| 重建 | 已知资产 + 参数 + 显式图层顺序，CPU 确定性渲染 |

派生资产数量不是独立语义类别数。AAB 与 ABA 可以是循环移位，不自动成为独立家族。**当前 val/test 均无新增 AAB；不能据此宣称 AAB 跨家族泛化。**

## 核验与修复

700 对全部完成原生分辨率的重放、计数、槽位、同类旋转一致性、Mask、环带边界和编辑区域检查；修正版 after 的 RGB 与实例 ID 均精确重放，编辑区域外像素变化为 0。

固定阈值的结构复检：邻接丢失告警从 61 对变为 0；重叠增加告警从 11 对变为 0；目标环最小可见度下降超过 0.15 的告警从 325 对变为 0。阈值、逐对结果和局限见 `dataset/audit/` 与 [核验说明](docs/06_audit_and_versions.md)。这些结果是规定检查下的构造一致性，不等于主观审美评分，也不证明真实图片解析能力。

## 标注与编辑规则

1. 花心可有可无，单列，不计入外围环数；内部装饰也归花心容器。
2. 外围环从最内侧旋转图元层 R01 起向外编号；底色、圆边及空隙不计图元或环。
3. 环带内外半径由该环完整图元的径向支持范围测量；环带空间不等于图元前景 Mask。
4. A、B、C 是素材种类；组内每个槽位与全图每个实例都有独立编号。AAB 中两个 A 共享资产，但保留两个槽位和两个 Mask。
5. 完整 Alpha、可见 Alpha、uint16 硬实例归属分别保存，保留接触、覆盖及层级关系。
6. 新版改组数 `n→n′` 时按 `n/n′` 适配角向宽度；保存原资产、派生参数和新 RGBA，随后仅做刚性旋转。
7. 非目标参数不变不等于最终可见面积不变；暴露区可能显示背景或其他图元。

## 复现

```bash
pip install -r requirements.txt
python tools/replay_pair.py --dataset ./dataset --pair T201_V4_C03 --output ./replay_output
python tools/reconstruct_adapted_asset.py --dataset ./dataset --asset T201_V4_C03_R03_T201_A_V2_P4_AF
```

第一条重放 before / after 并逐像素比较；第二条从原始独立图元及保存的变形参数重建派生 RGBA。参数中的 `affine` 是局部像素到画布的权威几何映射，不能只根据 `angle_deg` 猜测完整世界朝向。

## 文档

- [标注规范与文件字典](docs/01_annotation_schema.md)
- [构图与数量 / 形状编辑](docs/02_construction_and_editing.md)
- [Demo 与重建工具](docs/03_demo_and_replay.md)
- [数据集卡片与限制](docs/04_dataset_card.md)
- [下载、校验与历史版本](docs/05_download_and_share.md)
- [全量核验与修复记录](docs/06_audit_and_versions.md)

维护者：[123love2003](https://github.com/123love2003)。本版允许公开查看与下载；未额外指定统一代码 / 数据开源许可证，第三方来源纹样的权利不因本次发布转移。引用请注明仓库、版本 v2.0.0 和访问日期；本项目未声称存在论文 DOI。

**English overview.** Annular700 v2 contains 700 synthetic paired concentric-ornament edits, 1,400 images, deterministic scene programs, independent primitive assets, ordered repeat slots, complete/visible alpha, ring geometry, an optional separate core, and backgrounds. The corrected editing policy adapts each target primitive's angular width by the source/target repeat-count ratio before rigid repetition. It is count-and-shape editing, not appearance-invariant count editing. All 700 pairs are checked at native resolution. The 100 AAB pairs are training-only extensions of existing source families. Download all four release archives into a new common directory or use the downloader.
