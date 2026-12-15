from flask import Flask, render_template, request# импорт библиотеки

app = Flask(__name__)#Создаём сайт

@app.route("/", methods=["GET", "POST"])# разрешаем этой странице принимать два типа запросов
def hello():
    if request.method == "POST":
        print("Кнопка нажата, данные пришли!")
        url = request.form.get("site_url")
        print(f"Пользователь ввёл: {url}")
    return render_template("index.html", name="Иван")


@app.route("/about")
def about():
    return render_template("about.html")

print("Я запустился при старте сервера!")
if __name__ == "__main__":
    app.run(debug=True)#Сервер запустился и застрял здесь
    print("EW")