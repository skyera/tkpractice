"""Choose a text alignment with ttk.OptionMenu. Run python ttk_option_menu.py."""

import tkinter as tk
from tkinter import ttk

ALIGNMENTS = {"Left": "w", "Center": "center", "Right": "e"}


class AlignmentDemo(ttk.Frame):
    """Move the preview text when the user selects an alignment."""

    def __init__(self, parent: tk.Tk) -> None:
        super().__init__(parent, padding=16)
        self.columnconfigure(1, weight=1)
        self.rowconfigure(1, weight=1)

        ttk.Label(self, text="Text alignment").grid(row=0, column=0, padx=(0, 12))
        self.alignment = tk.StringVar(self)
        # The default sets the initial value. Include it in the choices as well.
        self.menu = ttk.OptionMenu(
            self, self.alignment, "Center", *ALIGNMENTS, command=self.align_text
        )
        self.menu.grid(row=0, column=1, sticky="ew")

        self.preview = ttk.Label(
            self, text="Sample text", width=32, padding=12, relief="sunken"
        )
        self.preview.grid(row=1, column=0, columnspan=2, sticky="nsew", pady=(12, 0))
        self.align_text(self.alignment.get())

    def align_text(self, choice: str) -> None:
        self.preview.configure(anchor=ALIGNMENTS[choice])


def main() -> None:
    root = tk.Tk()
    root.title("ttk.OptionMenu example")
    AlignmentDemo(root).pack(fill="both", expand=True)
    root.mainloop()


if __name__ == "__main__":
    main()
