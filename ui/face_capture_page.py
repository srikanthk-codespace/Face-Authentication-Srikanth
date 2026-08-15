import customtkinter as ctk
from core.face_utils import capture_face_images


class FaceCapturePage(ctk.CTkFrame):

    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(fg_color="#121212")

        wrapper = ctk.CTkFrame(self, fg_color="transparent")
        wrapper.pack(expand=True)

        card = ctk.CTkFrame(wrapper, width=560, height=500, corner_radius=30)
        card.pack()
        card.pack_propagate(False)

        ctk.CTkLabel(
            card, text="Align your face with the frame",
            font=ctk.CTkFont(size=22, weight="bold")
        ).pack(pady=(40, 10))

        self.progress = ctk.CTkLabel(card, text="Images captured: 0 / 20")
        self.progress.pack(pady=20)

        ctk.CTkButton(
            card, text="CAPTURE FACE",
            width=180, height=45,
            command=self.capture
        ).pack(pady=20)

    def capture(self):
        username = self.controller.temp_user["username"]

        def update(count):
            self.progress.configure(text=f"Images captured: {count} / 20")
            self.progress.update()

        capture_face_images(username, update)
        self.controller.show_page("login")
