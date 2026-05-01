import tkinter as tk

class UserProfileCard:
    def __init__(self, root):
        self.root = root
        self.root.title("User Profile Card")
        self.root.geometry("300x200")

        # Avatar
        self.avatar = tk.Label(self.root, text="Avatar", bg="gray", width=20, height=5)
        self.avatar.pack(pady=10)

        # Name
        self.name = tk.Label(self.root, text="John Doe", font=("Arial", 14))
        self.name.pack(pady=10)

        # Status
        self.status = tk.Label(self.root, text="Online", bg="green", fg="white", width=20, height=2)
        self.status.pack(pady=10)

if __name__ == "__main__":
    root = tk.Tk()
    app = UserProfileCard(root)
    root.mainloop()
```

Kodni o'rnatish uchun sizga Python va tkinter kutubxonasini o'rnatib bo'lish kerak. Keyin siz ushbu kodni yozib, o'rnatilgan kutubxonalarni import qilib, o'rnatilgan GUI interfeysini ochishingiz kerak.
