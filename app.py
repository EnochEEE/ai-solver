from flask import Flask, request, render_template_string
from solver import solve
import os

app = Flask(__name__)

chat_history = []

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>AI Study Solver</title>

<style>
body {
    font-family: Arial;
    background: #f2f2f2;
}

.container {
    width: 60%;
    margin: auto;
    margin-top: 20px;
}

.chat {
    display: flex;
    flex-direction: column;
}

.msg {
    padding: 10px;
    margin: 8px;
    border-radius: 10px;
    max-width: 80%;
    white-space: pre-wrap;
}

.user {
    background: #cfe9ff;
    align-self: flex-end;
}

.ai {
    background: #d9ffd6;
    align-self: flex-start;
}

input {
    width: 80%;
    padding: 10px;
}

button {
    padding: 10px;
}
</style>

</head>

<body>

<div class="container">

<h2>🤖 AI Study Solver</h2>

<div class="chat">
{% for role, text in chat %}
<div class="msg {{role}}">
{{text}}
</div>
{% endfor %}
</div>

<form method="POST">
<input name="question" placeholder="Ask anything..." required>
<button type="submit">Send</button>
</form>

</div>

</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():

    global chat_history

    if request.method == "POST":
        q = request.form["question"]
        a = solve(q)

        chat_history.append(("user", q))
        chat_history.append(("ai", a))

    return render_template_string(HTML, chat=chat_history)


# ✅ DEPLOYMENT FIX (IMPORTANT)
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)