import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import Text, Menu, filedialog, messagebox
import pyperclip

from translator import TranslatorEngine
from database import Database
from file_manager import FileManager


class TranslatorApp:

    def __init__(self):

        self.db = Database()
        self.translator = TranslatorEngine()
        self.file = FileManager()

        self.window = ttk.Window(themename="flatly")
        self.window.title("AI Language Translator Pro")
        self.window.geometry("1000x700")
        self.window.minsize(900, 650)

        self.languages = self.translator.get_languages()

        self.create_menu()
        self.create_widgets()

        self.window.mainloop()


    def create_menu(self):

        menubar = Menu(self.window)

        file_menu = Menu(menubar, tearoff=0)

        file_menu.add_command(label="Open Text", command=self.open_file)
        file_menu.add_command(label="Save Translation", command=self.save_file)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.window.quit)

        menubar.add_cascade(label="File", menu=file_menu)

        help_menu = Menu(menubar, tearoff=0)
        help_menu.add_command(label="About", command=self.about)

        menubar.add_cascade(label="Help", menu=help_menu)

        self.window.config(menu=menubar)

    def create_widgets(self):

        title = ttk.Label(
            self.window,
            text="🌐 AI Language Translator Pro",
            font=("Segoe UI", 22, "bold")
        )

        title.pack(pady=15)

        frame = ttk.Frame(self.window)
        frame.pack(pady=10)

        ttk.Label(frame, text="Source Language").grid(row=0, column=0)

        self.source = ttk.Combobox(
            frame,
            values=self.languages,
            width=30,
            state="readonly"
        )

        self.source.current(0)
        self.source.grid(row=1, column=0, padx=15)

        ttk.Label(frame, text="Target Language").grid(row=0, column=1)

        self.target = ttk.Combobox(
            frame,
            values=self.languages,
            width=30,
            state="readonly"
        )

        self.target.current(1)
        self.target.grid(row=1, column=1, padx=15)

        ttk.Button(
            frame,
            text="⇄ Swap",
            bootstyle="info",
            command=self.swap_languages
        ).grid(row=1, column=2)

        ttk.Label(
            self.window,
            text="Enter Text",
            font=("Segoe UI", 12, "bold")
        ).pack()

        self.input_box = Text(
            self.window,
            height=8,
            font=("Segoe UI", 11)
        )

        self.input_box.pack(fill="x", padx=20)

        self.input_box.bind("<KeyRelease>", self.update_counter)

        self.counter = ttk.Label(
            self.window,
            text="Words: 0 | Characters: 0"
        )

        self.counter.pack(pady=5)

        ttk.Button(
            self.window,
            text="Translate",
            bootstyle="success",
            command=self.translate
        ).pack(pady=10)

        ttk.Label(
            self.window,
            text="Translated Text",
            font=("Segoe UI", 12, "bold")
        ).pack()

        self.output_box = Text(
            self.window,
            height=8,
            font=("Segoe UI", 11)
        )

        self.output_box.pack(fill="x", padx=20)

        button_frame = ttk.Frame(self.window)
        button_frame.pack(pady=15)

        ttk.Button(
            button_frame,
            text="Copy",
            bootstyle="primary",
            command=self.copy_text
        ).grid(row=0, column=0, padx=10)

        ttk.Button(
            button_frame,
            text="Clear",
            bootstyle="warning",
            command=self.clear_text
        ).grid(row=0, column=1, padx=10)

        ttk.Button(
            button_frame,
            text="Save",
            bootstyle="success",
            command=self.save_file
        ).grid(row=0, column=2, padx=10)

        ttk.Button(
            button_frame,
            text="History",
            bootstyle="secondary",
            command=self.show_history
        ).grid(row=0, column=3, padx=10)

        self.status = ttk.Label(
            self.window,
            text="Ready",
            anchor="w"
        )

        self.status.pack(side="bottom", fill="x")

    def translate(self):

        text = self.input_box.get("1.0", "end").strip()

        if text == "":
            messagebox.showwarning("Warning", "Enter some text.")
            return

        src = self.source.get()
        dest = self.target.get()

        result = self.translator.translate(text, src, dest)

        self.output_box.delete("1.0", "end")
        self.output_box.insert("end", result)

        self.db.save(src, dest, text, result)

        self.status.config(text="Translation Completed")

    def copy_text(self):

        pyperclip.copy(self.output_box.get("1.0", "end"))

        messagebox.showinfo("Copied", "Copied Successfully")

    def clear_text(self):

        self.input_box.delete("1.0", "end")
        self.output_box.delete("1.0", "end")

    def swap_languages(self):

        a = self.source.get()
        b = self.target.get()

        self.source.set(b)
        self.target.set(a)

    def update_counter(self, event=None):

        text = self.input_box.get("1.0", "end")

        words = len(text.split())
        chars = len(text.strip())

        self.counter.config(
            text=f"Words: {words} | Characters: {chars}"
        )

    def open_file(self):

        text = self.file.open_text()

        if text:
            self.input_box.delete("1.0", "end")
            self.input_box.insert("end", text)

    def save_file(self):

        text = self.output_box.get("1.0", "end")

        self.file.save_text(text)

    def show_history(self):

        history_window = ttk.Toplevel(self.window)
        history_window.title("Translation History")
        history_window.geometry("900x500")

        frame = ttk.Frame(history_window)
        frame.pack(fill="both", expand=True, padx=10, pady=10)

        scrollbar = ttk.Scrollbar(frame)
        scrollbar.pack(side="right", fill="y")

        history_box = Text(
            frame,
            wrap="word",
            font=("Segoe UI", 11),
            yscrollcommand=scrollbar.set
        )

        history_box.pack(fill="both", expand=True)

        scrollbar.config(command=history_box.yview)

        history = self.db.fetch()

        history_box.insert("1.0", history)

        # Buttons
        button_frame = ttk.Frame(history_window)
        button_frame.pack(pady=10)

        ttk.Button(
            button_frame,
            text="Refresh",
            bootstyle="info",
            command=lambda: self.refresh_history(history_box)
        ).grid(row=0, column=0, padx=5)

        ttk.Button(
            button_frame,
            text="Delete All",
            bootstyle="danger",
            command=lambda: self.delete_history(history_box)
        ).grid(row=0, column=1, padx=5)

        ttk.Button(
            button_frame,
            text="Close",
            bootstyle="secondary",
            command=history_window.destroy
        ).grid(row=0, column=2, padx=5)

        history_box.config(state="disabled")

    def about(self):

        messagebox.showinfo(
            "About",
            "AI Language Translator Pro\n\nDeveloped by Faheem Dar"
        )

    def refresh_history(self, history_box):

        history_box.config(state="normal")
        history_box.delete("1.0", "end")
        history_box.insert("1.0", self.db.fetch())
        history_box.config(state="disabled")

    def delete_history(self, history_box):

        confirm = messagebox.askyesno(
            "Delete History",
            "Delete all translation history?"
        )

        if confirm:
            self.db.delete_all()

            history_box.config(state="normal")
            history_box.delete("1.0", "end")
            history_box.insert("1.0", "No translation history found.")
            history_box.config(state="disabled")
if __name__ == "__main__":
    TranslatorApp()