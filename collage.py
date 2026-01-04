import os
import cv2
from PIL import Image

os.chdir("C:/Users/ishita.jadolia@aics.espritscholen.nl/Desktop/Coding/open cv/collageimages")
path = "C:/Users/ishita.jadolia@aics.espritscholen.nl/Desktop/Coding/open cv/collageimages"
meanheight = 0
meanwidth = 0
img_num = len(os.listdir("."))
for file in os.listdir("."):
    img = Image.open(os.path.join(path,file))
    width,height = img.size
    meanwidth = meanwidth + width
    meanheight = meanheight + height

meanwidth = meanwidth//img_num
meanheight = meanheight // img_num

for file in os.listdir("."):
    if file.endswith(".jpeg") or file.endswith(".jpg") or file.endswith(".png"):
        img = Image.open(os.path.join(path,file))
        width,height = img.size
        resized = img.resize((meanwidth,meanheight),Image.ANTIALIAS)
        resized.save(file,"JPEG",quality = 95)

def Video_Generator():
    name = "Collage.avi"
    os.chdir("/Users/ishita.jadolia@aics.espritscholen.nl/Desktop/Coding/open cv/collageimages")
    images = []
    for img in os.listdir("."):
        if file.endswith(".jpeg") or file.endswith(".jpg") or file.endswith(".png"):
            images.append(img)
    frame = cv2.imread(os.path.join(".",images[0]))
    height,width,layers = frame.shape
    video = cv2.VideoWriter(name,0,1,(width,height))
    video.write(cv2.imread(os.path.join(".",image)))
    cv2.destroyAllWindows()
    video.release()

Video_Generator()