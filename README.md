# photo-collage-skill 照片拼图工具

一个单文件、纯本地运行的照片拼图工作台。照片在浏览器内存里处理，**不上传服务器**，也不写入本地存储。

在线体验：https://photo-collage-studio-00962.app.workbuddy.host/?sharecode=L5BUPR6CYG

## 功能

- **排版**：固定模板（两图横/竖排、三图横排、四宫格、六宫格、九宫格）、自定义行×列、画布比例（1:1 / 4:3）与 A4/A5 横竖版
- **一键场景**：旅行日志 / 复古相册 / 极简白底 / 电影宽幅，一次设好整套样式，不覆盖照片、文字和水印
- **样式微调**：格子间隙、外边框、圆角、背景色
- **文字与水印**：多种中文字体（已内嵌）、字号/颜色/描边/阴影、可拖拽定位；文字或图片水印、九宫格定位、透明度与旋转
- **照片调整**：滤镜与强度（可全局或单张）、亮度、对比度、饱和度、色调、模糊、旋转、水平/垂直翻转、一键重置
- **画布交互**：点选照片、8 个手柄改格子大小、拖拽换图、滚轮/双指捏合缩放照片
- **导出**：1x/2x/3x 高清导出整张拼图；右键提取单张原始照片；弹层手动下载或复制图片，不自动下载
- **操作安全**：撤销 / 重做 / 误清空恢复

## 目录结构

本仓库的文件都平铺在根目录：

```text
photo-collage-skill/
├── SKILL.md                 # WorkBuddy 技能说明
├── README.md                # 本文件
├── LICENSE                  # MIT 许可证
├── 测试清单.md               # 验收清单（含隐私保护确认）
├── collage.html             # 主页面，单文件含全部 CSS/JS/字体
└── package_skill.py         # 发布前校验 + 打包脚本
```

> 开发机上的源码用 `assets/` 和 `scripts/` 子目录，发布时平铺到了根目录，内容完全相同。

## 本地使用

直接用浏览器打开 `collage.html` 即可，无需联网、无需安装依赖。手机使用推荐打开上面的在线链接；微信里点右上角「···」→「在浏览器中打开」。

## 作为 WorkBuddy Skill 使用

把整个 `photo-collage-skill` 目录放到 `~/.workbuddy/skills/` 下，重启 WorkBuddy 后即可通过「拼图 / 九宫格 / collage」等触发词调用。

## 隐私与安全

- 页面无任何外部 URL；内嵌字体，不依赖 CDN。
- 严格 CSP：只允许 `data:` / `blob:` 本地内存资源，外部域名请求会被浏览器拒绝。
- 代码不含 `localStorage` / `cookie` / `indexedDB` / XHR / `sendBeacon` / WebSocket。
- 照片仅存在于浏览器内存，关闭页面即释放；导出前只弹层预览，由用户手动下载/复制。

验收方法见 [`测试清单.md`](测试清单.md) 的「四、隐私保护确认」。

## 打包发布

在开发机源码目录（使用 `assets/` 与 `scripts/` 子目录的那份）运行：

```bash
python scripts/package_skill.py
```

脚本会校验元数据、文件完整性、外链、CSP、DOM 结构和 JS 语法，并在工作区 `photo-collage-release/` 生成 `photo-collage-skill-v1.0.0.zip`。仓库里的 `package_skill.py` 是同一份脚本，平铺到了根目录。

## License

[MIT](LICENSE)
