import customtkinter as ctk

from ui.home_page import HomePage
from ui.register_page import RegisterPage
from ui.face_capture_page import FaceCapturePage
from ui.login_scan_page import LoginScanPage
from ui.success_page import SuccessPage

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class FaceAuthApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Face Authentication System")
        self.state("zoomed")
        self.resizable(True, True)

        self.container = ctk.CTkFrame(self, corner_radius=0)
        self.container.pack(fill="both", expand=True)

        self.temp_user = {}
        self.pages = {}

        self.pages["home"] = HomePage(self.container, self)
        self.pages["register"] = RegisterPage(self.container, self)
        self.pages["face_capture"] = FaceCapturePage(self.container, self)
        self.pages["login"] = LoginScanPage(self.container, self)
        self.pages["success"] = SuccessPage(self.container, self)

        for page in self.pages.values():
            page.grid(row=0, column=0, sticky="nsew")

        self.show_page("home")

    def show_page(self, name):
        self.pages[name].tkraise()


if __name__ == "__main__":
    app = FaceAuthApp()
    app.mainloop()
