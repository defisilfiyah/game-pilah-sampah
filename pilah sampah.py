import tkinter as tk
import random
import json
import os

# -----------------------------
#  GAME PILAH SAMPAH
# -----------------------------
# Cara menjalankan:
# python pilah_sampah.py
# Hanya membutuhkan Python standar (tkinter, random, json)
# -----------------------------


# File untuk highscore
HIGHSCORE_FILE = "highscore.json"


def load_highscore():
    if os.path.exists(HIGHSCORE_FILE):
        try:
            with open(HIGHSCORE_FILE, "r") as f:
                data = json.load(f)
            return data.get("highscore", 0)
        except:
            return 0
    return 0


def save_highscore(score):
    with open(HIGHSCORE_FILE, "w") as f:
        json.dump({"highscore": score}, f)


# Data sampah
organik = [
    "Kulit Pisang", "Daun Kering", "Sisa Nasi", "Sisa Sayur", 
    "Buah Busuk", "Ranting", "Sisa Daging"
]

anorganik = [
    "Botol Plastik", "Kaleng", "Kaca", "Styrofoam",
    "Kantong Plastik", "Kertas Laminasi", "Kabel Bekas"
]

semua_sampah = organik + anorganik


class Game:
    def __init__(self, root):
        self.root = root
        self.root.title("Game Pilah Sampah")
        self.root.geometry("480x520")
        self.root.resizable(False, False)

        self.score = 0
        self.lives = 3
        self.level = 1
        self.speed = 2000  # interval pergantian (ms)

        self.highscore = load_highscore()

        # UI
        self.create_widgets()

        # Mulai game
        self.next_item()

    def create_widgets(self):
        # Judul
        tk.Label(self.root, text="Pilah Sampah", font=("Arial", 22, "bold")).pack(pady=10)

        # Informasi game
        info_frame = tk.Frame(self.root)
        info_frame.pack()

        self.score_label = tk.Label(info_frame, text=f"Skor: {self.score}", font=("Arial", 14))
        self.score_label.grid(row=0, column=0, padx=10)

        self.lives_label = tk.Label(info_frame, text=f"Nyawa: {self.lives}", font=("Arial", 14))
        self.lives_label.grid(row=0, column=1, padx=10)

        self.level_label = tk.Label(info_frame, text=f"Level: {self.level}", font=("Arial", 14))
        self.level_label.grid(row=0, column=2, padx=10)

        self.hs_label = tk.Label(self.root, text=f"High Score: {self.highscore}", font=("Arial", 12), fg="green")
        self.hs_label.pack()

        # Area sampah
        self.item_label = tk.Label(self.root, text="", font=("Arial", 28, "bold"), pady=20)
        self.item_label.pack()

        # Feedback
        self.feedback_label = tk.Label(self.root, text="", font=("Arial", 16))
        self.feedback_label.pack(pady=5)

        # Tombol
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=20)

        self.btn_organik = tk.Button(btn_frame, text="Organik", font=("Arial", 16), width=10, command=lambda: self.check("organik"))
        self.btn_organik.grid(row=0, column=0, padx=10)

        self.btn_anorganik = tk.Button(btn_frame, text="Anorganik", font=("Arial", 16), width=10, command=lambda: self.check("anorganik"))
        self.btn_anorganik.grid(row=0, column=1, padx=10)

        # Shortcuts
        self.root.bind("<o>", lambda e: self.check("organik"))
        self.root.bind("<a>", lambda e: self.check("anorganik"))

    def next_item(self):
        if self.lives <= 0:
            self.game_over()
            return

        self.current_item = random.choice(semua_sampah)
        self.item_label.config(text=self.current_item)

        # Ganti item otomatis
        self.root.after(self.speed, self.next_item)

    def check(self, tipe):
        benar = (
            (self.current_item in organik and tipe == "organik") or
            (self.current_item in anorganik and tipe == "anorganik")
        )

        if benar:
            self.score += 10
            self.feedback_label.config(text="Benar!", fg="green")
        else:
            self.lives -= 1
            self.feedback_label.config(text="Salah!", fg="red")

        # Update info
        self.score_label.config(text=f"Skor: {self.score}")
        self.lives_label.config(text=f"Nyawa: {self.lives}")

        # Naik level setiap 50 poin
        if self.score // 50 + 1 > self.level:
            self.level += 1
            self.speed = max(700, self.speed - 200)  # makin cepat
            self.level_label.config(text=f"Level: {self.level}")

    def game_over(self):
        # Simpan highscore
        if self.score > self.highscore:
            save_highscore(self.score)

        # Screen Game Over
        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(self.root, text="GAME OVER", font=("Arial", 24, "bold"), fg="red").pack(pady=20)
        tk.Label(self.root, text=f"Skor Anda: {self.score}", font=("Arial", 16)).pack()
        tk.Label(self.root, text=f"High Score: {max(self.score, self.highscore)}", font=("Arial", 14), fg="green").pack(pady=10)

        tk.Button(self.root, text="Main Lagi", font=("Arial", 16), command=self.restart).pack(pady=10)
        tk.Button(self.root, text="Keluar", font=("Arial", 16), command=self.root.destroy).pack()

    def restart(self):
        self.__init__(self.root)


# MAIN PROGRAM
if __name__ == "__main__":
    root = tk.Tk()
    Game(root)
    root.mainloop()
