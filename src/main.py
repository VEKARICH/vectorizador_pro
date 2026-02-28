from tkinterdnd2 import TkinterDnD
from ui import VectorizerUI
from converter import VectorizerEngine


if __name__ == "__main__":
    root = TkinterDnD.Tk()
    root.title("Vectorizador PRO")
    root.geometry("900x650")

    engine = VectorizerEngine()
    app = VectorizerUI(root, engine)

    root.mainloop()