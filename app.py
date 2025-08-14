from PIL import Image

def resize_image(size1, size2):
    image = Image.open(r'd:\Memories\2024-08\IMG_20240804_182759.jpg')

    print(f"Current Size: {image.size}")

    resized_image = image.resize((size1, size2))

    resized_image.save(r'd:\Memories\2024-08\lali_scene-'+ str(size1) +'.jpeg')

size1 = int(input('Enter width: '))
size2 = int(input('Enter length: '))
resize_image(size1, size2)