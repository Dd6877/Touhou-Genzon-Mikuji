import tkinter as tk
from tkinter import *
from PIL import Image, ImageTk
import random
import time


def d_a(num):
    num=str(num)
    fin_num=0
    for i in num:
        if i=="1":
            fin_num*=2
            fin_num+=1
        else:
            fin_num*=2
    return fin_num

with open("save.txt","r",encoding="utf-8") as f:
    txt=f.read()

date=time.strftime('%Y%m%d',time.localtime())
print(date)

if date==txt[0:8]:
    print("今天已经签到过了")
    print("今天抛硬币得到：",txt[8:])
    num=txt[8:]
else:
    num=""
    print("今天还没有签到过")
    for i in range(7):
        num=num+str(random.randint(0,1))
        print(num[-1])
    print("今天抛硬币得到：",num)
    with open("save.txt","w",encoding="utf-8") as f:
        f.write(date+" "+str(num))



num=str(d_a(num))
bg="幻存神签/"+num+".png"
max_size=950

with Image.open(bg) as img:
    w, h = img.size
    new_height = max_size
    new_width = int(w * (max_size / h))
    resized_img = img.resize((new_width, new_height))



w = Tk()
w.title('幻存神签')
w.geometry('+0+0')

photo = ImageTk.PhotoImage(resized_img)
# 创建标签并显示图片
label = tk.Label(w, image=photo)
label.image = photo  # 保持对photo的引用，防止被垃圾回收
label.pack()

'''
f1 = Canvas(w, width=1443, height=2048)
im=PhotoImage(file=bg)
f1.create_image(0, 0, image=im, anchor='nw')
'''

w.mainloop()