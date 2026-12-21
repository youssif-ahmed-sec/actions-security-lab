from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>Math Calculator</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 500px; margin: 40px auto; padding: 0 20px; }
        input { padding: 8px; margin: 5px 0; width: 100%; box-sizing: border-box; }
        button { padding: 10px 15px; margin-top: 10px; cursor: pointer; }
        .error { color: #b00020; margin-top: 15px; }
        .results { margin-top: 20px; background: #f4f4f4; padding: 15px; border-radius: 5px; }
        ul { list-style: none; padding: 0; }
        li { padding: 4px 0; }
    </style>
</head>
<body>
    <h2>Two-Number Math Calculator</h2>
    <form method="POST">
        <label for="num1">First Number:</label>
        <input type="text" id="num1" name="num1" value="{{ num1 }}" required>

        <label for="num2">Second Number:</label>
        <input type="text" id="num2" name="num2" value="{{ num2 }}" required>

        <button type="submit">Calculate</button>
    </form>

    {% if error %}
        <p class="error"><strong>Error:</strong> {{ error }}</p>
    {% endif %}

    {% if results %}
        <div class="results">
            <h3>Results</h3>
            <ul>
                {% for operation, value in results.items() %}
                    <li><strong>{{ operation }}:</strong> {{ value }}</li>
                {% endfor %}
            </ul>
        </div>
    {% endif %}
</body>
</html>
"""


def calculate_operations(a: float, b: float) -> dict:
    """Perform all basic math operations on two numbers."""
    results = {
        "Sum (a + b)": a + b,
        "Difference (a - b)": a - b,
        "Product (a * b)": a * b,
        "Power (a ^ b)": a ** b,
    }

    if b == 0:
        results["Quotient (a / b)"] = "Undefined (division by zero)"
        results["Floor Division (a // b)"] = "Undefined (division by zero)"
        results["Modulo (a % b)"] = "Undefined (division by zero)"
    else:
        results["Quotient (a / b)"] = a / b
        results["Floor Division (a // b)"] = a // b
        results["Modulo (a % b)"] = a % b

    return results


@app.route("/", methods=["GET", "POST"])
def index():
    results = None
    error = None
    num1 = ""
    num2 = ""

    if request.method == "POST":
        num1 = request.form.get("num1", "").strip()
        num2 = request.form.get("num2", "").strip()

        try:
            a = float(num1)
            b = float(num2)
            results = calculate_operations(a, b)
        except ValueError:
            error = "Please enter valid numbers."
        except OverflowError:
            error = "Result is too large to compute."

    return render_template_string(
        HTML_TEMPLATE,
        results=results,
        error=error,
        num1=num1,
        num2=num2,
    )


if __name__ == "__main__":
    app.run(debug=True)
