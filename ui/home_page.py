import customtkinter as ctk


class HomePage(ctk.CTkFrame):

    def __init__(self, parent, controller):
        super().__init__(parent)
        self.configure(fg_color="#121212")

        wrapper = ctk.CTkFrame(self, fg_color="transparent")
        wrapper.pack(expand=True)

        card = ctk.CTkFrame(wrapper, width=560, height=380, corner_radius=30)
        card.pack()
        card.pack_propagate(False)

        title = ctk.CTkLabel(
            card,
            text="Hello User, Welcome to\nFace Authentication Application",
            font=ctk.CTkFont(size=24, weight="bold"),
            justify="center"
        )
        title.pack(pady=(60, 40))

        btn_frame = ctk.CTkFrame(card, fg_color="transparent")
        btn_frame.pack()

        ctk.CTkButton(
            btn_frame, text="REGISTER",
            width=180, height=50, corner_radius=25,
            command=lambda: controller.show_page("register")
        ).grid(row=0, column=0, padx=20)

        ctk.CTkButton(
            btn_frame, text="LOGIN",
            width=180, height=50, corner_radius=25,
            fg_color="#E0E0E0", text_color="black",
            hover_color="#CCCCCC",
            command=lambda: controller.show_page("login")
        ).grid(row=0, column=1, padx=20)
