from tkinter import *
import os, sys

root = Tk()

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS  # Temporary folder created by PyInstaller
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

icon_path = resource_path("calculator.ico")


root.geometry('444x566')
root.title("Calculator")
icon_path = os.path.join(os.path.dirname(__file__), "calculator.ico")
#root.wm_iconbitmap("calculator.ico")
root.iconbitmap(icon_path)
root.resizable(False, False)
root.config(bg = "grey")


def click(event):
    global scvalue
    text = event.widget.cget("text")
    if text == "=":
        try:
            value = eval(scvalue.get())
            scvalue.set(value)
        except Exception as e:
            scvalue.set("Error")
            screen.update()

    elif text == "AC":
        scvalue.set("")
        screen.update()
    elif text == "⌫":
        dash = scvalue.get() #item 
        scvalue.set(dash[:-1])
        screen.update()
    else:
        scvalue.set(scvalue.get() + text)
        screen.update()


scvalue = StringVar()
scvalue.set("")
screen = Entry(root, textvariable = scvalue,
               font = "lucida 40 bold", bg = "#343434", fg = "white")
screen.pack(fill = 'x', ipadx = 9, padx = 5, pady = 5)


#Frames
mainframe = Frame(root, bg = "grey")
mainframe.pack(side = 'left',anchor = "s")

subframe = Frame(root)
subframe.pack(side = "bottom", anchor = "e")

frame0 = Frame(mainframe)
frame0.pack(side= "bottom")

frame_c = Frame(mainframe, bg = "grey")
frame_c.pack(side = TOP, anchor = "w", fill = "x", pady = 10)

f1 = Frame(mainframe, bg = "grey")
for i in range(3):
    btn = Button(f1, text = f"{9-i}", font = "lucida 30 bold",
                 height = 1, width = 3, bg = "black", fg = "white")
    btn.bind("<Button-1>", click)
    btn.pack(side = 'left', padx = 6, pady = 6)
f1.pack()


f2 = Frame(mainframe, bg = "grey")
for i in range(3):
    btn = Button(f2, text = f"{6-i}", font = "lucida 30 bold",
                 height = 1, width = 3 , bg = "black", fg = "white")
    btn.bind("<Button-1>", click)
    btn.pack(side = 'left', padx = 6, pady = 6)
f2.pack()


f3= Frame(mainframe, bg = "grey")
for i in range(3):
    btn = Button(f3, text = f"{3-i}", font = "lucida 30 bold",
                 height = 1, width = 3, bg = "black", fg = "white")
    btn.bind("<Button-1>", click)
    btn.pack(side = 'left', padx = 6, pady = 6)

f3.pack()


f3_ = Frame(frame0, bg = "grey")
btnx = Button(f3_, text = "0", font = "lucida 30 bold", width = 3,
              bg = "black", fg = "white")
btnx.bind("<Button-1>", click)
btnx.pack(side = "left", padx = 6, pady = 6)

btnn = Button(f3_, text = "00", font = "lucida 30 bold", width = 3,
              bg = "black", fg = "white")
btnn.bind("<Button-1>", click)
btnn.pack(side = "left", padx = 6, pady = 6)

btna =Button(f3_, text = ".", font = "lucida 30 bold", width =3,
             bg = "black", fg = "white")
btna.bind("<Button-1>", click)
btna.pack(side = "left", padx = 6, pady = 6)

f3_.pack(side = BOTTOM)


f4 = Frame(subframe)
btn1 = Button(subframe, text = "+", font = "lucida 30 bold", width = 3,
              bg = "black", fg = "white")
btn1.bind("<Button-1>", click)

btn2 = Button(subframe, text = "-", font = "lucida 30 bold",
              width = 3, bg = "black", fg = "white")
btn2.bind("<Button-1>", click)

btn3 = Button(f4, text = "*", font = "lucida 30 bold",
              width = 3, bg = "black", fg = "white")
btn3.bind("<Button-1>", click)

btn4 = Button(frame_c, text = "⌫", font = "lucida 20 bold",
              width = 3, bg = "blue", fg = "white")
btn4.bind("<Button-1>", click)

btn5 = Button(frame_c, text = "AC", font = "lucida 30 bold",
              width = 3, bg = "red", fg = "white")
btn5.bind("<Button-1>", click)

btn6 = Button(f4, text = "=", font = "lucida 30 bold",
              width = 3, bg = "black", fg = "white")
btn6.bind("<Button-1>", click)

btn7 = Button(f4, text = "/", font = "lucida 30 bold",
              width = 3, bg = "black", fg = "white")
btn7.bind("<Button-1>", click)

btn5.pack(side= LEFT, anchor = NW, ipadx = 30)
btn4.pack(side = RIGHT, anchor = NE, ipadx = 25, ipady = 1)
btn1.pack(anchor = "w")
btn2.pack(anchor = "e")
btn3.pack()
btn7.pack()
btn6.pack()


f4.pack(side= BOTTOM)


root.mainloop()
