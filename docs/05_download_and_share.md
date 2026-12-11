# 下载与分享

仓库：https://github.com/123love2003/Annular600

完整包：https://github.com/123love2003/Annular600/releases/tag/v1.0.0

下载三个ZIP并解压到同一目录；它们是内容分包，不是需要拼接的二进制分卷。base是公共资产，train是400对训练数据，val-test是100对验证和100对测试。仅下载base不能浏览全部图像。

使用 tools/download_dataset.py 可自动下载、SHA-256校验与安全解压。离线页面 demo/index.html 不需要原服务器。SHA256SUMS.txt用于压缩包；files.sha256用于解压文件。

GitHub仓库只保留说明、可运行工具和15对精简示例。完整图像与掩码通过Release分发。每个Release资产小于2GiB，依据[GitHub官方说明](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)。不要将几GB数据直接提交到Git历史。

本地完整交付目录：F盘的“1明显环状纹样”。服务器原始数据保留不动。公开资料未包括个人审核留言或本地与服务器绝对路径。
