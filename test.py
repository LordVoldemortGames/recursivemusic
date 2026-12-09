
from customtkinter import *
from PIL import Image

class App(CTk):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.Topbar = CTkFrame(master=self, bg_color=("#FFFFFF", "#001051"), fg_color=("#004080", "#ccfdfc"), width=800, height=40, corner_radius=15)
        self.Topbar.pack_propagate(False)
        self.Topbar.pack(pady=(10, 10), padx=10)
        self.colormode = CTkSwitch(master=self.Topbar, text="light/dark", fg_color=("#ccfdfc", "#004080"), bg_color=("#004080", "#ccfdfc"), border_color="transparent", text_color=("#ccfdfc", "#004080"), button_color=("#000000", "#000000"), button_hover_color=("gray20", "#4f4f4f"), progress_color=("#ccfdfc", "#004080"), state="normal", width=100, height=0, switch_width=36, font=CTkFont(family="Century Gothic", overstrike=False, slant="roman", weight="bold"))
        self.colormode.pack(padx=10, pady=10, side="left")
        self.Title = CTkLabel(master=self.Topbar, text="Heading 1", height=0, width=0, fg_color="transparent", text_color=("#ccfdfc", "#004080"), bg_color=("#004080", "#ccfdfc"), anchor="center", font=CTkFont(size=45, weight="bold", family="Century Gothic"))
        self.Title.pack(fill="both", expand=1, padx=10, pady=1)
        
set_default_color_theme("dark-blue")
root = App()
root.geometry("800x500")
root.title("app")
root.configure(fg_color=('#ccfdfc', '#004080'))
root.mainloop()
            
