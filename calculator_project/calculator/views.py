from django.shortcuts import render

def calculator_view(request):
    result = None
    error = None

    if request.method == "POST":
        try:
            a = float(request.POST.get("a"))
            b = float(request.POST.get("b"))
            operation = request.POST.get("operation")

            if operation == "add":
                result = a + b
            elif operation == "sub":
                result = a - b
            elif operation == "mul":
                result = a * b
            elif operation == "div":
                if b == 0:
                    error = "Деление на ноль невозможно"
                else:
                    result = a / b
        except ValueError:
            error = "Введите корректные числа"

    return render(request, "calculator/calculator.html", {
        "result": result,
        "error": error
    })
