import tkinter as tk

main = tk.Tk()
main.title("had")
main.config(bg="#E4E2E2")
main.geometry("734x619")
main.update_idletasks()

geometryX = 0
geometryY = 0

main.geometry("+%d+%d"%(geometryX, geometryY))

menu = tk.Menu(main)
main.config(menu=menu)

def create_frame(x, y):
    frame = tk.Frame(master=main)
    frame.config(bg="#EDECEC")
    frame.place(x=x+101, y=y+101, width=100, height=100)
    return frame