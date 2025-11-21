import qrcode
url=input("Enter your URL: ")
filename=input("file name you want to save it as: ")
if not(filename.endswith(".png")):
    filename=filename+".png"

img=qrcode.make(url)
img.save(filename)