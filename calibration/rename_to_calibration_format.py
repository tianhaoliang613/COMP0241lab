import os
import glob
import re

# 获取所有jpg文件
all_files = glob.glob('calibration_images/*.jpg')

# 筛选出需要重命名的文件（排除已重命名的calibration_image_*.jpg文件）
files_to_rename = []
for f in all_files:
    basename = os.path.basename(f)
    # 只重命名非calibration_image_开头的文件
    if not basename.startswith('calibration_image_'):
        files_to_rename.append(f)

# 按时间戳排序
files_to_rename.sort()

print(f"Found {len(files_to_rename)} files to rename to calibration_image format")

# 批量重命名
for i, old_path in enumerate(files_to_rename, 1):
    new_name = f'calibration_image_{i:02d}.jpg'
    new_path = os.path.join('calibration_images', new_name)
    os.rename(old_path, new_path)
    print(f'Renamed: {os.path.basename(old_path)} -> {new_name}')

print(f'\nTotal files renamed: {len(files_to_rename)}')
