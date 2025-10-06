from tkinter import*
import tkinter as tk

wnd = tk.Tk()
wnd.geometry("500x450")
wnd.title("Калькулятор")
wnd.resizable(False,False)
fnt_1 = ("Arial",18,"bold")
display_filed = None
current_input = 0


#жмем цифры
def show_one():
    if display_filed:
        display_filed.insert(tk.END,"1")

def show_two():
    if display_filed:
        display_filed.insert(tk.END, "2")

def show_three():
    if display_filed:
        display_filed.insert(tk.END,"3")

def show_four():
    if display_filed:
        display_filed.insert(tk.END,"4")

def show_five():
    if display_filed:
        display_filed.insert(tk.END,"5")

def show_six():
    if display_filed:
        display_filed.insert(tk.END,"6")

def show_seven():
    if display_filed:
        display_filed.insert(tk.END,"7")

def show_eight():
    if display_filed:
        display_filed.insert(tk.END,"8")

def show_nine():
    if display_filed:
        display_filed.insert(tk.END,"9")

def show_zero():
    if display_filed:
        display_filed.insert(tk.END, "0")

#жмем знаки всякие цифры
def show_plus():
    if display_filed:
        display_filed.insert(tk.END,"+")

def show_minus():
    if display_filed:
        display_filed.insert(tk.END,"-")

def show_multiply():
    if display_filed:
        display_filed.insert(tk.END,"*")

def show_share():
    if display_filed:
        display_filed.insert(tk.END,"/")

def show_tochka():
    if display_filed:
        display_filed.insert(tk.END, ".")


def show_ravno():
    if display_filed:
        try:
            expression = display_filed.get()
            result = eval(expression)
            display_filed.delete(0, tk.END)
            display_filed.insert(tk.END, str(result))#Вставляем результат в конец поля
        except ZeroDivisionError:
            display_filed.delete(0, tk.END)
            display_filed.insert(tk.END, "Ошибка: Деление на ноль")
        except SyntaxError:
            display_filed.delete(0, tk.END)
            display_filed.insert(tk.END, "Ошибка: Неверное выражение")
        except Exception as e:
            display_filed.delete(0, tk.END)
            display_filed.insert(tk.END, "Ошибка")

def delete():
    if display_filed:
        display_filed.delete(0, tk.END)


display_filed = tk.Entry(wnd, width=30, font=fnt_1, justify="right")
display_filed.pack(pady=25)


#тут у нас кнопки чисел

btn_1 = Button(master=wnd, text="1", command=show_one)
btn_1.place(x=185, y=80, width=100, height=75)
btn_1.configure(font=fnt_1 )

btn_2 = Button(master=wnd, text="2", command=show_two)
btn_2.place(x=290, y=80, width=100, height=75)
btn_2.configure(font=fnt_1)

btn_3 = Button(master=wnd, text="3", command=show_three)
btn_3.place(x=395, y=80, width=100, height=75)
btn_3.configure(font=fnt_1)

btn_4 = Button(master=wnd, text="4", command=show_four)
btn_4.place(x=185, y=165, width=100, height=75)
btn_4.configure(font=fnt_1)

btn_5 = Button(master=wnd, text="5", command=show_five)
btn_5.place(x=290, y=165, width=100, height=75)
btn_5.configure(font=fnt_1)

btn_6 = Button(master=wnd, text="6", command=show_six)
btn_6.place(x=395, y=165, width=100, height=75)
btn_6.configure(font=fnt_1)

btn_7 = Button(master=wnd, text="7", command=show_seven)
btn_7.place(x=185, y=250, width=100, height=75)
btn_7.configure(font=fnt_1)

btn_8 = Button(master=wnd, text="8", command=show_eight)
btn_8.place(x=290, y=250, width=100, height=75)
btn_8.configure(font=fnt_1)

btn_9 = Button(master=wnd, text="9", command=show_nine)
btn_9.place(x=395, y=250, width=100, height=75)
btn_9.configure(font=fnt_1)

btn_0 = Button(master=wnd, text="0", command=show_zero)
btn_0.place(x=290, y=335, width=100, height=75)
btn_0.configure(font=fnt_1)

# тут у нас кнопки деления умножения и т п

btn_10 = Button(master=wnd, text="+", command=show_plus)
btn_10.place(x=75, y=80, width=100, height=75)
btn_10.configure(font=fnt_1,  bg = "orange")

btn_11 = Button(master=wnd, text="-", command=show_minus)
btn_11.place(x=75, y=165, width=100, height=75)
btn_11.configure(font=fnt_1 ,  bg = "orange")

btn_12 = Button(master=wnd, text="*", command=show_multiply)
btn_12.place(x=75, y=250, width=100, height=75)
btn_12.configure(font=fnt_1 ,  bg = "orange")

btn_13 = Button(master=wnd, text="/", command=show_share)
btn_13.place(x=75, y=335, width=100, height=75)
btn_13.configure(font=fnt_1 ,  bg = "orange")

btn_14 = Button(master=wnd, text="Del", command=delete)
btn_14.place(x=190, y=335, width=100, height=75)
btn_14.configure(font=fnt_1, bg = "red")


btn_15 = Button(master = wnd , text =".", command = show_tochka)
btn_15.place(x = 395, y = 335 ,width = 100 ,height = 75)
btn_15.configure( font = fnt_1)

btn_15 = Button(master = wnd , text ="=", command=show_ravno)
btn_15.place(x = 10, y = 80 ,width = 60 ,height = 332)
btn_15.configure( font = fnt_1 ,  bg = "orange")

wnd.mainloop()
