import requests

class Currency_Converter:
    # Словарь для хранения курсов валют
    rates = {}

    def __init__(self, url):
        # Запрос данных с URL-адреса или веб-страницы
        data = requests.get(url).json()

        # Извлечение курсов валют из полученных данных
        self.rates = data['rates']

    def convert(self, from_currency, to_currency, amount):
        initial_amount = amount

        # Конвертируем через EUR (базовая валюта API)
        if from_currency == 'EUR':
            amount_in_eur = amount
        else:
            amount_in_eur = amount / self.rates[from_currency]

        # Конвертируем из EUR в целевую валюту
        if to_currency == 'EUR':
            result = amount_in_eur
        else:
            result = amount_in_eur * self.rates[to_currency]

        result = round(result, 2)
        print('{} {} = {} {}'.format(initial_amount, from_currency, result,
                                     to_currency))


if __name__ == '__main__':
    ACCESS_KEY = 'cc086b41e7d15da55fdc5004fba1cf90'
    url = str.__add__('https://data.fixer.io/api/latest?access_key=', ACCESS_KEY)
    converter = Currency_Converter(url)
    print(converter.rates.keys())
    from_country = input('Convert from currency: ')
    to_country = input('Convert to  currency: ')
    amount = int(input('Enter amount: '))

    converter.convert(from_country, to_country, amount)