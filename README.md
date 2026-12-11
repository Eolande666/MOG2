# MOG2 背景建模与运动区域提取

使用 OpenCV MOG2 获取背景及前景掩码，结合开闭运算、膨胀和连通域过滤，导出处理阶段视频。

```bash
python -m pip install -r requirements.txt
python norm_diff.py
```

运行前修改 `norm_diff.py` 顶部的 `input_video`，或将对应视频放在工作目录。`norm_diff_raw.py` 保留另一输入视频的实验版本。两者默认输出 `res0_bg.mp4` 和 `res1` 至 `res5` 掩码视频，请在独立输出目录运行，避免覆盖同名结果。

原始视频、背景截图和生成视频不随仓库上传。保留原始算法，尚未对真实视频重新验证。
