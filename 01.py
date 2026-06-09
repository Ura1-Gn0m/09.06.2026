import tkinter as tk

# создать основное окно
root = tk.Tk()
root.geometry('600x400') #размеры окна

# это текстовый элемент
label = tk.Label(text='привет, это моя первая программа!')
label.grid(row=0, column=1)

extra_label = tk.Label(text='Круто, продолжай в том же духе!!!', fg='red')
clicks = 0
# кнопки
def click():
    global clicks
    clicks += 1
    clik_lab.config (text=f'Кликов: {clicks} раз!')
    print('вы кликнули', clicks)
    if clicks == 10:
        # extra_label = tk.Label(text='Круто, продолжай в том же духе!!!', fg='red')

        extra_label.grid(row=2, column=0)

    if clicks == 11:
        extra_label.config(text='')

button = tk.Button(text='Тыкни на кнопку!', command=click)
button.grid(row=1, column=0)

clik_lab = tk.Label(text=f'Кликов: {clicks} раз!', font=('Arial', 25), fg='red')
clik_lab.grid(row=3, column=1)



names = tk.Label(text='Введите имена участников:')
names.grid(row=4, column=0)
# создаём поле для ввода данных!
text_input = tk.Entry()
text_input.grid(row=5, column=0)


col = 0
def input_click():
    global col

    text = text_input.get()
    print(text)
    text1 = tk.Label(text=text)
    text1.grid(row=7, column=col)
    col += 1
    text_input.delete(0,tk.END)

get_input = tk.Button(text='отправить', command=input_click)
get_input.grid(row=6, column=0)


label = tk.Label(text='выбери свой путь: ')
label.grid(row=7, column= 1)

cd1 = tk.Checkbutton(text='приключение')
cd1.grid(row=8, column=0)

cd1 = tk.Checkbutton(text='херня')
cd1.grid(row=9, column=0)



def show():
    print(select_option.get())

select_option = tk.StringVar(value='тест')

rb1 = tk.Radiobutton(text='приключение', variable=select_option, value='basic', command=show)
rb2 = tk.Radiobutton(text='херня', variable=select_option, value='abv', command=show)
rb1.grid(row=10, column=1)
rb2.grid(row=11, column=1)

root.mainloop()