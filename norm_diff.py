"""
更新一个纯净背景
每一帧跟纯净背景做差分并累积更新，仅使用静态区域来排除运动物体。
最终输出仅包含纯净背景的视频。

"""

import sys
import cv2
import os
import numpy as np

input_video = 'recording_20260513_dianwangshipai.avi'
output_bg = 'res0_bg.mp4'
output_mask1_orig = 'res1_mask_orig.mp4'
output_mask2_mor = 'res2_mask_mor.mp4'
output_mask3_seed = 'res3_mask_seed.mp4'
output_mask4_mor = 'res4_mask_mor.mp4'
output_mask5_final = 'res5_mask_final.mp4'

# 打开输入
cap = cv2.VideoCapture(input_video)
fps = cap.get(cv2.CAP_PROP_FPS)
if fps <= 0:
    fps = 30.0
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

fourcc = cv2.VideoWriter_fourcc(*"mp4v")
# 背景视频
out_bg = cv2.VideoWriter(output_bg, fourcc, fps, (width, height))
# 前景掩码
out_mask1_orig = cv2.VideoWriter(output_mask1_orig, fourcc, fps, (width, height), isColor=False)
output_mask2_mor = cv2.VideoWriter(output_mask2_mor, fourcc, fps, (width, height), isColor=False)
output_mask3_seed = cv2.VideoWriter(output_mask3_seed, fourcc, fps, (width, height), isColor=False)
output_mask4_mor = cv2.VideoWriter(output_mask4_mor, fourcc, fps, (width, height), isColor=False)
output_mask5_final = cv2.VideoWriter(output_mask5_final, fourcc, fps, (width, height), isColor=False)   

# 创建 MOG2 背景减法器
backsub = cv2.createBackgroundSubtractorMOG2(history=300, varThreshold=90, detectShadows=False)

frame_count = 0
while True:
    ret, frame = cap.read() 
    if not ret:
        break
    # 1. 更新模型并获取前景掩码
    mask1_orig = backsub.apply(frame)
    bg = backsub.getBackgroundImage()

    # 2. 前景形态学处理
    mask2_mor = mask1_orig.copy()
    kernel_open = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    mask2_mor = cv2.morphologyEx(mask2_mor, cv2.MORPH_OPEN, kernel_open)
    kernel_close = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    mask2_mor = cv2.morphologyEx(mask2_mor, cv2.MORPH_CLOSE, kernel_close)
    # 3. 膨胀mask2_mor得到种子区域
    mask3_seed = mask2_mor.copy()
    kernel_dilate = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    mask3_seed = cv2.dilate(mask3_seed, kernel_dilate, iterations=1)
    # 4. 基于种子区域，删除大部分噪声
    mask4_mor = mask3_seed.copy()
    mask4_mor = cv2.bitwise_and(mask4_mor, mask1_orig)
    # 5. 连通域分析，进一步去除小噪点
    mask5_final = mask4_mor.copy()
    num_labels, labels = cv2.connectedComponents(mask5_final, connectivity=8)
    areas = np.bincount(labels.ravel()) # 计算每个连通域的面积
    for i in range(1, num_labels): # 跳过背景标签0
        if areas[i] < 50: # 面积小于10的连通域视为噪点
            mask5_final[labels == i] = 0

    # 处理背景帧
    if bg is None:
        bg_frame = cv2.cvtColor(cv2.UMat(frame * 0), cv2.COLOR_BGR2BGR)
    else:
        if bg.ndim == 2:
            bg_frame = cv2.cvtColor(bg, cv2.COLOR_GRAY2BGR)
        else:
            bg_frame = bg

    out_bg.write(bg_frame)
    out_mask1_orig.write(mask1_orig)
    output_mask2_mor.write(mask2_mor)
    output_mask3_seed.write(mask3_seed)
    output_mask4_mor.write(mask4_mor)
    output_mask5_final.write(mask5_final)

    frame_count += 1

cap.release()
out_bg.release()
out_mask1_orig.release()
output_mask2_mor.release()
output_mask3_seed.release()
output_mask4_mor.release()
output_mask5_final.release()

