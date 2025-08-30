import tkinter as tk
from tkinter import filedialog, messagebox, Text
from transformers import pipeline


summarizer = pipeline("summarization")

def summarize_text(text):
    return summarizer(text, max_length=240, min_length=220, do_sample=False)

def upload_file():
    file_path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt"), ("PDF Files", "*.pdf"), ("Word Files", "*.docx")])
    if file_path:
        with open(file_path, 'r') as file:
            text = file.read()
            summary = summarize_text(text)
            messagebox.showinfo("Summary", summary[0]['summary_text'])

# New function to summarize text from the Text widget
def summarize_input_text():
    input_text = text_input.get("1.0", tk.END)                                   # Get text from  Text widget
    if input_text.strip():                                                 # Check if there's any text
        summary = summarize_text(input_text)
        messagebox.showinfo("Summary", summary[0]['summary_text'])

# New function to clear the text input area
def clear_text():
    text_input.delete("1.0", tk.END)                                     # Clear Text widget

# GUI setup
root = tk.Tk()
root.title("AI-Powered Text Summarizer")
root.configure(bg='lightblue')                                           # Set background color

# Add  Text widget  user input

text_input = Text(root, height=20, width=100)
text_input.pack(pady=20)

# Add a button for summarizing text input
summarize_button = tk.Button(root, text="Summarize Text", command=summarize_input_text, bg='Light green')
summarize_button.pack(pady=20)

# Add a button for clearing the text input
clear_button = tk.Button(root, text="Clear", command=clear_text, bg='red')
clear_button.pack(pady=20)

# Add a button for uploading documents
upload_button = tk.Button(root, text="Upload Document", command=upload_file, bg='blue')
upload_button.pack(pady=20)

root.mainloop()
