from django import forms

class CalculatorForm(forms.Form):
    OPERATIONS = [
        ('+', 'Сложение'),
        ('-', 'Вычитание'),
        ('*', 'Умножение'),
        ('/', 'Деление'),
        ('^', 'Возведение в степень'),
        ('sqrt', 'Квадратный корень'),
    ]

    number1 = forms.FloatField(label='Первое число', widget=forms.NumberInput(attrs={'step': 'any'}))
    number2 = forms.FloatField(label='Второе число', required=False, widget=forms.NumberInput(attrs={'step': 'any'}))
    operation = forms.ChoiceField(label='Операция', choices=OPERATIONS)
