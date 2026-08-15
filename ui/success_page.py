import customtkinter as ctk


class SuccessPage(ctk.CTkFrame):

    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(fg_color="#DFF5E3")

        wrapper = ctk.CTkFrame(self, fg_color="transparent")
        wrapper.pack(expand=True)

        card = ctk.CTkFrame(
            wrapper,
            width=500,
            height=300,
            corner_radius=30,
            fg_color="#E8F8EC"
        )
        card.pack()
        card.pack_propagate(False)

        ctk.CTkLabel(
            card,
            text="✔ Login Successful!",
            font=ctk.CTkFont(size=26, weight="bold"),
            text_color="#2E7D32"
        ).pack(pady=(80, 10))

        ctk.CTkLabel(
            card,
            text="Welcome to the system",
            font=ctk.CTkFont(size=14),
            text_color="#2E7D32"
        ).pack(pady=10)

        ctk.CTkButton(
            card,
            text="LOGOUT",
            width=160,
            height=45,
            command=lambda: controller.show_page("home")
        ).pack(pady=30)
