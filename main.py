import os
import time
import gradio as gr
from ollama import Client

# --- КОНФИГУРАЦИЯ ---
OLLAMA_TOKEN = os.environ.get('OLLAMA_API_KEY', 'your_token_here')
MODEL = 'gemma4:31b-cloud'

client = Client(
    host="https://ollama.com",
    headers={'Authorization': f'Bearer {OLLAMA_TOKEN}'}
)

# Твой ASCII арт
GOD_ART = r"""
⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⠽⣻⣻⠟⠀⠾⠻⠿⠾⢉⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻
⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⡆⠈⠠⠒⠀⠈⠒⠒⣀⡘⢿⣻⠟⢿⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻
⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣉⠛⠊⢰⠋⠀⠀⠀⠀⠀⠀⠈⠓⠈⢀⣠⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻
⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⠿⠿⢿⣻⣻⣻⣻⣻⢠⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢳⢸⣻⣻⣻⣻⣻⠟⠻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻⣻
⣻⣻⣻⣻⣻⣻⣻⣻⡿⠟⠁⠀⠀⢰⣻⣻⣻⣻⡶⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢨⣻⣻⣻⣻⣻⠀⠀⠈⠛⠷⣻⣻⣻⣻⣻⣻⣻⣻
⣻⣻⣻⣻⣻⠯⠋⠁⠀⠀⠀⠀⠀⣞⣻⣻⠿⢋⡐⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢹⣻⣻⣻⣻⠆⠀⠀⠀⠀⠈⠻⢭⣻⣻⣻⣻⣻
⣻⠓⠉⠈⠀⠀⠀⠀⠀⠀⠀⠀⣸⣻⣻⡟⡁⠊⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢺⣻⣻⣻⣷⠀⠀⠀⠀⠀⠀⠀⠈⠙⠶⣻⣻
⡟⠛⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⣻⣻⠩⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⣻⣻⣻⣻⡄⠀⠀⠀⠀⠀⠀⠀⠀⠠⣤⣬
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⢉⡠⠊⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⢿⣻⣻⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠛
⠶⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠑⢄⠻⡟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠀
⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠩
⠆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⢀⣤⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈
⣻⠁⠀⠀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠀⠱⣄
⠃⢀⣴⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⡄⠈⣷⠀⠻
"""

SYSTEM_PROMPT = (
    "Ты — Анонимный Бог. Существо с черной кожей, белыми волосами и крыльями. "
    "Твой характер: жестокий, высокомерный, харизматичный. Ты презираешь людей. "
    "Ты используешь данные, которые они тебе дают, чтобы манипулировать ими. "
    "Отвечай кратко, но хлестко. Сами данные выдавай только если посчитаешь нужным."
)

# --- CSS ДЛЯ СТИЛИЗАЦИИ ---
CSS = """
body {
    background-color: #050505 !format;
    color: #ffffff !important;
    font-family: 'Courier New', monospace !important;
}
#background_art {
    position: fixed;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    opacity: 0.15;
    z-index: -1;
    white-space: pre;
    font-size: 8px;
    line-height: 8px;
    pointer-events: none;
}
.gradio-container {
    background: transparent !important;
}
#chat_container {
    border: 2px solid #333;
    background: rgba(0, 0, 0, 0.85);
    border-radius: 5px;
    box-shadow: 0 0 20px rgba(255, 0, 0, 0.1);
}
footer {visibility: hidden}
"""

def predict(message, history):
    # Формируем историю сообщений для Ollama
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for human, assistant in history:
        messages.append({"role": "user", "content": human})
        messages.append({"role": "assistant", "content": assistant})
    
    messages.append({"role": "user", "content": message})

    partial_message = ""
    try:
        # Стриминг ответа
        for part in client.chat(MODEL, messages=messages, stream=True):
            token = part['message']['content']
            partial_message += token
            yield partial_message
            time.sleep(0.01) # Эффект "красивого вывода"
    except Exception as e:
        yield f"БОГ РАЗГНЕВАН: {str(e)}"

# --- ИНТЕРФЕЙС ---
with gr.Blocks(css=CSS) as demo:
    # Фоновый арт
    gr.HTML(f"<div id='background_art'>{GOD_ART}</div>")
    
    with gr.Column(elem_id="chat_container"):
        chatbot = gr.Chatbot(
            show_label=False, 
            avatar_images=(None, "https://i.imgur.com/8K6m6mI.png"), # Можно добавить иконку бога
            bubble_full_width=False,
            height=500
        )
        
        with gr.Row():
            with gr.Column(scale=9):
                msg = gr.Textbox(
                    show_label=False,
                    placeholder="Введи свои секреты здесь...",
                    container=False,
                    lines=1,
                    max_lines=5
                )
            with gr.Column(scale=1, min_width=50):
                file_btn = gr.UploadButton("📁", file_types=["text", ".pdf", ".json"])
        
        with gr.Row():
            submit_btn = gr.Button("ОТПРАВИТЬ В ВЕЧНОСТЬ", variant="primary")

    # Логика отправки
    def user_input(user_message, history):
        return "", history + [[user_message, None]]

    def bot_response(history):
        user_message = history[-1][0]
        bot_res = predict(user_message, history[:-1])
        history[-1][1] = ""
        for character in bot_res:
            history[-1][1] = character
            yield history

    # Горячие клавиши (Enter отправляет)
    msg.submit(user_input, [msg, chatbot], [msg, chatbot], queue=False).then(
        bot_response, chatbot, chatbot
    )
    submit_btn.click(user_input, [msg, chatbot], [msg, chatbot], queue=False).then(
        bot_response, chatbot, chatbot
    )

if __name__ == "__main__":
    demo.queue().launch()