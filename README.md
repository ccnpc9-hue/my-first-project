# JSON Leaf

单文件中文 JSON 工具。下载 index.html，用现代浏览器打开即可，无需构建或联网。若设备限制本地 HTML，可在项目目录运行 `python -m http.server 8080 --bind 127.0.0.1`，访问 http://127.0.0.1:8080 。

粘贴文本或导入 UTF-8 文件，选择两格缩进、四格缩进或压缩，然后复制结果或下载 leaf.json。输入只在当前页面处理，刷新即丢失。

使用 JSON.parse 校验语法，按原始文本排版，保留大整数、重复键和转义序列。重复键可能被其他解析器覆盖。仅支持标准 JSON。文件上限 4 MB，输入上限 100 万个 UTF-16 代码单元，嵌套上限 256 层。

## 测试

使用 Python 3，运行 `pip install playwright`、`playwright install chromium` 和 `python test.py`。测试优先使用系统 Chromium，离线模拟页面响应。

## 许可

MIT，详见 LICENSE。
