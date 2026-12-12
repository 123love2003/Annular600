# 完整下载与分享

入口保持为 https://github.com/123love2003/Annular600 。当前修正版下载页是 https://github.com/123love2003/Annular600/releases/tag/v2.0.0 。仓库名称保留历史兼容，数据名称为 Annular700。

完整下载四个包，缺一不能获得完整 700 对：

1. `Annular700-base.zip`：资产、索引、文档、工具、完整离线 Demo。
2. `Annular700-train-a.zip`：前 250 对训练样本与 GT。
3. `Annular700-train-b.zip`：后 250 对训练样本与 GT。
4. `Annular700-val-test.zip`：100 对验证与 100 对测试。

四包解压到同一空目录，不在旧 Annular600 目录上覆盖解压。可以使用仓库的下载工具自动核对 SHA256 并解压：

```bash
python tools/download_dataset.py --output Annular700_data
```

Release 的 `SHA256SUMS.txt` 校验整个压缩包，解压目录的 `files.sha256` 校验文件。压缩包中所有样本是普通文件，不依赖作者服务器上的软链接、绝对路径或旧 600 包。仅下载 GitHub 的 Source code ZIP 不包含全量数据。

在线 Demo 是 20 对；本地完整 Demo 是 700 对。v1.0.0 作为历史版本保留，不是当前修正版。分享仓库入口或明确 v2.0.0 下载链接即可，接收者不需要访问作者电脑或服务器磁盘。
