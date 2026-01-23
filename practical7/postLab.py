import tkinter as tk
from tkinter import scrolledtext
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

# Load smaller dialogue-optimized model
model_name = "distilgpt2"  # Can replace with gpt2-medium or blenderbot
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

# Conversation history
history = ""

# Stop words (example)
stop_words = ["badword1", "badword2"]

# Generate response
def generate_response(user_input, temp=0.7):
    global history
    history += f"User: {user_input}\n"
    input_ids = tokenizer.encode(history, return_tensors="pt")
    output_ids = model.generate(
        input_ids, max_length=200, temperature=temp,
        no_repeat_ngram_size=2, pad_token_id=tokenizer.eos_token_id
    )
    response = tokenizer.decode(output_ids[0], skip_special_tokens=True)
    # Extract only new model output
    response = response[len(history):].strip()
    # Stop-word filtering
    for word in stop_words:
        response = response.replace(word, "***")
    history += f"Bot: {response}\n"
    return response

# Tkinter GUI
def send_message():
    user_input = entry.get()
    chat_area.insert(tk.END, f"You: {user_input}\n")
    response = generate_response(user_input, temp=0.7)
    chat_area.insert(tk.END, f"Bot: {response}\n")
    entry.delete(0, tk.END)

root = tk.Tk()
root.title("Transformer Chatbot")

chat_area = scrolledtext.ScrolledText(root, width=60, height=20)
chat_area.pack(padx=10, pady=10)

entry = tk.Entry(root, width=50)
entry.pack(side=tk.LEFT, padx=10)

send_btn = tk.Button(root, text="Send", command=send_message)
send_btn.pack(side=tk.RIGHT, padx=10)

root.mainloop()
