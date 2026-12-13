from flask import Flask, render_template, request# импорт библиотеки

app = Flask(__name__)#Создаём сайт

@app.route("/", methods=["GET", "POST"])# если кто-то попросит адрес, то выполнится нижняя функция
def hello():
    print("Кто-то зашел на главную страницу!")
    return render_template("index.html", name="Иван")


@app.route("/about")
def about():
    return render_template("about.html")

print("Я запустился при старте сервера!")
if __name__ == "__main__":
    app.run(debug=True)#Сервер запустился и застрял здесь
    print("EW")