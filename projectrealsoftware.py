
import tkinter as tk
from tkinter import ttk
from tkinter import font, colorchooser, filedialog, messagebox, simpledialog
import os
import json


class VPad:

    def __init__(self, root):

        self.root = root
        self.root.title("VPad Text Editor")
        self.root.geometry("1000x650")
        self.root.minsize(600, 400)

        self.current_file = None
        self.modified = False

        self.toolbar_visible = True
        self.statusbar_visible = True

        self.themes = {
            "Light Default": ("#000000", "#ffffff"),
            "Light Plus": ("#474747", "#e0e0e0"),
            "Dark": ("#c4c4c4", "#2d2d2d"),
            "Red": ("#2d2d2d", "#ffe8e8"),
            "Monokai": ("#d3b774", "#474747"),
            "Night Blue": ("#ededed", "#18324b")
        }

        self.current_theme = "Light Default"

        self.create_menu()
        self.create_toolbar()
        self.create_editor()
        self.create_statusbar()
        self.bind_shortcuts()

        self.apply_theme("Light Default")

        self.root.protocol("WM_DELETE_WINDOW", self.exit_app)

        self.update_title()
        self.update_status()

    # ==========================================
    # MENU BAR
    # ==========================================

    def create_menu(self):

        self.main_menu = tk.Menu(self.root)

        # FILE MENU

        file_menu = tk.Menu(self.main_menu, tearoff=False)

        file_menu.add_command(
            label="New",
            accelerator="Ctrl+N",
            command=self.new_file
        )

        file_menu.add_command(
            label="Open",
            accelerator="Ctrl+O",
            command=self.open_file
        )

        file_menu.add_command(
            label="Save",
            accelerator="Ctrl+S",
            command=self.save_file
        )

        file_menu.add_command(
            label="Save As",
            accelerator="Ctrl+Shift+S",
            command=self.save_as
        )

        file_menu.add_separator()

        file_menu.add_command(
            label="Exit",
            accelerator="Ctrl+Q",
            command=self.exit_app
        )

        self.main_menu.add_cascade(
            label="File",
            menu=file_menu
        )

        # EDIT MENU

        edit_menu = tk.Menu(self.main_menu, tearoff=False)

        edit_menu.add_command(
            label="Undo",
            accelerator="Ctrl+Z",
            command=self.undo
        )

        edit_menu.add_command(
            label="Redo",
            accelerator="Ctrl+Y",
            command=self.redo
        )

        edit_menu.add_separator()

        edit_menu.add_command(
            label="Copy",
            accelerator="Ctrl+C",
            command=self.copy
        )

        edit_menu.add_command(
            label="Paste",
            accelerator="Ctrl+V",
            command=self.paste
        )

        edit_menu.add_command(
            label="Cut",
            accelerator="Ctrl+X",
            command=self.cut
        )

        edit_menu.add_command(
            label="Select All",
            accelerator="Ctrl+A",
            command=self.select_all
        )

        edit_menu.add_command(
            label="Clear All",
            accelerator="Ctrl+Alt+X",
            command=self.clear_all
        )

        edit_menu.add_separator()

        edit_menu.add_command(
            label="Find",
            accelerator="Ctrl+F",
            command=self.find_text
        )

        edit_menu.add_command(
            label="Replace",
            accelerator="Ctrl+H",
            command=self.replace_text
        )

        self.main_menu.add_cascade(
            label="Edit",
            menu=edit_menu
        )

        # VIEW MENU

        view_menu = tk.Menu(self.main_menu, tearoff=False)

        self.show_toolbar = tk.BooleanVar(value=True)
        self.show_statusbar = tk.BooleanVar(value=True)

        view_menu.add_checkbutton(
            label="Tool Bar",
            variable=self.show_toolbar,
            command=self.toggle_toolbar
        )

        view_menu.add_checkbutton(
            label="Status Bar",
            variable=self.show_statusbar,
            command=self.toggle_statusbar
        )

        self.main_menu.add_cascade(
            label="View",
            menu=view_menu
        )

        # COLOR THEME MENU

        self.theme_choice = tk.StringVar(
            value="Light Default"
        )

        theme_menu = tk.Menu(
            self.main_menu,
            tearoff=False
        )

        for theme in self.themes:

            theme_menu.add_radiobutton(
                label=theme,
                variable=self.theme_choice,
                value=theme,
                command=lambda t=theme: self.apply_theme(t)
            )

        theme_menu.add_separator()

        theme_menu.add_command(
            label="Custom Background",
            command=self.custom_background
        )

        theme_menu.add_command(
            label="Custom Text Color",
            command=self.custom_text_color
        )

        self.main_menu.add_cascade(
            label="Color Theme",
            menu=theme_menu
        )

        # FORMAT MENU

        format_menu = tk.Menu(
            self.main_menu,
            tearoff=False
        )

        format_menu.add_command(
            label="Bold",
            accelerator="Ctrl+B",
            command=self.bold
        )

        format_menu.add_command(
            label="Italic",
            accelerator="Ctrl+I",
            command=self.italic
        )

        format_menu.add_command(
            label="Underline",
            accelerator="Ctrl+U",
            command=self.underline
        )

        format_menu.add_separator()

        format_menu.add_command(
            label="Font Size",
            command=self.change_font_size
        )

        format_menu.add_command(
            label="Font Color",
            command=self.custom_text_color
        )

        format_menu.add_command(
            label="Text Highlight",
            command=self.highlight
        )

        format_menu.add_separator()

        format_menu.add_command(
            label="Align Left",
            command=lambda: self.align("left")
        )

        format_menu.add_command(
            label="Align Center",
            command=lambda: self.align("center")
        )

        format_menu.add_command(
            label="Align Right",
            command=lambda: self.align("right")
        )

        self.main_menu.add_cascade(
            label="Format",
            menu=format_menu
        )

        # HELP MENU

        help_menu = tk.Menu(
            self.main_menu,
            tearoff=False
        )

        help_menu.add_command(
            label="About VPad",
            command=self.about
        )

        self.main_menu.add_cascade(
            label="Help",
            menu=help_menu
        )

        self.root.config(menu=self.main_menu)

    # ==========================================
    # TOOLBAR
    # ==========================================

    def create_toolbar(self):

        self.toolbar = ttk.Frame(
            self.root,
            padding=5
        )

        self.toolbar.pack(
            side=tk.TOP,
            fill=tk.X
        )

        ttk.Button(
            self.toolbar,
            text="New",
            command=self.new_file
        ).pack(side=tk.LEFT, padx=2)

        ttk.Button(
            self.toolbar,
            text="Open",
            command=self.open_file
        ).pack(side=tk.LEFT, padx=2)

        ttk.Button(
            self.toolbar,
            text="Save",
            command=self.save_file
        ).pack(side=tk.LEFT, padx=2)

        ttk.Separator(
            self.toolbar,
            orient=tk.VERTICAL
        ).pack(side=tk.LEFT, padx=5, fill=tk.Y)

        # FONT FAMILY

        self.font_family = tk.StringVar(
            value="Arial"
        )

        font_list = sorted(set(font.families(self.root)))

        font_box = ttk.Combobox(
            self.toolbar,
            textvariable=self.font_family,
            values=font_list,
            width=17,
            state="readonly"
        )

        font_box.pack(side=tk.LEFT, padx=3)

        font_box.bind(
            "<<ComboboxSelected>>",
            self.change_font_family
        )

        # FONT SIZE

        self.font_size = tk.StringVar(value="14")

        size_box = ttk.Combobox(
            self.toolbar,
            textvariable=self.font_size,
            values=[8, 9, 10, 11, 12, 14, 16, 18, 20, 24, 28, 32, 36, 48, 72],
            width=5
        )

        size_box.pack(side=tk.LEFT, padx=3)

        size_box.bind(
            "<<ComboboxSelected>>",
            self.change_font_size
        )

        size_box.bind(
            "<Return>",
            self.change_font_size
        )

        # FORMATTING BUTTONS

        ttk.Button(
            self.toolbar,
            text="B",
            width=3,
            command=self.bold
        ).pack(side=tk.LEFT, padx=2)

        ttk.Button(
            self.toolbar,
            text="I",
            width=3,
            command=self.italic
        ).pack(side=tk.LEFT, padx=2)

        ttk.Button(
            self.toolbar,
            text="U",
            width=3,
            command=self.underline
        ).pack(side=tk.LEFT, padx=2)

        ttk.Button(
            self.toolbar,
            text="Text Color",
            command=self.custom_text_color
        ).pack(side=tk.LEFT, padx=3)

        ttk.Button(
            self.toolbar,
            text="Highlight",
            command=self.highlight
        ).pack(side=tk.LEFT, padx=3)

        ttk.Button(
            self.toolbar,
            text="Left",
            command=lambda: self.align("left")
        ).pack(side=tk.LEFT, padx=2)

        ttk.Button(
            self.toolbar,
            text="Center",
            command=lambda: self.align("center")
        ).pack(side=tk.LEFT, padx=2)

        ttk.Button(
            self.toolbar,
            text="Right",
            command=lambda: self.align("right")
        ).pack(side=tk.LEFT, padx=2)

    # ==========================================
    # TEXT EDITOR
    # ==========================================

    def create_editor(self):

        self.editor_frame = ttk.Frame(self.root)

        self.editor_frame.pack(
            fill=tk.BOTH,
            expand=True
        )

        self.text = tk.Text(
            self.editor_frame,
            wrap=tk.WORD,
            undo=True,
            maxundo=-1,
            font=("Arial", 14),
            padx=10,
            pady=10,
            borderwidth=0
        )

        self.scrollbar = ttk.Scrollbar(
            self.editor_frame,
            orient=tk.VERTICAL,
            command=self.text.yview
        )

        self.text.configure(
            yscrollcommand=self.scrollbar.set
        )

        self.text.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True
        )

        self.scrollbar.pack(
            side=tk.RIGHT,
            fill=tk.Y
        )

        self.text.tag_configure(
            "bold",
            font=("Arial", 14, "bold")
        )

        self.text.tag_configure(
            "italic",
            font=("Arial", 14, "italic")
        )

        self.text.tag_configure(
            "underline",
            underline=True
        )

        self.text.tag_configure(
            "center",
            justify=tk.CENTER
        )

        self.text.tag_configure(
            "right",
            justify=tk.RIGHT
        )

        self.text.tag_configure(
            "left",
            justify=tk.LEFT
        )

        self.text.tag_configure(
            "search",
            background="yellow",
            foreground="black"
        )

        self.text.bind(
            "<<Modified>>",
            self.on_modified
        )

        self.text.bind(
            "<KeyRelease>",
            lambda e: self.update_status()
        )

        self.text.bind(
            "<ButtonRelease-1>",
            lambda e: self.update_status()
        )

    # ==========================================
    # STATUS BAR
    # ==========================================

    def create_statusbar(self):

        self.statusbar = ttk.Frame(
            self.root,
            relief=tk.SUNKEN
        )

        self.statusbar.pack(
            side=tk.BOTTOM,
            fill=tk.X
        )

        self.status_label = ttk.Label(
            self.statusbar,
            text="Ready"
        )

        self.status_label.pack(
            side=tk.LEFT,
            padx=5,
            pady=3
        )

        ttk.Label(
            self.statusbar,
            text="UTF-8"
        ).pack(
            side=tk.RIGHT,
            padx=5
        )

    def update_status(self):

        if not hasattr(self, "status_label"):
            return

        index = self.text.index(tk.INSERT)

        line, column = index.split(".")

        words = len(
            self.text.get("1.0", "end-1c").split()
        )

        self.status_label.config(
            text=f"Line {line} | Column {int(column)+1} | Words: {words}"
        )

    # ==========================================
    # FILE OPERATIONS
    # ==========================================

    def on_modified(self, event=None):

        if self.text.edit_modified():

            self.modified = True

            self.update_title()

            self.text.edit_modified(False)

    def update_title(self):

        filename = (
            os.path.basename(self.current_file)
            if self.current_file else "Untitled"
        )

        marker = "*" if self.modified else ""

        self.root.title(
            f"{filename}{marker} - VPad Text Editor"
        )

    def ask_save(self):

        if not self.modified:
            return True

        answer = messagebox.askyesnocancel(
            "Unsaved Changes",
            "Do you want to save your changes?"
        )

        if answer is None:
            return False

        if answer:
            return self.save_file()

        return True

    def new_file(self):

        if not self.ask_save():
            return

        self.text.delete("1.0", tk.END)

        self.current_file = None
        self.modified = False

        self.text.edit_reset()
        self.text.edit_modified(False)

        self.update_title()
        self.update_status()

    def open_file(self):

        if not self.ask_save():
            return

        path = filedialog.askopenfilename(
            filetypes=[
                ("VPad Files", "*.vpad"),
                ("Text Files", "*.txt"),
                ("All Files", "*.*")
            ]
        )

        if not path:
            return

        try:

            if path.lower().endswith(".vpad"):

                with open(path, "r", encoding="utf-8") as f:
                    document = json.load(f)

                if document.get("format") != "vpad":
                    raise ValueError("Invalid VPad file")

                self.text.delete("1.0", tk.END)
                self.text.insert("1.0", document["text"])

                for tag, config in document.get("tag_configs", {}).items():
                    self.text.tag_configure(tag, **config)

                for item in document.get("tags", []):
                    tag = item["tag"]
                    if tag not in ("sel", "search"):
                        self.text.tag_add(
                            tag,
                            item["start"],
                            item["end"]
                        )

            else:

                with open(path, "r", encoding="utf-8-sig") as f:
                    content = f.read()

                self.text.delete("1.0", tk.END)
                self.text.insert("1.0", content)

            self.current_file = path
            self.modified = False

            self.text.edit_reset()
            self.text.edit_modified(False)

            self.update_title()
            self.update_status()

        except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError, tk.TclError) as e:

            messagebox.showerror(
                "Open Error",
                str(e)
            )

    def save_file(self):

        if self.current_file is None:
            return self.save_as()

        return self.write_file(self.current_file)

    def save_as(self):

        path = filedialog.asksaveasfilename(
            defaultextension=".vpad",
            filetypes=[
                ("VPad Files", "*.vpad"),
                ("Text Files", "*.txt"),
                ("All Files", "*.*")
            ]
        )

        if not path:
            return False

        if self.write_file(path):

            self.current_file = path
            self.update_title()

            return True

        return False

    def write_file(self, path):

        try:

            if path.lower().endswith(".vpad"):

                content = self.text.get("1.0", "end-1c")

                tags = []
                configs = {}

                for tag in self.text.tag_names():

                    if tag in ("sel", "search"):
                        continue

                    config = {}

                    for option in (
                        "foreground", "background",
                        "underline", "justify", "font"
                    ):

                        value = self.text.tag_cget(tag, option)

                        if value:
                            config[option] = str(value)

                    if config:
                        configs[tag] = config

                    ranges = self.text.tag_ranges(tag)

                    for i in range(0, len(ranges), 2):

                        tags.append({
                            "tag": tag,
                            "start": str(ranges[i]),
                            "end": str(ranges[i+1])
                        })

                document = {
                    "format": "vpad",
                    "version": 1,
                    "text": content,
                    "tag_configs": configs,
                    "tags": tags
                }

                with open(path, "w", encoding="utf-8") as f:
                    json.dump(
                        document,
                        f,
                        indent=4,
                        ensure_ascii=False
                    )

            else:

                with open(path, "w", encoding="utf-8") as f:

                    f.write(
                        self.text.get("1.0", "end-1c")
                    )

            self.modified = False
            self.text.edit_modified(False)

            self.update_title()

            messagebox.showinfo(
                "Saved",
                "File saved successfully!"
            )

            return True

        except (OSError, TypeError, ValueError, tk.TclError) as e:

            messagebox.showerror(
                "Save Error",
                str(e)
            )

            return False

    def exit_app(self):

        if self.ask_save():
            self.root.destroy()

    # ==========================================
    # EDIT OPERATIONS
    # ==========================================

    def copy(self):
        self.text.event_generate("<<Copy>>")

    def paste(self):
        self.text.event_generate("<<Paste>>")

    def cut(self):
        self.text.event_generate("<<Cut>>")

    def select_all(self):

        self.text.tag_add(
            tk.SEL,
            "1.0",
            "end-1c"
        )

        self.text.mark_set(
            tk.INSERT,
            "1.0"
        )

        self.text.see(tk.INSERT)

        return "break"

    def clear_all(self):

        if messagebox.askyesno(
            "Clear All",
            "Are you sure you want to delete all text?"
        ):

            self.text.delete(
                "1.0",
                tk.END
            )

    def undo(self):

        try:
            self.text.edit_undo()
        except tk.TclError:
            pass

    def redo(self):

        try:
            self.text.edit_redo()
        except tk.TclError:
            pass

    # ==========================================
    # TEXT FORMATTING
    # ==========================================

    def toggle_tag(self, tag):

        try:

            start = self.text.index(tk.SEL_FIRST)
            end = self.text.index(tk.SEL_LAST)

        except tk.TclError:

            messagebox.showwarning(
                "Select Text",
                "Please select text first."
            )

            return

        if tag in self.text.tag_names(start):

            self.text.tag_remove(
                tag,
                start,
                end
            )

        else:

            self.text.tag_add(
                tag,
                start,
                end
            )

    def bold(self):
        self.toggle_tag("bold")

    def italic(self):
        self.toggle_tag("italic")

    def underline(self):
        self.toggle_tag("underline")

    def change_font_size(self, event=None):

        try:

            size = int(self.font_size.get())

            if size < 6 or size > 200:
                raise ValueError

        except ValueError:

            messagebox.showwarning(
                "Font Size",
                "Enter a size between 6 and 200."
            )

            return

        self.apply_font_property("size", size)

    def change_font_family(self, event=None):

        self.apply_font_property(
            "family",
            self.font_family.get()
        )

    def apply_font_property(self, option, value):

        try:

            start = self.text.index(tk.SEL_FIRST)
            end = self.text.index(tk.SEL_LAST)

        except tk.TclError:

            messagebox.showwarning(
                "Select Text",
                "Select text before changing its font."
            )

            return

        tag = f"font_{option}_{value}"

        if option == "size":

            self.text.tag_configure(
                tag,
                font=(self.font_family.get(), value)
            )

        else:

            self.text.tag_configure(
                tag,
                font=(value, 14)
            )

        self.text.tag_add(
            tag,
            start,
            end
        )

    def change_font_size_dialog(self):

        size = simpledialog.askinteger(
            "Font Size",
            "Enter font size:",
            minvalue=6,
            maxvalue=200
        )

        if size:
            self.font_size.set(str(size))
            self.change_font_size()

    def custom_text_color(self):

        color = colorchooser.askcolor(
            title="Choose Text Color"
        )[1]

        if not color:
            return

        try:

            start = self.text.index(tk.SEL_FIRST)
            end = self.text.index(tk.SEL_LAST)

        except tk.TclError:

            messagebox.showwarning(
                "Select Text",
                "Select text first."
            )

            return

        tag = "color_" + color.replace("#", "")

        self.text.tag_configure(
            tag,
            foreground=color
        )

        self.text.tag_add(
            tag,
            start,
            end
        )

    def highlight(self):

        color = colorchooser.askcolor(
            title="Choose Highlight Color"
        )[1]

        if not color:
            return

        try:

            start = self.text.index(tk.SEL_FIRST)
            end = self.text.index(tk.SEL_LAST)

        except tk.TclError:

            messagebox.showwarning(
                "Select Text",
                "Select text first."
            )

            return

        tag = "highlight_" + color.replace("#", "")

        self.text.tag_configure(
            tag,
            background=color
        )

        self.text.tag_add(
            tag,
            start,
            end
        )

    def align(self, alignment):

        try:

            start = self.text.index(tk.SEL_FIRST)
            end = self.text.index(tk.SEL_LAST)

            start = self.text.index(start + " linestart")
            end = self.text.index(end + " lineend")

        except tk.TclError:

            start = self.text.index(tk.INSERT + " linestart")
            end = self.text.index(tk.INSERT + " lineend")

        for tag in ("left", "center", "right"):

            self.text.tag_remove(
                tag,
                start,
                end
            )

        self.text.tag_add(
            alignment,
            start,
            end
        )

    # ==========================================
    # FIND TEXT
    # ==========================================

    def find_text(self):

        query = simpledialog.askstring(
            "Find",
            "Enter text to find:"
        )

        if not query:
            return

        self.text.tag_remove(
            "search",
            "1.0",
            tk.END
        )

        start = "1.0"
        count = 0

        while True:

            found = self.text.search(
                query,
                start,
                stopindex=tk.END,
                nocase=True
            )

            if not found:
                break

            end = f"{found}+{len(query)}c"

            self.text.tag_add(
                "search",
                found,
                end
            )

            start = end
            count += 1

        if count:

            first = self.text.tag_ranges("search")[0]

            self.text.mark_set(
                tk.INSERT,
                first
            )

            self.text.see(first)

            messagebox.showinfo(
                "Find",
                f"{count} match(es) found."
            )

        else:

            messagebox.showinfo(
                "Find",
                "Text not found."
            )

    # ==========================================
    # REPLACE TEXT
    # ==========================================

    def replace_text(self):

        dialog = tk.Toplevel(self.root)

        dialog.title("Find and Replace")
        dialog.geometry("380x180")
        dialog.resizable(False, False)

        frame = ttk.Frame(
            dialog,
            padding=15
        )

        frame.pack(fill=tk.BOTH, expand=True)

        find_var = tk.StringVar()
        replace_var = tk.StringVar()

        ttk.Label(
            frame,
            text="Find:"
        ).grid(row=0, column=0, pady=5)

        ttk.Entry(
            frame,
            textvariable=find_var,
            width=30
        ).grid(row=0, column=1, pady=5)

        ttk.Label(
            frame,
            text="Replace with:"
        ).grid(row=1, column=0, pady=5)

        ttk.Entry(
            frame,
            textvariable=replace_var,
            width=30
        ).grid(row=1, column=1, pady=5)

        def replace_all():

            query = find_var.get()

            if not query:
                return

            replacement = replace_var.get()

            start = "1.0"
            count = 0

            while True:

                found = self.text.search(
                    query,
                    start,
                    stopindex=tk.END,
                    nocase=True
                )

                if not found:
                    break

                end = f"{found}+{len(query)}c"

                self.text.delete(found, end)

                self.text.insert(
                    found,
                    replacement
                )

                start = f"{found}+{max(1, len(replacement))}c"

                count += 1

            messagebox.showinfo(
                "Replace",
                f"{count} occurrence(s) replaced."
            )

        ttk.Button(
            frame,
            text="Replace All",
            command=replace_all
        ).grid(
            row=2,
            column=1,
            pady=15
        )

    # ==========================================
    # COLOR THEMES
    # ==========================================

    def apply_theme(self, theme_name):

        self.current_theme = theme_name

        self.theme_choice.set(theme_name)

        fg, bg = self.themes[theme_name]

        self.text.configure(
            foreground=fg,
            background=bg,
            insertbackground=fg,
            selectbackground="#6495ed"
        )

        self.root.configure(
            background=bg
        )

    def custom_background(self):

        color = colorchooser.askcolor(
            title="Choose Background"
        )[1]

        if color:
            self.text.configure(bg=color)

    # ==========================================
    # VIEW OPTIONS
    # ==========================================

    def toggle_toolbar(self):

        if self.show_toolbar.get():

            self.toolbar.pack(
                side=tk.TOP,
                fill=tk.X,
                before=self.editor_frame
            )

        else:

            self.toolbar.pack_forget()

    def toggle_statusbar(self):

        if self.show_statusbar.get():

            self.statusbar.pack(
                side=tk.BOTTOM,
                fill=tk.X
            )

        else:

            self.statusbar.pack_forget()

    # ==========================================
    # KEYBOARD SHORTCUTS
    # ==========================================

    def bind_shortcuts(self):

        shortcuts = {
            "<Control-n>": self.new_file,
            "<Control-o>": self.open_file,
            "<Control-s>": self.save_file,
            "<Control-Shift-S>": self.save_as,
            "<Control-q>": self.exit_app,
            "<Control-c>": self.copy,
            "<Control-v>": self.paste,
            "<Control-x>": self.cut,
            "<Control-a>": self.select_all,
            "<Control-z>": self.undo,
            "<Control-y>": self.redo,
            "<Control-b>": self.bold,
            "<Control-i>": self.italic,
            "<Control-u>": self.underline,
            "<Control-f>": self.find_text,
            "<Control-h>": self.replace_text,
            "<Control-Alt-x>": self.clear_all
        }

        for key, function in shortcuts.items():

            self.root.bind(
                key,
                lambda event, f=function: self.run_shortcut(f)
            )

    def run_shortcut(self, function):

        function()

        return "break"

    # ==========================================
    # ABOUT
    # ==========================================

    def about(self):

        messagebox.showinfo(
            "About VPad",
            "VPad Text Editor\n\n"
            "Version 1.0\n\n"
            "Developed using Python and Tkinter.\n\n"
            "Cross-platform Desktop Application."
        )


# ==============================================
# MAIN APPLICATION
# ==============================================

if __name__ == "__main__":

    main_application = tk.Tk()

    app = VPad(main_application)

    main_application.mainloop()
