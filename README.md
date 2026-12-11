# MOG2 背景建模与运动区域提取

使用 OpenCV MOG2 获取背景及前景掩码，结合开闭运算、膨胀和连通域过滤，导出处理阶段视频。


## 处理流程

输入视频 → MOG2 背景建模 → 前景掩码 → 形态学处理 → 连通域过滤 → 背景与掩码视频。

## 主要文件

| 文件 | 说明 |
| --- | --- |
| `norm_diff.py` | 背景提取和各阶段掩码输出 |
| `norm_diff_raw.py` | 使用另一视频输入的实验版本 |
| `requirements.txt` | NumPy 和 OpenCV 依赖 |

输入为 OpenCV 可读取的视频；输出包括背景视频 `res0_bg.mp4` 和各处理阶段的掩码视频。可结合[事件表征项目](https://github.com/Eolande666/paper_complex_background)了解相关运动区域实验。

## 使用方法

```bash
python -m pip install -r requirements.txt
python norm_diff.py
```

运行前修改 `norm_diff.py` 顶部的 `input_video`，或将对应视频放在工作目录。`norm_diff_raw.py` 保留另一输入视频的实验版本。两者默认输出 `res0_bg.mp4` 和 `res1` 至 `res5` 掩码视频，请在独立输出目录运行，避免覆盖同名结果。

原始视频、背景截图和生成视频不随仓库上传。保留原始算法，尚未对真实视频重新验证。
