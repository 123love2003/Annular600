# 浏览、重放与审查

完整数据下载四个分包，解压至同一个空文件夹，打开 `demo/index.html`。不需要安装 Python 即可浏览 700 对。筛选排列种类、来源设计 ID、划分，点击卡片查看编辑前后、荧光环带、背景、暴露/覆盖区。右侧可切换前后结构，显示花心、环半径、组数、每组槽位及真实 RGBA。AAB 显示三个槽位，两个 A 引用同一种资产。

在线 Demo 只有 20 对，是 20 个设计 ID 的示例；其中 T201–T205 来自已有 N201–N205 家族，因此不是 20 个独立家族。完整数据有 15 个来源家族。

## 精确重放

```bash
python -m pip install -r requirements.txt
python tools/verify_files.py --root .
python tools/replay_pair.py --dataset dataset --pair T201_V4_C03 --output replay_output
```

重放使用保存的完整 RGBA、2×3 仿射矩阵、绘制次序和背景；不使用模型，不需要 GPU。工具比较重放 RGB 与保存的 PNG。`dataset/audit/portable_replay.json` 给出四种排列各一对、共八张图的发布版重放结果。

`tools/reconstruct_adapted_asset.py` 额外验证目标派生资产的角向变形来源。常规重放不必重新变形，直接使用保存的派生 RGBA 即可。

## 浏览器说明

Demo 通过本地 `catalog.js` 载入索引，无服务器也可打开。若浏览器限制本地 JSON 链接，可在完整数据目录运行 `python -m http.server 8000`，打开 `http://127.0.0.1:8000/demo/`。在线 Demo 只读，不保存人工审查意见，不能覆盖发布 GT。
