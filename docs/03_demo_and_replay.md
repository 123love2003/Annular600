# Demo 与复现

## 离线查看600对

三个ZIP解压到同一目录后，双击 `demo/index.html`。页面通过本地JavaScript索引和相对图片路径工作，不访问原服务器，也不需要联网。

1. 按来源家族、目标排列方式、数据划分筛选，或输入ID搜索。
2. 点击一对，查看before / after、目标环、组数变化和总图元数变化。
3. 切换纹样、荧光环带、纯背景、新暴露区、新覆盖区、编辑区。
4. 在右侧查看每环单独基元、组内成员、组数、总实例数、角周期、半径及花心。
5. 点击结构JSON下载 / 查看程序。图片可点击打开原尺寸。

在线演示只包含15对代表性案例，完整600对以Release下载后的离线演示为准。页面用于浏览，不会修改或重新审核GT。

## 重建编辑前后图像

Python 3.10+；依赖numpy、Pillow、OpenCV。不要求CUDA。

```bash
pip install -r requirements.txt
python tools/replay_pair.py --dataset dataset --pair N203_V1_C07 --output replay_output
```

输出两张重建PNG和 `report.json`，报告保存图与重建图的相同与否、不同像素数。该脚本读取已经保存的目标程序，不是从before图像推理after的学习模型。

单张也可以：

```bash
python dataset/render.py dataset/samples/N203_V1_C07_after/program.json --output replay.png
```

## 读取实例掩码

```python
import json
import numpy as np
from PIL import Image
from pathlib import Path

sample = Path('dataset/samples/N203_V1_C07_before')
instances = json.loads((sample / 'instances.json').read_text(encoding='utf-8'))
entry = instances[0]
x0, y0, x1, y1 = entry['bbox']
full = np.zeros((1024, 1024), dtype=np.uint8)
full[y0:y1, x0:x1] = np.asarray(Image.open(sample / entry['alpha']))
ids = np.asarray(Image.open(sample / 'instance_ids.png'))  # 保留16位数值
```

## 校验下载

`SHA256SUMS.txt` 校验三个ZIP；解压后的 `files.sha256` 校验完整交付文件。运行：

```bash
python tools/verify_files.py --root .
```

数据目录应完整保留相对层级。只复制一张program.json而遗漏assets会导致重建失败。仓库的小型示例不能替代完整数据下载。
