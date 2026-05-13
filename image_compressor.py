from pathlib import Path
from PIL import Image, ImageOps


# 支持处理的图片格式
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}


def compress_image(
    input_path: Path,
    output_path: Path,
    max_width: int = 1280,
    max_height: int = 1280,
    quality: int = 75,
    output_format: str = "WEBP"
):
    """
    压缩单张图片

    input_path: 原图片路径
    output_path: 输出图片路径
    max_width: 最大宽度
    max_height: 最大高度
    quality: 图片质量，越低越小
    output_format: 输出格式，推荐 WEBP
    """

    with Image.open(input_path) as img:
        # 修正手机照片方向问题
        img = ImageOps.exif_transpose(img)

        # 保持比例缩放
        img.thumbnail((max_width, max_height))

        # 如果有透明通道，WEBP 可以保留；JPEG 不支持透明
        if output_format.upper() == "JPEG":
            img = img.convert("RGB")

        output_path.parent.mkdir(parents=True, exist_ok=True)

        img.save(
            output_path,
            format=output_format,
            quality=quality,
            optimize=True
        )


def compress_folder(
    input_folder: str,
    output_folder: str,
    max_width: int = 1280,
    max_height: int = 1280,
    quality: int = 75
):
    """
    批量压缩文件夹中的图片
    """

    input_folder = Path(input_folder)
    output_folder = Path(output_folder)

    if not input_folder.exists():
        print("输入文件夹不存在")
        return

    count = 0

    for file in input_folder.rglob("*"):
        if file.is_file() and file.suffix.lower() in IMAGE_EXTENSIONS:
            # 保留原来的文件夹结构
            relative_path = file.relative_to(input_folder)

            # 统一输出为 webp
            output_path = output_folder / relative_path.with_suffix(".webp")

            try:
                compress_image(
                    input_path=file,
                    output_path=output_path,
                    max_width=max_width,
                    max_height=max_height,
                    quality=quality,
                    output_format="WEBP"
                )

                old_size = file.stat().st_size / 1024
                new_size = output_path.stat().st_size / 1024

                print(f"已压缩: {file.name}")
                print(f"原大小: {old_size:.2f} KB -> 新大小: {new_size:.2f} KB")
                print("-" * 40)

                count += 1

            except Exception as e:
                print(f"处理失败: {file}")
                print("错误原因:", e)

    print(f"全部完成，共处理 {count} 张图片")


if __name__ == "__main__":
    compress_folder(
        input_folder="images",
        output_folder="compressed_images",
        max_width=1280,
        max_height=1280,
        quality=75
    )