
import customtkinter as ctk
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
from datetime import datetime

from backend import preview_files, organize_files, CATEGORIES


# =============================================
# SORTIVA - OBSIDIAN EDITION
# =============================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

# Theme colors
BG = "#090909"
SIDEBAR = "#101010"
PANEL = "#141414"
INPUT = "#0C0C0C"
GOLD = "#F4C542"
GOLD_HOVER = "#FFD86B"
BORDER = "#514321"
WHITE = "#F5F5F5"
MUTED = "#929292"
GREEN = "#4ADE80"
RED = "#F87171"

FONT = "Segoe UI"

CATEGORY_COLORS = {
    "Images": "#F4C542",
    "Documents": "#60A5FA",
    "Videos": "#C084FC",
    "Audio": "#F472B6",
    "Archives": "#FB923C",
    "Code Files": "#4ADE80",
    "Others": "#94A3B8"
}


class Sortiva(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("SORTIVA | Obsidian Edition")
        self.geometry("1250x800")
        self.minsize(1050, 720)
        self.configure(fg_color=BG)

        self.folder_path = tk.StringVar()
        self.search_var = tk.StringVar()
        self.filter_var = tk.StringVar(value="All Categories")

        self.files = []
        self.previewed_folder = None
        self.current_status = "Ready"
        self.category_labels = {}

        self.build_interface()

        self.search_var.trace_add(
            "write", lambda *_: self.render_table()
        )

        self.bind("<Control-o>", lambda event: self.browse())
        self.bind("<F5>", lambda event: self.preview())

    # =============================================
    # BACKGROUND TEXTURE
    # =============================================

    def draw_texture(self, event=None):

        self.canvas.delete("texture")

        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()

        # Subtle diagonal metallic pattern
        for x in range(-h, w + h, 28):

            self.canvas.create_line(
                x, 0,
                x + h, h,
                fill="#252015",
                width=1,
                tags="texture"
            )

        # Secondary fine diagonal lines
        for x in range(-h, w + h, 9):

            self.canvas.create_line(
                x, 0,
                x + h, h,
                fill="#111111",
                width=1,
                tags="texture"
            )

        # Decorative geometric gold accents
        self.canvas.create_polygon(
            w - 350, 0,
            w, 0,
            w, 350,
            outline="#4B3B1B",
            fill="",
            width=1,
            tags="texture"
        )

        self.canvas.create_polygon(
            w - 220, 0,
            w, 0,
            w, 220,
            outline="#302716",
            fill="",
            width=2,
            tags="texture"
        )

        self.canvas.tag_lower("texture")

    # =============================================
    # REUSABLE UI COMPONENTS
    # =============================================

    def label(self, parent, text, size=14,
              color=WHITE, bold=False):

        return ctk.CTkLabel(
            parent,
            text=text,
            font=(FONT, size, "bold" if bold else "normal"),
            text_color=color
        )

    def panel(self, parent):

        return ctk.CTkFrame(
            parent,
            fg_color=PANEL,
            border_width=1,
            border_color=BORDER,
            corner_radius=12
        )

    def button(self, parent, text, command,
               primary=False, width=140):

        return ctk.CTkButton(
            parent,
            text=text,
            command=command,
            width=width,
            height=42,
            corner_radius=7,
            font=(FONT, 13, "bold"),
            fg_color=GOLD if primary else "#202020",
            hover_color=GOLD_HOVER if primary else "#303030",
            text_color=BG if primary else WHITE,
            border_width=0 if primary else 1,
            border_color=BORDER
        )

    # =============================================
    # MAIN LAYOUT
    # =============================================

    def build_interface(self):

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_sidebar()

        self.main = tk.Frame(
            self,
            bg=BG,
            highlightthickness=0
        )

        self.main.grid(
            row=0, column=1,
            sticky="nsew"
        )

        self.canvas = tk.Canvas(
            self.main,
            bg=BG,
            highlightthickness=0
        )

        self.canvas.place(
            x=0, y=0,
            relwidth=1,
            relheight=1
        )

        self.canvas.bind("<Configure>", self.draw_texture)

        self.create_header()
        self.create_folder_panel()
        self.create_dashboard()
        self.create_file_table()
        self.create_statusbar()

    # =============================================
    # SIDEBAR
    # =============================================

    def create_sidebar(self):

        sidebar = ctk.CTkFrame(
            self,
            width=220,
            corner_radius=0,
            fg_color=SIDEBAR,
            border_width=1,
            border_color=BORDER
        )

        sidebar.grid(row=0, column=0, sticky="ns")
        sidebar.grid_propagate(False)

        logo = ctk.CTkFrame(
            sidebar,
            fg_color=GOLD,
            corner_radius=12,
            width=52,
            height=52
        )

        logo.pack(anchor="w", padx=24, pady=(35, 10))
        logo.pack_propagate(False)

        self.label(
            logo, "S", 30, BG, True
        ).pack(expand=True)

        self.label(
            sidebar, "SORTIVA", 26, WHITE, True
        ).pack(anchor="w", padx=24)

        self.label(
            sidebar, "O B S I D I A N", 11, GOLD
        ).pack(anchor="w", padx=25)

        ctk.CTkFrame(
            sidebar,
            height=1,
            fg_color=BORDER
        ).pack(fill="x", padx=24, pady=25)

        self.label(
            sidebar, "WORKSPACE", 10, MUTED, True
        ).pack(anchor="w", padx=24, pady=(0, 10))

        navigation = [
            ("Dashboard", self.show_dashboard),
            ("Select Folder", self.browse),
            ("Preview Files", self.preview),
            ("Reset Workspace", self.reset)
        ]

        for index, (name, command) in enumerate(navigation):

            ctk.CTkButton(
                sidebar,
                text=name,
                command=command,
                anchor="w",
                height=44,
                corner_radius=7,
                font=(FONT, 13),
                fg_color="#282113" if index == 0 else "transparent",
                hover_color="#292419",
                text_color=GOLD if index == 0 else WHITE,
                border_width=1 if index == 0 else 0,
                border_color=BORDER
            ).pack(fill="x", padx=15, pady=5)

        bottom = self.panel(sidebar)
        bottom.pack(side="bottom", fill="x", padx=15, pady=20)

        self.label(
            bottom, "LOCAL PROCESSING", 11, GOLD, True
        ).pack(pady=(12, 3))

        self.label(
            bottom, "Your files stay on your PC.", 11, MUTED
        ).pack(padx=5, pady=(0, 12))

        self.label(
            sidebar, "SORTIVA  /  V1.0", 10, MUTED
        ).pack(side="bottom", pady=5)

    def show_dashboard(self):
        self.focus_set()

    # =============================================
    # HEADER
    # =============================================

    def create_header(self):

        header = ctk.CTkFrame(
            self.main,
            fg_color="transparent"
        )

        header.pack(fill="x", padx=28, pady=(20, 8))

        self.label(
            header,
            "F I L E   M A N A G E M E N T  /  0 1",
            11, GOLD, True
        ).pack(anchor="w")

        self.label(
            header,
            "Your digital space.",
            34, WHITE, True
        ).pack(anchor="w")

        self.label(
            header,
            "Transform clutter into clarity.",
            14, MUTED
        ).pack(anchor="w")

    # =============================================
    # FOLDER SELECTION
    # =============================================

    def create_folder_panel(self):

        panel = self.panel(self.main)
        panel.pack(fill="x", padx=28, pady=8)

        self.label(
            panel,
            "SOURCE DIRECTORY",
            11, GOLD, True
        ).pack(anchor="w", padx=18, pady=(12, 5))

        row = ctk.CTkFrame(panel, fg_color="transparent")
        row.pack(fill="x", padx=18, pady=(0, 15))

        self.folder_entry = ctk.CTkEntry(
            row,
            textvariable=self.folder_path,
            height=42,
            fg_color=INPUT,
            border_color=BORDER,
            text_color=WHITE,
            font=(FONT, 13),
            state="readonly"
        )

        self.folder_entry.pack(
            side="left", fill="x",
            expand=True, padx=(0, 10)
        )

        self.button(
            row, "Browse", self.browse,
            width=85
        ).pack(side="left", padx=4)

        self.button(
            row, "Preview", self.preview,
            width=85
        ).pack(side="left", padx=4)

        self.organize_button = self.button(
            row,
            "Organize",
            self.organize,
            primary=True,
            width=110
        )

        self.organize_button.pack(side="left", padx=(4, 0))
        self.organize_button.configure(state="disabled")

    # =============================================
    # ANALYTICS DASHBOARD
    # =============================================

    def create_dashboard(self):

        dashboard = ctk.CTkFrame(
            self.main,
            fg_color="transparent"
        )

        dashboard.pack(fill="x", padx=28, pady=8)

        categories = ["Total Files"] + list(CATEGORIES)

        for index, category in enumerate(categories):

            row = index // 4
            column = index % 4

            dashboard.grid_columnconfigure(column, weight=1)

            card = self.panel(dashboard)

            card.grid(
                row=row,
                column=column,
                sticky="nsew",
                padx=4,
                pady=4
            )

            color = CATEGORY_COLORS.get(category, GOLD)

            ctk.CTkFrame(
                card,
                fg_color=color,
                height=3,
                width=42,
                corner_radius=0
            ).pack(anchor="w", padx=14)

            self.label(
                card,
                category.upper(),
                10, MUTED, True
            ).pack(anchor="w", padx=14, pady=(6, 0))

            number = self.label(
                card, "00", 28, color, True
            )

            number.pack(anchor="w", padx=14, pady=(0, 5))

            self.category_labels[category] = number

    # =============================================
    # ADVANCED FILE TABLE
    # =============================================

    def create_file_table(self):

        panel = self.panel(self.main)

        panel.pack(
            fill="both",
            expand=True,
            padx=28,
            pady=8
        )

        toolbar = ctk.CTkFrame(
            panel, fg_color="transparent"
        )

        toolbar.pack(fill="x", padx=15, pady=12)

        self.label(
            toolbar, "File Activity", 18, WHITE, True
        ).pack(side="left")

        dropdown = ctk.CTkOptionMenu(
            toolbar,
            values=["All Categories"] + list(CATEGORIES),
            variable=self.filter_var,
            command=lambda _: self.render_table(),
            width=145,
            fg_color="#242424",
            button_color="#353025",
            button_hover_color="#514321",
            dropdown_fg_color=PANEL,
            dropdown_hover_color="#302819",
            font=(FONT, 12),
            text_color=WHITE
        )

        dropdown.pack(side="right")

        search = ctk.CTkEntry(
            toolbar,
            textvariable=self.search_var,
            width=190,
            height=32,
            placeholder_text="Search files...",
            fg_color=INPUT,
            border_color=BORDER,
            text_color=WHITE
        )

        search.pack(side="right", padx=10)

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Sortiva.Treeview",
            background="#111111",
            foreground=WHITE,
            fieldbackground="#111111",
            rowheight=34,
            borderwidth=0,
            font=(FONT, 11)
        )

        style.configure(
            "Sortiva.Treeview.Heading",
            background="#211D14",
            foreground=GOLD,
            relief="flat",
            font=(FONT, 10, "bold")
        )

        style.map(
            "Sortiva.Treeview",
            background=[("selected", "#3D3219")],
            foreground=[("selected", GOLD)]
        )

        style.map(
            "Sortiva.Treeview.Heading",
            background=[("active", "#302819")]
        )

        table_frame = ctk.CTkFrame(
            panel, fg_color="#111111"
        )

        table_frame.pack(
            fill="both", expand=True,
            padx=12, pady=(0, 12)
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=("name", "category", "extension", "status"),
            show="headings",
            style="Sortiva.Treeview"
        )

        columns = [
            ("name", "FILE NAME", 290),
            ("category", "CATEGORY", 140),
            ("extension", "TYPE", 80),
            ("status", "STATUS", 100)
        ]

        for key, title, width in columns:

            self.table.heading(key, text=title)

            self.table.column(
                key, width=width,
                minwidth=60,
                anchor="w"
            )

        scrollbar = ctk.CTkScrollbar(
            table_frame,
            command=self.table.yview,
            button_color="#554929",
            button_hover_color=GOLD
        )

        self.table.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side="right", fill="y")
        self.table.pack(side="left", fill="both", expand=True)

        self.table.tag_configure("even", background="#111111")
        self.table.tag_configure("odd", background="#191919")
        self.table.tag_configure("error", foreground=RED)

    # =============================================
    # STATUS BAR
    # =============================================

    def create_statusbar(self):

        footer = ctk.CTkFrame(
            self.main,
            fg_color="transparent"
        )

        footer.pack(fill="x", padx=28, pady=(4, 12))

        self.status = self.label(
            footer,
            "●  Ready to organize",
            12, GOLD
        )

        self.status.pack(side="left")

        self.clock = self.label(
            footer, "", 11, MUTED
        )

        self.clock.pack(side="right")

        self.update_clock()

    def update_clock(self):

        self.clock.configure(
            text=datetime.now().strftime("%d %b %Y  |  %I:%M %p")
        )

        self.after(1000, self.update_clock)

    # =============================================
    # APPLICATION LOGIC
    # =============================================

    def browse(self):

        folder = filedialog.askdirectory()

        if folder:

            self.folder_path.set(folder)
            self.clear_preview()

            self.status.configure(
                text="●  Folder selected. Click Preview.",
                text_color=GOLD
            )

    def update_dashboard(self, summary):

        for category, label in self.category_labels.items():

            if category == "Total Files":
                count = sum(summary.values())
            else:
                count = summary.get(category, 0)

            label.configure(text=f"{count:02d}")

    def render_table(self):

        self.table.delete(*self.table.get_children())

        query = self.search_var.get().lower()
        category_filter = self.filter_var.get()

        index = 0

        for file in self.files:

            name = file["name"]
            category = file["category"]

            if query not in name.lower():
                continue

            if (category_filter != "All Categories"
                    and category != category_filter):
                continue

            extension = Path(name).suffix.upper()

            tags = (
                "even" if index % 2 == 0 else "odd",
            )

            self.table.insert(
                "",
                "end",
                values=(
                    name,
                    category,
                    extension or "FILE",
                    self.current_status
                ),
                tags=tags
            )

            index += 1

    def clear_preview(self):

        self.files = []
        self.previewed_folder = None
        self.current_status = "Ready"

        self.search_var.set("")
        self.filter_var.set("All Categories")

        self.update_dashboard({})
        self.render_table()

        self.organize_button.configure(state="disabled")

    def preview(self):

        folder = self.folder_path.get()

        if not folder:

            messagebox.showwarning(
                "Sortiva", "Please select a folder first."
            )
            return

        try:

            self.clear_preview()

            self.files, summary = preview_files(folder)
            self.previewed_folder = folder

            self.update_dashboard(summary)
            self.render_table()

            if self.files:

                self.organize_button.configure(state="normal")

                self.status.configure(
                    text=f"●  {len(self.files)} files ready to organize",
                    text_color=GOLD
                )

            else:

                self.status.configure(
                    text="●  No files found in this folder.",
                    text_color=MUTED
                )

        except Exception as error:

            self.clear_preview()
            messagebox.showerror("Preview Error", str(error))

    def organize(self):

        folder = self.folder_path.get()

        if not folder or folder != self.previewed_folder:

            messagebox.showwarning(
                "Sortiva", "Preview your files first."
            )
            return

        try:

            # Ensure new files have not appeared since preview
            latest_files, _ = preview_files(folder)

            previous = {
                (f["name"], f["category"])
                for f in self.files
            }

            latest = {
                (f["name"], f["category"])
                for f in latest_files
            }

            if previous != latest:

                self.preview()

                messagebox.showwarning(
                    "Folder Changed",
                    "Folder contents changed. Review the new preview."
                )
                return

            confirmed = messagebox.askyesno(
                "Confirm Organization",
                f"Organize {len(self.files)} files?\n\n"
                "Files will be moved into category folders."
            )

            if not confirmed:
                return

            self.organize_button.configure(state="disabled")

            self.status.configure(
                text="●  Organizing files...",
                text_color=GOLD
            )

            self.update_idletasks()

            total, summary, errors = organize_files(folder)

            self.update_dashboard(summary)

            self.table.delete(*self.table.get_children())

            for category, count in summary.items():

                if count > 0:

                    self.table.insert(
                        "",
                        "end",
                        values=(
                            f"{count} files",
                            category,
                            "-",
                            "Organized"
                        )
                    )

            for error in errors:

                self.table.insert(
                    "",
                    "end",
                    values=(error, "-", "-", "Error"),
                    tags=("error",)
                )

            self.files = []
            self.previewed_folder = None

            self.status.configure(
                text=f"●  {total} files organized | {len(errors)} errors",
                text_color=GREEN if not errors else RED
            )

            if errors:

                messagebox.showwarning(
                    "Organization Complete",
                    f"{total} files organized.\n"
                    f"{len(errors)} errors occurred."
                )

            else:

                messagebox.showinfo(
                    "Organization Complete",
                    f"Successfully organized {total} files!"
                )

        except Exception as error:

            self.status.configure(
                text="●  Organization failed",
                text_color=RED
            )

            self.previewed_folder = None
            self.organize_button.configure(state="disabled")

            messagebox.showerror("Sortiva Error", str(error))

    def reset(self):

        self.folder_path.set("")
        self.clear_preview()

        self.status.configure(
            text="●  Workspace reset",
            text_color=GOLD
        )


if __name__ == "__main__":

    app = Sortiva()
    app.mainloop()
    