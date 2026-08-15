import customtkinter as ctk
from core.auth_login import login_with_face


class LoginScanPage(ctk.CTkFrame):

    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(fg_color="#121212")

        wrapper = ctk.CTkFrame(self, fg_color="transparent")
        wrapper.pack(expand=True)

        card = ctk.CTkFrame(wrapper, width=560, height=480, corner_radius=30)
        card.pack()
        card.pack_propagate(False)

        self.title = ctk.CTkLabel(
            card,
            text="Login to Your Account",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        self.title.pack(pady=(40, 10))

        self.subtitle = ctk.CTkLabel(
            card,
            text="Scanning for face...",
            font=ctk.CTkFont(size=14),
            text_color="gray"
        )
        self.subtitle.pack(pady=20)

        self.status = ctk.CTkLabel(
            card,
            text="",
            font=ctk.CTkFont(size=14)
        )
        self.status.pack(pady=20)

        ctk.CTkButton(
            card,
            text="START SCAN",
            width=180,
            height=45,
            command=self.start_scan
        ).pack(pady=20)

        ctk.CTkButton(
            card,
            text="BACK",
            width=180,
            height=45,
            fg_color="#E0E0E0",
            text_color="black",
            hover_color="#CCCCCC",
            command=lambda: controller.show_page("home")
        ).pack(pady=10)

    def start_scan(self):
        username = self.controller.temp_user.get("username")

        if not username:
            self.status.configure(text="User not found", text_color="red")
            return

        self.status.configure(text="Opening camera...", text_color="gray")
        self.update()

        success = login_with_face(username)

        if success:
            self.controller.show_page("success")
        else:
            self.status.configure(
                text="Face not matched. Try again.",
                text_color="#FF6B6B"
            )
