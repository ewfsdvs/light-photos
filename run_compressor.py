from image_compressor import compress_folder


def main():
    compress_folder(
        input_folder="images",
        output_folder="compressed_images",
        max_width=1280,
        max_height=1280,
        quality=75
    )


if __name__ == "__main__":
    main()