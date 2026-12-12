# 标注规范 v2.0.0

本规范描述 Annular700 当前文件中实际保存的字段。文件名、字段名中遗留的 `500pairs` 表示早期程序版本，不能据此把当前发布统计成 500 对；当前为 700 对；总数以 `pairs.json`、`manifest.json` 为准。

## 1. 花心、外围环、背景

花心是可选的独立容器，使用 `scope="core"`、`ring_id=null`。花心内部可以有重复实例，但整体不占外围环号；其内部构造记录于相应花心资产 `assembly.json`。本批编辑对只改外围环，不改花心。

外围环 R01 从花心外第一组旋转图元开始，向外 R02、R03……。环表示一个具有独立排布参数的图元层，不要求与其他环在像素上严格不相交。连续底色、圆边与环间填充是背景。花心不存在时，从最内侧外围重复层开始 R01。

图元类型（primitive asset）、图元实例（instance）、重复组（group）分开标记。一个完整闭合图元可含内部色块、描边和纹理；这些内部笔画不再单独计数。

## 2. 文件层级与路径基准

```text
dataset/
  manifest.json                  # 1,400 张图像索引
  pairs.json                     # 700 对索引
  splits.json                    # train/val/test 图像 ID
  asset_catalog.json             # 原资产索引；另有 extension_asset_catalog.json 和派生资产 provenance
  assets/<asset_id>/              # RGBA、Alpha、路径、表面参数；花心也在此
  samples/<pair_id>_before|after/
    image.png                    # RGB 1024 × 1024
    program.json                 # 确定性绘制程序
    instances.json               # 实例几何、框、掩码路径、可见程度
    instance_ids.png              # uint16 实例归属图
    instances/<instance_id>.png   # bbox 内的完整实例 Alpha
    instances_visible/<id>.png    # 同一 bbox 内的可见 Alpha
    rings.json                   # 环参数和测量边界
    rings/Rxx_annulus.png         # 完整圆环空间范围
    rings/Rxx_foreground.png      # 本环全部图元 Alpha 支持域的并集
    core_mask.png                # 可见花心硬掩码
    background.png               # 单独绘制背景
    background_visible_mask.png  # instance_ids == 0
    ring_overlay.png             # 荧光环带可视化
    verification.json            # 此样本的构造验证
  pairs/<pair_id>/
    edit.json
    editable_region.png
    newly_exposed.png
    newly_covered.png
    amodal_newly_exposed.png
    self_correction.json
    comparison.jpg
```

`pairs.json` 中 before/after 相对 dataset 根目录；其中 mask 名相对 `dataset/pairs/<pair_id>/`。`program.json` 中 asset 路径相对该 program 所在目录；instances.json 中 Alpha 路径也相对样本目录。不要把这些不同基准混用。

## 3. 坐标、仿射矩阵与图层

坐标以图像左上角为原点，x 向右、y 向下，单位为像素；中心 `[512,512]`。角度 0° 朝右，正角在屏幕坐标中顺时针。2×3 `affine` 把基元局部像素坐标映射到完整画布。不要把像素坐标当成归一化坐标。

`program.instances` 的列表顺序就是绘制顺序，后面的覆盖前面的。`rings.z_order` 是环层顺序的摘要，不能替代整个实例列表。先画背景，再按列表画外围图元，最后画存在的花心。

## 4. 每环字段

| 字段 | 含义 |
| --- | --- |
| `id` | R01 等，从内向外 |
| `arrangement_type` | `rotation`：单成员；`alternating`：AB / ABC / AAB |
| `sequence` / `primitive_ids` | 完整槽位序列 / 不同资产索引，二者长度可能不同 |
| `repeat_count` | 重复组数 n |
| `primitive_count_per_period` | 每组独立成员数 m |
| `instance_count` | 本环实例总数 n×m |
| `per_primitive_count` | 每种资产在本环出现多少次 |
| `angular_period_deg` | 组间角周期 360/n |
| `angular_offset_deg` | 本环整体初始角度 |
| `angular_slot_step_deg` | 360/(n×m)，仅为平均槽间隔 |
| `unit_composition` | 成员索引、真实组内角偏移、统一尺度、径向尺寸 |
| `anchor_radius` | 图元排布锚点的半径 |
| `radial_depth` | 设计环带厚度，不等同于实测边界差 |
| `measured_inner_radius` / `measured_outer_radius` | 完整图元 Alpha>0.5 的支持点到中心的最小 / 最大距离，仅在 rings.json 中 |

