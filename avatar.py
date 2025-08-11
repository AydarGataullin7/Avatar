from PIL import Image

image=Image.open("monro.jpg")
image_red, image_green, image_blue=image.split()


coord_image_red=(40, 0, image_red.width, image_red.height)
crop_red_m=image_red.crop(coord_image_red)
coord_pic=(20, 0, image_red.width-20, image_red.height)
crop_red_pic=image_red.crop(coord_pic)
red_ch=Image.blend(crop_red_m, crop_red_pic, 0.5)


coord_image_green=(20, 0, image_green.width - 20, image_green.height)
green_ch=image_green.crop(coord_image_green)


coord_image_blue=(0, 0, image_blue.width - 40, image_blue.height)
crop_blue_image=image_blue.crop(coord_image_blue)
coord_pic_blue=(20, 0, image_blue.width - 20, image_blue.height)
crop_blue_pic=image_blue.crop(coord_pic_blue)
blue_ch=Image.blend(crop_blue_image, crop_blue_pic, 0.5)


r=red_ch.convert("L")
g=green_ch.convert("L")
b=blue_ch.convert("L")


final_image=Image.merge("RGB", (r, g, b))
final_image.thumbnail((80, 80))
final_image.save("final_image.jpg")