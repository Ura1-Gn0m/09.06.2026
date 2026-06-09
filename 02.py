import tkinter as tk

# создать основное окно
root = tk.Tk()
root.geometry('800x600') #размеры окна


text_1 = tk.Label(text='первое число:')
text_1.grid(row=1,column=0)

text_input_1 = tk.Entry()
text_input_1.grid(row=1, column=1)

text_2 = tk.Label(text='второе число:')
text_2.grid(row=1,column=2)

text_input_2 = tk.Entry()
text_input_2.grid(row=1, column=3)


ursw = tk.Label(text='', font=('Arial', 20))
ursw.grid(row=4, column=1)

def plus():
    global col

    text = int(text_input_1.get())
    text1 = int(text_input_2.get())

    print(text + text1)
    
    a = '+'


    ursw.config(text=f'{text}{a}{text1}={text + text1}')

    text_input_1.delete(0,tk.END)
    text_input_2.delete(0,tk.END)

def min():
    

    text = int(text_input_1.get())
    text1 = int(text_input_2.get())

    print(text - text1)
    
    a = '-'

    # ИСПРАВЛЕНО: меняем текст через config
    ursw.config(text=f'{text}{a}{text1}={text - text1}')

    text_input_1.delete(0,tk.END)
    text_input_2.delete(0,tk.END)

def umnoj():
    

    text = int(text_input_1.get())
    text1 = int(text_input_2.get())

    print(text * text1)
    
    a = '*'

  
    ursw.config(text=f'{text}{a}{text1}={text * text1}')

    text_input_1.delete(0,tk.END)
    text_input_2.delete(0,tk.END)

def delen():
   

    text = int(text_input_1.get())
    text1 = int(text_input_2.get())

    print(text / text1)
    
    a = '/'


    ursw.config(text=f'{text}{a}{text1}={round( text / text1, ndigits=3 )}')

    text_input_1.delete(0,tk.END)
    text_input_2.delete(0,tk.END)

def step():
   

    text = int(text_input_1.get())
    text1 = int(text_input_2.get())

    print(text / text1)
    
    a = '**'

    if text**text1 != round( text ** text1, ndigits=3 ):

        ursw.config(text=f'{text}{a}{text1}≈{round( text ** text1, ndigits=3 )}')
    else:
        ursw.config(text=f'{text}{a}{text1}={round( text ** text1, ndigits=3 )}')

    text_input_1.delete(0,tk.END)
    text_input_2.delete(0,tk.END)
    


get_input = tk.Button(text='плюс', command=plus)
get_input.grid(row=1, column=4)

get_input = tk.Button(text='вычесть', command=min)
get_input.grid(row=1, column=5)

get_input = tk.Button(text='умножить', command=umnoj)
get_input.grid(row=1, column=6)

get_input = tk.Button(text='поделить', command=delen)
get_input.grid(row=1, column=7)

get_input = tk.Button(text='в степень', command=step)
get_input.grid(row=1, column=8)







root.mainloop()