**AB / ABC / AAB 成员间并不总是等角间隔。** 最终像素放置一律以各实例 `affine` 为准。v2 目标派生资产已经烘焙了源相位和径向位置，`angle_deg` 是对此资产的附加旋转量；不能再重复施加保存的源相位。`unit_composition.phase_within_period_deg` 描述槽位之间的相对关系。组间重复仍是等角旋转。

实测环带是图元的完整支持范围，不是“图元占满的区域”；环内空隙仍为背景。`Rxx_foreground.png` 保留遮挡前所有图元的支持域，不是最终可见层分割。几何环带边界由 Alpha>0.5 测量，而 foreground 支持域采用 Alpha>0，边缘抗锯齿处可能有小差异。

## 5. 每实例字段与掩码

`id=R03_G02_M1` 表示 R03 第2组第1成员；`repeat_index`、`member_index` 是从0开始的索引。`group_instance_id` 表示该组。本批 numeric_id 为环索引×1000 + 组索引×成员数 + 成员索引 + 1；花心 numeric_id=65000；0 表示背景。

`bbox=[x0,y0,x1,y1]` 为左上包含、右下不包含的整数框。Alpha PNG 只保存框内区域，要放回整图必须依 bbox 贴回，不能直接缩放至1024。完整 Alpha 包含被其他实例挡住的部分；可见 Alpha 为完整 Alpha 乘以所有更前方实例的透射率，两者均为8位0–255。

`instance_ids.png` 是16位整数 PNG，使用 Alpha>0.5 时最后绘制者覆盖写入 ID。它是硬归属近似，不等于连续透明度；请勿读成8位或用 JPEG 存储。`visible_fraction` 是硬 ID 可见面积 / Alpha>0.5 完整面积，不是 Alpha matting 指标。

## 6. 数量编辑与变化区域

`from_repeat_count` / `to_repeat_count` 都是组数；`primitives_per_repeat` 是成员数。例如 N203_V1_C07 为 R03 的 AB 8组→10组，图元实例16→20，A、B各8→各10。

令目标环完整支持域为 S，最终硬归属的目标环可见区域为 V：

- `editable_region = S_before ∪ S_after`。
- `newly_exposed = V_before ∖ V_after`：原目标图元退让后露出的可见区域，可能显示背景或非目标图元。
- `newly_covered = V_after ∖ V_before`。
- `amodal_newly_exposed = S_before ∖ S_after`。

新增暴露区不是“必须生成的背景”。这里有完整已知图层，直接重绘被露出的内容即构成合成真值。编辑区域外像素不变；非目标几何 / 资产不变，但它们的最终可见面积可能因目标环变化而改变。

## 7. 最小周期与GT边界

当前 GT 保证“保存的组合及排布可以重建样本”，不保证它是原始真实纹样唯一的语义分解，也不保证不能进一步缩小周期。`relation_status` 已保留这个限制。AB / ABC / AAB 的组内关系是合成构造定义，后续若人工判定可拆分或重新组合，应另存修订版本，不覆盖本发布。

## 8. v2 角向适配与重复槽位

目标环编辑采用 count_and_shape：每类完整 RGBA 围绕公共中心按 n/n′ 缩放角向坐标、保持径向坐标，再保存为新的透明资产。之后同类副本只做相同尺度的刚性旋转。`same_size_before_after=false`，但 `same_size_across_all_copies=true`；非目标环保持原资产。`calibration` 保留来源布局拟合记录，当前派生资产几何由 `affine` 和资产 provenance 决定。

AAB 每周期有三个独立槽位，两个 A 引用同一素材；n 组即 2n 个 A 与 n 个 B。必须遍历 `unit_composition`，不可遍历去重后的 `primitive_ids` 来生成成员。`member_index` 区分两个 A，实例和掩码均独立。

每个样本额外提供 `minimum_units/Rxx/rgba.png`、`alpha.png`、`unit.json`，为第0组全部槽位按实际图层合成的透明组合。它是候选构造周期，不证明不可约。源参考位置保存为 `source_canvas_bbox`。

数量编辑的 source/reference 等路径如仅为出处标识，不参与重放。`program.instances.asset`、派生资产 provenance 中 `source_asset` 使用可移植相对路径。
