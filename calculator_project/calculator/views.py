from django.shortcuts import render, redirect
from .forms import CalculatorForm
from datetime import datetime

# История вычислений (максимум 10 операций)
history = []

def calculator_view(request):
    form = CalculatorForm()
    result = None
    error = None

    if request.method == 'POST':
        form = CalculatorForm(request.POST)
        if form.is_valid():
            num1 = form.cleaned_data['number1']
            num2 = form.cleaned_data.get('number2')
            op = form.cleaned_data['operation']

            try:
                if op == '+':
                    result = num1 + num2
                elif op == '-':
                    result = num1 - num2
                elif op == '*':
                    result = num1 * num2
                elif op == '/':
                    if num2 == 0:
                        raise ZeroDivisionError("Деление на ноль невозможно")
                    result = num1 / num2
                elif op == '^':
                    result = num1 ** num2
                elif op == 'sqrt':
                    if num1 < 0:
                        raise ValueError("Нельзя извлечь квадратный корень из отрицательного числа")
                    result = num1 ** 0.5
                    num2 = None  # для истории

                # Сохраняем в историю
                history.insert(0, {
                    'num1': num1,
                    'num2': num2,
                    'operation': op,
                    'result': result,
                    'timestamp': datetime.now()
                })
                if len(history) > 10:
                    history.pop()

            except Exception as e:
                error = str(e)

    return render(request, 'calculator/calculator.html', {
        'form': form,
        'result': result,
        'error': error
    })

def history_view(request):
    return render(request, 'calculator/history.html', {'history': history})

def clear_history(request):
    global history
    history = []
    return redirect('calculator:history')
