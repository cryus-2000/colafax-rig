# COLAFAX · 互动立绘

[打开银雾](https://cryus-2000.github.io/colafax-rig/#silver)　／　[打开夜幕](https://cryus-2000.github.io/colafax-rig/#night)　／　[查看立绘 Skill](skills/live2d-web-rig/SKILL.md)

一套在浏览器里运行的 Live2D 风格互动立绘。试试在「夜幕」里选「挑眉」，叠加「脸红」，再按 `P` 抱胸。切换到「银雾」后，镜头会保留原来的构图。

网页用 WebGL 2 和 Canvas 绘制角色，图像和脚本都包含在 [index.html](index.html) 中。想离线使用，可以[下载这个文件](https://raw.githubusercontent.com/cryus-2000/colafax-rig/main/index.html)，用支持 WebGL 2 的浏览器打开。运行立绘无需安装 Codex 或 Python。

## 互动与装扮

| 面板 | 可以尝试的操作 |
| --- | --- |
| 互动 | 浏览 28 种表情，叠加脸红、扶镜、泪光或哈欠。试试说话、微风、舒展双臂和抱胸。夜幕还支持双手叉腰、单手叉腰和叉腰推眼镜。 |
| 装扮 | 在银雾与夜幕之间切换，单独开关夹克和配件。放大观察衣袖和腕部，或通过分层检查查看各部分。 |
| 场景 | 选择摄影棚、雨夜街巷、海边道口，或换成暗色、浅色、绿幕与透明背景。三个实景使用 Blender 预渲染。 |
| 参数 | 调整头部和视线跟随、眨眼、呼吸、发束物理等。常用搭配可以保存为当前浏览器的本地预设。 |

拖动画布平移，滚轮缩放。手机上可以用预览区下方的面板切换动作和装扮。

| 快捷键 | 操作 |
| --- | --- |
| `1` – `8` / `Shift` + `1` – `8` | 选择第一页 / 第二页的表情 |
| `[` / `]` | 循环切换全部表情 |
| `P` | 抱胸或放下双臂 |
| `F` / `Esc` | 切换专注模式 / 退出专注模式 |

右上角可导出透明 PNG，展开菜单可保存带背景 PNG 或录制无声 WebM。视频录制取决于浏览器的编码支持。「麦克风口型」需要主动授权，仅在本机用音量驱动嘴巴，声音不会写入视频。

## 用 Codex 制作和调试立绘

[**live2d-web-rig**](skills/live2d-web-rig/) 整理了这个项目的分层、动作绑定和逐帧验收方法。可以用它分析其他网页立绘项目，或对照[分层与动作指南](skills/live2d-web-rig/references/rigging.md)手动排查。

在 Codex 中发送下面这句话即可请求安装。

> 请从 https://github.com/cryus-2000/colafax-rig/tree/main/skills/live2d-web-rig 安装这个 Skill。

也可以下载仓库，将整个 `skills/live2d-web-rig` 文件夹复制到 `$CODEX_HOME/skills/`。未设置 `CODEX_HOME` 时使用 `~/.codex/skills/`。重新打开 Codex 后，在包含立绘工程的工作区里试试以下请求。

> 用 $live2d-web-rig 复查抱胸。两套服装都试一下穿脱外套，找出指尖第一次穿过袖口的帧，检查收回和中途反向。
>
> 用 $live2d-web-rig 排查眨眼时的双眼线。保留下睫毛和原有眼妆，分别检查半闭眼、完全闭眼和说话时的效果。

### 检查网页内嵌裁片

下载完整仓库后，在仓库根目录使用 Python 3 运行[只读检查脚本](skills/live2d-web-rig/scripts/check_parts.py)。仅用标准库，无需执行网页代码。

```sh
python skills/live2d-web-rig/scripts/check_parts.py index.html
```

当前发布页包含 **205 个内嵌裁片**。脚本会报告重复 ID、无效原点或尺寸、缺失的图片、PNG 数据块损坏等问题。动作穿模仍需通过连续帧检查。

## 工程范围

这里提供可独立运行的网页、Skill 和检查工具。角色由自定义网页渲染器驱动，公开仓库不含 Cubism 模型、原始分层稿、Spine 数据、Blender 工程或内部构建脚本。修改绑定与重新裁片时，需要使用相应的可编辑工程。
