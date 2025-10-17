from os import listdir,chdir
from fpdf import FPDF
from PIL import Image

COMBINED_NAME = 'combined_{0}.jpg'

# 新添加了一个生成的文件名称参数
def long_image_to_pdf(image_path, output_pdf):
    # 1. 用 PIL 获取图片像素尺寸
    with Image.open(image_path) as img:
        img_width_px, img_height_px = img.size
        dpi = img.info.get('dpi', (96, 96))  # 默认 DPI 为 96
        dpi_x, dpi_y = dpi if isinstance(dpi, tuple) else (dpi, dpi)

    # 2. 将像素转换为毫米（1 英寸 = 25.4 毫米）
    img_width_mm = img_width_px / dpi_x * 25.4
    img_height_mm = img_height_px / dpi_y * 25.4

    # 3. 创建自定义尺寸的 PDF 页面（注意：fpdf 默认单位是 mm）
    pdf = FPDF(unit="mm", format=(img_width_mm, img_height_mm))
    pdf.add_page()

    # 4. 插入图片，铺满整页（w=0 表示使用图片原始宽高比，但需指定宽度或高度）
    pdf.image(image_path, x=0, y=0, w=img_width_mm, h=img_height_mm)

    # 5. 保存 PDF
    pdf.output(output_pdf)
    print(f"已保存 PDF: {output_pdf}")

def isPictureFile(filename):
	return filename.endswith(".jpg") or filename.endswith(".png") or filename.endswith(".jpeg")

def image_combine(image_list, image_num):

	# 只打开文件夹中的图片文件
	fileList = listdir(image_list) # get list of all files
	fileList = [f for f in fileList if isPictureFile(f)]
	# 按照文件名称进行排序
	fileList.sort(key=lambda f: int(f.split('.')[0])) # tips：图片名称需要用数字按顺序命名好
	images = [Image.open(x) for x in fileList]

	widths, heights = zip(*(i.size for i in images))

	# heights = [height + 500 for height in heights] # 每个图片的高度增加500像素

	total_width = max(widths)
	max_height = sum(heights)

	new_im = Image.new('RGB', (total_width, max_height))

	# 添加y_offset以竖直排列
	y_offset = 0
	for im in images:
		new_im.paste(im, (0,y_offset))
		y_offset += im.size[1]

	new_im.save(COMBINED_NAME.format(image_num))

def main():
	path = r"C:/Users/qiuyy/Desktop/神驹区域/2019" # get the path of images
	filename = "2019English2"
	chdir(path)
	image_combine(path, filename)
	long_image_to_pdf(COMBINED_NAME.format(filename), f"{filename}.pdf")

if __name__ == "__main__":
	main()