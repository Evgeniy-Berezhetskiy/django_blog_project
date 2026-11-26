from django.urls.converters import IntConverter

class FourDigitYearConverter(IntConverter):
    regex = '[0-9]{4}'  # Ровно 4 цифры от 0 до 9

    def to_python(self, value):
        return int(value)  # Превращаем строку '2024' в число 2024

    def to_url(self, value):
        return f'{value:04d}'  # Превращаем обратно в строку (если надо)
