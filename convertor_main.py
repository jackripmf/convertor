from tkinter import *
import requests


# ====== КЛАСС КОНВЕРТЕРА ======
class Currency_Converter:
    rates = {}

    def __init__(self, url):
        data = requests.get(url).json()
        self.rates = data['rates']

    def convert(self, from_currency, to_currency, amount):
        initial_amount = amount
        if from_currency == 'EUR':
            amount_in_eur = amount
        else:
            amount_in_eur = amount / self.rates[from_currency]
        if to_currency == 'EUR':
            result = amount_in_eur
        else:
            result = amount_in_eur * self.rates[to_currency]
        return round(result, 2)


# ====== ФУНКЦИЯ ДЛЯ КНОПКИ ======
def convert_currency():
    from_currency = enter2.get().upper()
    to_currency = enter3.get().upper()
    amount = float(enter1.get())

    ACCESS_KEY = 'cc086b41e7d15da55fdc5004fba1cf90'
    url = 'https://data.fixer.io/api/latest?access_key=' + ACCESS_KEY
    converter = Currency_Converter(url)

    converted = converter.convert(from_currency, to_currency, amount)

    result.delete(0, END)
    result.insert(0, str(converted))

# ====== ВЫВОД СПИСКА ВАЛЮТ ======
def show_rates():
    ACCESS_KEY = 'cc086b41e7d15da55fdc5004fba1cf90'
    url = 'https://data.fixer.io/api/latest?access_key=' + ACCESS_KEY
    converter = Currency_Converter(url)
    list_of_rates = list(converter.rates.keys())
    for i in range(0, len(list_of_rates), 10):
        print(' '.join(list_of_rates[i:i+10]))



# ====== ИНТЕРФЕЙС ======
root = Tk()


root.title('Currency Converter')

label1 = Label(root, text='Input the Amount for Conversion')
label2 = Label(root, text='Convert From Currency')
label3 = Label(root, text='Convert To Currency')
label4 = Label(root, text='Result:')

button = Button(root, text='Convert', command=convert_currency)
button_rates = Button(root, text='Show Rates', command=show_rates)

enter1 = Entry(root, borderwidth=5)  # Сумма
enter2 = Entry(root, borderwidth=5)  # Из какой
enter3 = Entry(root, borderwidth=5)  # В какую

result = Entry(root, borderwidth=15)

# Расположение
label1.grid(row=0, column=0, padx=5, pady=5)
label2.grid(row=1, column=0, padx=5, pady=5)
label3.grid(row=2, column=0, padx=5, pady=5)
label4.grid(row=3, column=0, padx=5, pady=5)

enter1.grid(row=0, column=1, padx=5, pady=5)
enter2.grid(row=1, column=1, padx=5, pady=5)
enter3.grid(row=2, column=1, padx=5, pady=5)

button.grid(row=4, column=0, columnspan=2, pady=10)

result.grid(row=3, column=1, padx=5, pady=5)

button_rates.grid(row=5, column=1, padx=5, pady=5, columnspan=2)

root.mainloop()