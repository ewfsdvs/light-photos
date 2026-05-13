import tkinter as tk
from tkinter import filedialog, messagebox
from image_compressor import compress_folder


def choose_input_folder():
    folder = filedialog.askdirectory(title="选择需要压缩的图片文件夹")
    if folder:
        input_var.set(folder)


def choose_output_folder():
    folder = filedialog.askdirectory(title="选择压缩后图片的保存文件夹")
    if folder:
        output_var.set(folder)


def start_compress():
    input_folder = input_var.get()
    output_folder = output_var.get()

    if not input_folder:
        messagebox.showwarning("提示", "请先选择需要压缩的图片文件夹")
        return

    if not output_folder:
        messagebox.showwarning("提示", "请先选择保存文件夹")
        return

    try:
        max_width = int(width_var.get())
        max_height = int(height_var.get())
        quality = int(quality_var.get())

        compress_folder(
            input_folder=input_folder,
            output_folder=output_folder,
            max_width=max_width,
            max_height=max_height,
            quality=quality
        )

        messagebox.showinfo("完成", "图片压缩完成！")

    except ValueError:
        messagebox.showerror("错误", "宽度、高度、质量必须是数字")

    except Exception as e:
        messagebox.showerror("错误", f"压缩失败：{e}")


# 创建窗口
root = tk.Tk()
root.title("图片批量压缩工具")
root.geometry("600x330")
root.resizable(False, False)

# 变量
input_var = tk.StringVar()
output_var = tk.StringVar()
width_var = tk.StringVar(value="1280")
height_var = tk.StringVar(value="1280")
quality_var = tk.StringVar(value="75")

# 输入文件夹
tk.Label(root, text="需要压缩的图片文件夹：").pack(anchor="w", padx=20, pady=(20, 5))

input_frame = tk.Frame(root)
input_frame.pack(fill="x", padx=20)

tk.Entry(input_frame, textvariable=input_var, width=55).pack(side="left", padx=(0, 10))
tk.Button(input_frame, text="选择文件夹", command=choose_input_folder).pack(side="left")

# 输出文件夹
tk.Label(root, text="压缩后保存到：").pack(anchor="w", padx=20, pady=(15, 5))

output_frame = tk.Frame(root)
output_frame.pack(fill="x", padx=20)

tk.Entry(output_frame, textvariable=output_var, width=55).pack(side="left", padx=(0, 10))
tk.Button(output_frame, text="选择保存位置", command=choose_output_folder).pack(side="left")

# 参数设置
settings_frame = tk.Frame(root)
settings_frame.pack(padx=20, pady=20, fill="x")

tk.Label(settings_frame, text="最大宽度：").grid(row=0, column=0, padx=5, pady=5)
tk.Entry(settings_frame, textvariable=width_var, width=10).grid(row=0, column=1, padx=5)

tk.Label(settings_frame, text="最大高度：").grid(row=0, column=2, padx=5, pady=5)
tk.Entry(settings_frame, textvariable=height_var, width=10).grid(row=0, column=3, padx=5)

tk.Label(settings_frame, text="图片质量：").grid(row=0, column=4, padx=5, pady=5)
tk.Entry(settings_frame, textvariable=quality_var, width=10).grid(row=0, column=5, padx=5)

# 开始按钮
tk.Button(
    root,
    text="开始压缩",
    command=start_compress,
    width=20,
    height=2
).pack(pady=15)

root.mainloop()