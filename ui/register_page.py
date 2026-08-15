import customtkinter as ctk


class RegisterPage(ctk.CTkFrame):

    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(fg_color="#121212")

        wrapper = ctk.CTkFrame(self, fg_color="transparent")
        wrapper.pack(expand=True)

        card = ctk.CTkFrame(wrapper, width=560, height=520, corner_radius=30)
        card.pack()
        card.pack_propagate(False)

        ctk.CTkLabel(
            card, text="Create Your Account",
            font=ctk.CTkFont(size=24, weight="bold")
        ).pack(pady=(40, 10))

        self.username = ctk.CTkEntry(card, placeholder_text="Username", width=340, height=45)
        self.username.pack(pady=10)

        self.password = ctk.CTkEntry(card, placeholder_text="Password", show="*", width=340, height=45)
        self.password.pack(pady=10)

        self.confirm = ctk.CTkEntry(card, placeholder_text="Confirm Password", show="*", width=340, height=45)
        self.confirm.pack(pady=10)

        self.status = ctk.CTkLabel(card, text="", text_color="#FF6B6B")
        self.status.pack(pady=10)

        btn_frame = ctk.CTkFrame(card, fg_color="transparent")
        btn_frame.pack(pady=20)

        ctk.CTkButton(
            btn_frame, text="BACK",
            width=150, height=45,
            fg_color="#E0E0E0", text_color="black",
            hover_color="#CCCCCC",
            command=lambda: controller.show_page("home")
        ).grid(row=0, column=0, padx=15)

        ctk.CTkButton(
            btn_frame, text="NEXT",
            width=150, height=45,
            command=self.next_step
        ).grid(row=0, column=1, padx=15)

    def next_step(self):
        if self.password.get() != self.confirm.get():
            self.status.configure(text="Passwords do not match")
            return

        self.controller.temp_user = {
            "username": self.username.get(),
            "password": self.password.get()
        }

        self.controller.show_page("face_capture")
