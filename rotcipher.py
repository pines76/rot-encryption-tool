import tkinter as tk

BACKGROUND = "#1d1d1d"
FOREGROUND = "#b3b3b3"

FONT_MAIN = ("FreeMono", 12, "bold")
FONT_TITLE = ("FreeMono", 18, "bold")
FONT_BUTTON = ("FreeMono", 10, "bold")

def rot_cipher(text, shift):
    result = []
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            rotated = chr((ord(char) - base + shift) % 26 + base)
            result.append(rotated)
        else:
            result.append(char)
    return "".join(result)

def encrypt():
    shift = selected_shift.get()
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, rot_cipher(input_box.get("1.0", tk.END), shift))

def decrypt():
    shift = selected_shift.get()
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, rot_cipher(input_box.get("1.0", tk.END), -shift))


class CircularButton(tk.Canvas):
    def __init__(self, master, number, variable, command=None):
        super().__init__(master, width=40, height=40, bg=BACKGROUND, highlightthickness=0)
        self.number = number
        self.variable = variable
        self.command = command

        self.circle = self.create_oval(5, 5, 35, 35, fill="#2a2a2a", outline=FOREGROUND, width=2)
        self.text = self.create_text(20, 20, text=str(number), fill=FOREGROUND, font=FONT_BUTTON)

        self.bind("<Button-1>", self.clicked)

    def clicked(self, event):
        self.variable.set(self.number)
        if self.command:
            self.command()


root = tk.Tk()
root.title("ROT Cipher Tool")
root.configure(bg=BACKGROUND)

selected_shift = tk.IntVar(value=13)

title_label = tk.Label(root, text="ROT Cipher", font=FONT_TITLE, bg=BACKGROUND, fg=FOREGROUND)
title_label.pack(pady=10)

input_label = tk.Label(root, text="Input Message:", bg=BACKGROUND, fg=FOREGROUND, font=FONT_MAIN)
input_label.pack()

input_box = tk.Text(root, width=60, height=6, bg="#2a2a2a", fg=FOREGROUND, insertbackground=FOREGROUND, font=FONT_MAIN)
input_box.pack(pady=5)

rot_label = tk.Label(root, text="Rotation:", bg=BACKGROUND, fg=FOREGROUND, font=FONT_MAIN)
rot_label.pack(pady=5)

rot_frame = tk.Frame(root, bg=BACKGROUND)
rot_frame.pack()

buttons = []

def update_highlight():
    selected = selected_shift.get()
    for b in buttons:
        if b.number == selected:
            b.itemconfig(b.circle, outline="#ffffff", width=3)
        else:
            b.itemconfig(b.circle, outline=FOREGROUND, width=2)

for i in range(26):
    b = CircularButton(
        rot_frame,
        i,
        selected_shift,
        command=update_highlight
    )
    b.grid(row=i//13, column=i%13, padx=6, pady=6)
    buttons.append(b)

update_highlight()

decrypt_button = tk.Button(root, text="Decrypt", command=decrypt, bg="#303030", fg=FOREGROUND, font=FONT_MAIN)
decrypt_button.pack(pady=5)

encrypt_button = tk.Button(root, text="Encrypt", command=encrypt, bg="#303030", fg=FOREGROUND, font=FONT_MAIN)
encrypt_button.pack(pady=5)

output_label = tk.Label(root, text="Output:", bg=BACKGROUND, fg=FOREGROUND, font=FONT_MAIN)
output_label.pack()

output_box = tk.Text(root, width=60, height=6, bg="#2a2a2a", fg=FOREGROUND, insertbackground=FOREGROUND, font=FONT_MAIN)
output_box.pack(pady=5)

root.mainloop()
