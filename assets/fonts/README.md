# 字体资源说明

字体二进制文件（`.ttf` / `.otf` / `.woff` / `.woff2`）不入库（见仓库 `.gitignore`），
以避免体积膨胀与授权问题。此处仅记录推荐字体的来源与授权，按需自行下载安装。

## 推荐字体栈

| 用途 | 字体 | 授权 | 来源 |
|---|---|---|---|
| 无衬线（界面/图表/标题） | Arial / Helvetica（系统自带） | 系统 | 操作系统内置 |
| 无衬线（中文） | Noto Sans CJK SC / Source Han Sans SC | SIL OFL 1.1 | https://github.com/notofonts/noto-cjk |
| 衬线（长篇正文） | Source Serif 4 | SIL OFL 1.1 | https://github.com/adobe-fonts/source-serif |
| 衬线（中文） | Noto Serif CJK SC / Source Han Serif SC | SIL OFL 1.1 | https://github.com/notofonts/noto-cjk |
| 等宽（代码/数据） | IBM Plex Mono | SIL OFL 1.1 | https://github.com/IBM/plex |

## 使用说明

- Web 环境优先使用系统字体栈与开源字体的 `@font-face` 引入；
- Matplotlib 绘图字体在 [`../../scripts/pc_style.py`](../../scripts/pc_style.py) 中配置，
  缺失中文字体时回退到 `DejaVu Sans`（拉丁字符可读，中文可能缺字）；
- 若需在图中渲染中文，请先安装 Noto Sans CJK SC 或 Source Han Sans SC。
