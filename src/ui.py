import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from tkinterdnd2 import DND_FILES
from PIL import Image, ImageTk
from pathlib import Path
import threading


class VectorizerUI:

    def __init__(self, root, engine):
        self.root = root
        self.engine = engine
        self.files = []
        self.preview_img = None
        self.original_img = None
        self.zoom_factor = 1.0

        self._setup_theme()
        self._build_ui()

    # ================= THEME =================
    def _setup_theme(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(".", background="#1e1e1e",
                        foreground="white",
                        fieldbackground="#2a2a2a")

        style.configure("Treeview",
                        background="#2a2a2a",
                        foreground="white",
                        fieldbackground="#2a2a2a")

        self.root.configure(bg="#1e1e1e")

    # ================= UI =================
    def _build_ui(self):

        self.root.rowconfigure(0, weight=1)
        self.root.columnconfigure(0, weight=1)

        main = ttk.Frame(self.root)
        main.grid(row=0, column=0, sticky="nsew")

        main.rowconfigure(1, weight=1)
        main.columnconfigure(0, weight=1)

        ttk.Label(main, text="Vectorizador PRO",
                  font=("Segoe UI", 16, "bold")).grid(
            row=0, column=0, sticky="w", padx=15, pady=10)

        paned = ttk.PanedWindow(main, orient="horizontal")
        paned.grid(row=1, column=0, sticky="nsew", padx=15)

        # ===== LEFT PANEL =====
        left = ttk.Frame(paned)
        left.rowconfigure(1, weight=1)
        left.columnconfigure(0, weight=1)

        ttk.Label(left, text="Archivos").grid(row=0, column=0, sticky="w")

        columns = ("archivo", "estado")
        self.tree = ttk.Treeview(left, columns=columns, show="headings")
        self.tree.heading("archivo", text="Archivo")
        self.tree.heading("estado", text="Estado")
        self.tree.grid(row=1, column=0, sticky="nsew")

        paned.add(left, weight=1)

        # ===== RIGHT PANEL =====
        right = ttk.Frame(paned)
        right.rowconfigure(1, weight=1)
        right.columnconfigure(0, weight=1)

        ttk.Label(right, text="Vista previa").grid(row=0, column=0, sticky="w")

        # Canvas
        self.canvas = tk.Canvas(right, bg="#3a3a3a")
        self.canvas.grid(row=1, column=0, sticky="nsew")

        # Scrollbars
        scroll_y = ttk.Scrollbar(right, orient="vertical",
                                  command=self.canvas.yview)
        scroll_y.grid(row=1, column=1, sticky="ns")

        scroll_x = ttk.Scrollbar(right, orient="horizontal",
                                  command=self.canvas.xview)
        scroll_x.grid(row=2, column=0, sticky="ew")

        self.canvas.configure(
            yscrollcommand=scroll_y.set,
            xscrollcommand=scroll_x.set
        )

        # Zoom slider
        self.zoom_slider = ttk.Scale(
            right,
            from_=0.2,
            to=3.0,
            orient="horizontal",
            command=self._slider_zoom
        )
        self.zoom_slider.set(1.0)
        self.zoom_slider.grid(row=3, column=0, sticky="ew", pady=5)

        paned.add(right, weight=3)

        # Drag & Drop
        self.root.drop_target_register(DND_FILES)
        self.root.dnd_bind("<<Drop>>", self._drop)

        # Progress
        self.progress = ttk.Progressbar(main)
        self.progress.grid(row=2, column=0, sticky="ew", padx=15, pady=10)

        # Buttons
        btn_frame = ttk.Frame(main)
        btn_frame.grid(row=3, column=0, pady=10)

        ttk.Button(btn_frame, text="Agregar",
                   command=self._add_files).grid(row=0, column=0, padx=5)
        ttk.Button(btn_frame, text="Vectorizar",
                   command=self._start_vectorization).grid(row=0, column=1, padx=5)
        ttk.Button(btn_frame, text="Cancelar",
                   command=self.engine.cancel).grid(row=0, column=2, padx=5)
        ttk.Button(btn_frame, text="Limpiar",
                   command=self._clear).grid(row=0, column=3, padx=5)

        # Mouse zoom
        self.canvas.bind("<MouseWheel>", self._mouse_zoom)

    # ================= FILE HANDLING =================
    def _add_files(self):
        files = filedialog.askopenfilenames()
        for f in files:
            self._add_file(f)

    def _drop(self, event):
        files = self.root.tk.splitlist(event.data)
        for f in files:
            self._add_file(f)

    def _add_file(self, filepath):
        path = Path(filepath)
        if not path.exists():
            return

        if filepath not in self.files:
            self.files.append(filepath)
            self.tree.insert("", "end", iid=filepath,
                             values=(path.name, "Pendiente"))
            self._show_preview(filepath)

    def _clear(self):
        self.files.clear()
        for item in self.tree.get_children():
            self.tree.delete(item)

        self.canvas.delete("all")
        self.progress["value"] = 0

    # ================= PREVIEW =================
    def _show_preview(self, filepath):
        try:
            self.original_img = Image.open(filepath)
            self.zoom_factor = 1.0
            self.zoom_slider.set(1.0)
            self._render_preview()
        except Exception:
            self.canvas.delete("all")

    def _render_preview(self):
        if not self.original_img:
            return

        w, h = self.original_img.size
        new_size = (int(w * self.zoom_factor),
                    int(h * self.zoom_factor))

        resized = self.original_img.resize(new_size)
        self.preview_img = ImageTk.PhotoImage(resized)

        self.canvas.delete("all")
        self.canvas.create_image(0, 0, anchor="nw",
                                 image=self.preview_img)
        self.canvas.config(scrollregion=self.canvas.bbox("all"))

    # ================= ZOOM =================
    def _slider_zoom(self, value):
        self.zoom_factor = float(value)
        self._render_preview()

    def _mouse_zoom(self, event):
        if event.delta > 0:
            self.zoom_factor *= 1.1
        else:
            self.zoom_factor *= 0.9

        self.zoom_slider.set(self.zoom_factor)
        self._render_preview()

    # ================= VECTORIZE =================
    def _start_vectorization(self):
        if not self.files:
            messagebox.showwarning("Sin archivos",
                                   "Agrega al menos un archivo.")
            return

        threading.Thread(target=self._process_batch,
                         daemon=True).start()

    def _process_batch(self):
        total = len(self.files)

        for index, filepath in enumerate(self.files):

            self.tree.set(filepath, "estado", "Procesando")

            try:
                svg = self.engine.vectorize(
                    filepath,
                    progress_callback=self._progress_callback
                )

                if svg:
                    self.tree.set(filepath, "estado", "Completado")
                else:
                    self.tree.set(filepath, "estado", "Cancelado")

            except Exception:
                self.tree.set(filepath, "estado", "Error")

            percent = int(((index + 1) / total) * 100)
            self.progress["value"] = percent
            self.root.update_idletasks()

        messagebox.showinfo("Proceso terminado",
                            "Vectorización completada.")

    def _progress_callback(self, line):
        self.root.update_idletasks()