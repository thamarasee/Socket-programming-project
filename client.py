import socket
import threading
import tkinter as tk
from tkinter import simpledialog, scrolledtext

SERVER_IP = "20.197.50.224"  # Your Azure VM IP
PORT = 5050

# ---------------- SOCKET SETUP ---------------- #
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect((SERVER_IP, PORT))

# ---------------- GUI SETUP ---------------- #
window = tk.Tk()
window.title("Smart Chat Client")
window.geometry("450x550")
window.resizable(False, False)

# Ask for username
username = simpledialog.askstring("Username", "Enter your username:", parent=window)
if not username:
    username = "Anonymous"

# Chat display box
chat_box = scrolledtext.ScrolledText(window, wrap=tk.WORD, font=("Calibri", 12))
chat_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
chat_box.config(state=tk.DISABLED)

# Input frame
input_frame = tk.Frame(window)
input_frame.pack(padx=10, pady=10, fill=tk.X)

msg_entry = tk.Entry(input_frame, font=("Calibri", 12))
msg_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))

def send_message():
    msg = msg_entry.get()
    if msg.strip() != "":
        full_msg = f"{username}: {msg}"
        try:
            sock.send(full_msg.encode())
            msg_entry.delete(0, tk.END)
        except:
            chat_box.config(state=tk.NORMAL)
            chat_box.insert(tk.END, "Failed to send message.\n")
            chat_box.yview(tk.END)
            chat_box.config(state=tk.DISABLED)

send_btn = tk.Button(input_frame, text="Send", width=10, command=send_message)
send_btn.pack(side=tk.RIGHT)

# ---------------- RECEIVE FUNCTION ---------------- #
def receive_messages():
    while True:
        try:
            msg = sock.recv(1024).decode()
            chat_box.config(state=tk.NORMAL)
            chat_box.insert(tk.END, msg + "\n")
            chat_box.yview(tk.END)
            chat_box.config(state=tk.DISABLED)
        except:
            break

thread = threading.Thread(target=receive_messages, daemon=True)
thread.start()

# Enter key sends message
window.bind("<Return>", lambda event: send_message())

# Start GUI
window.mainloop()
