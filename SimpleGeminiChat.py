import tkinter as tk
import tkinter.font as tkFont
import google.generativeai as genai

API_KEY = "" # Use your own API
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.0-flash")
chat = model.start_chat()
row_index = 0

def send_text():
    global row_index
    chat_font = tkFont.Font(family="Arial", size=12)
    text = text_area.get("1.0", tk.END).strip()
    if not text:
        return

    response = chat.send_message(text)

    current_width = canvas.winfo_width()
    bubble_width = max(200, current_width // 2 - 40)

    my_msg = tk.Message(
        chat_frame,
        text=text,
        width=bubble_width,
        bg="lightblue",
        font=chat_font,
        padx=10, pady=5
    )
    my_msg.grid(row=row_index, column=1, sticky="e", padx=10, pady=2)
    row_index += 1

    other_msg = tk.Message(
        chat_frame,
        text=response.text,
        width=bubble_width,
        bg="lightgray",
        font=chat_font,
        padx=10, pady=5
    )
    other_msg.grid(row=row_index, column=0, sticky="w", padx=10, pady=2)
    row_index += 1

    text_area.delete("1.0", tk.END)

    canvas.update_idletasks()
    canvas.yview_moveto(1.0)


def _on_mouse_wheel(event):
    canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")


def resize_chat_frame(event):
    canvas.itemconfig("chat_frame", width=event.width)
    bubble_width = max(200, event.width // 2 - 40)
    for widget in chat_frame.winfo_children():
        if isinstance(widget, tk.Message):
            widget.configure(width=bubble_width)

window = tk.Tk()
window.title("Test Gemini Chat")

window.geometry("600x500")
window.minsize(600, 500)

chat_frame_container = tk.Frame(window)
chat_frame_container.pack(fill="both", expand=True)

canvas = tk.Canvas(chat_frame_container, bg="white")
scrollbar = tk.Scrollbar(chat_frame_container, orient="vertical", command=canvas.yview)
canvas.bind_all("<MouseWheel>", _on_mouse_wheel)
chat_frame = tk.Frame(canvas, bg="white")

chat_frame.columnconfigure(0, weight=1)
chat_frame.columnconfigure(1, weight=1)

chat_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

canvas.create_window((0, 0), window=chat_frame, anchor="nw", tags="chat_frame")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

canvas.bind("<Configure>", resize_chat_frame)

input_frame = tk.Frame(window)
input_frame.pack(fill="x", pady=5)

input_frame.columnconfigure(0, weight=1)
input_frame.columnconfigure(1, weight=0)

text_area = tk.Text(input_frame, height=3)
text_area.grid(row=0, column=0, sticky="we", padx=5, pady=5)

send_button = tk.Button(input_frame, text="Send", command=send_text)
send_button.grid(row=0, column=1, padx=5, pady=5)

window.mainloop()