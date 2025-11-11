import tkinter as tk
import random
import pygame

#Init sounds
pygame.mixer.init()

def safe_load(sound):
    try:
        return pygame.mixer.Sound(sound)
    except:
        return None

click_sound = safe_load("click.wav")
win_sound = safe_load("win.wav")
lose_sound = safe_load("lose.wav")
tie_sound = safe_load("tie.wav")

#Colors
bg_color = "#ffe066"
btn_color = "#ff6b6b"
hover_color = "#ff8787"
text_color = "#1a1a1a"

player_score = 0
computer_score = 0

def pulse(widget):  # for tie animation
    font = widget.cget("font")
    font_family, font_size = font.split()
    base_size = int(font_size)

    def grow(size=0):
        if size <= 6:
            widget.config(font=(font_family, base_size + size))
            widget.after(15, lambda: grow(size + 1))
        else:
            shrink()

    def shrink(size=6):
        if size >= 0:
            widget.config(font=(font_family, base_size + size))
            widget.after(15, lambda: shrink(size - 1))

    grow()


def screen_shake(root):  # for lose
    origin_x = root.winfo_x()
    origin_y = root.winfo_y()

    def shake(count=0):
        if count < 10:
            x_offset = random.randint(-8, 8)
            y_offset = random.randint(-8, 8)
            root.geometry(f"+{origin_x + x_offset}+{origin_y + y_offset}")
            root.after(20, lambda: shake(count + 1))
        else:
            root.geometry(f"+{origin_x}+{origin_y}")

    shake()


def confetti(canvas, width, height):  # for win
    colors = ["red", "yellow", "green", "blue", "pink", "orange", "purple"]

    pieces = []
    for _ in range(40):
        x = random.randint(0, width)
        y = random.randint(0, 50)
        c = random.choice(colors)
        oval = canvas.create_oval(x, y, x+6, y+6, fill=c)
        pieces.append((oval, random.randint(3, 8)))

    def fall():
        for item, speed in pieces:
            canvas.move(item, 0, speed)
        canvas.after(50, fall)

    fall()

def play(choice):
    global player_score, computer_score

    options = ["Rock", "Paper", "Scissors"]
    computer = random.choice(options)

    # Play click sound
    if click_sound:
        click_sound.play()

    # Game result logic
    if choice == computer:
        result = "Tie!"
        if tie_sound:
            tie_sound.play()
        pulse(result_label)  # animation

    elif (choice == "Rock" and computer == "Scissors") or \
         (choice == "Paper" and computer == "Rock") or \
         (choice == "Scissors" and computer == "Paper"):

        result = "You Win!"
        player_score += 1
        if win_sound:
            win_sound.play()

        # Confetti effect
        canvas = tk.Canvas(root, width=500, height=400, bg=bg_color, highlightthickness=0)
        canvas.place(x=0, y=0)
        confetti(canvas, 500, 400)
        root.after(1000, canvas.destroy)

    else:
        result = "You Lose!"
        computer_score += 1
        if lose_sound:
            lose_sound.play()
        screen_shake(root)

    # Update UI text
    result_label.config(text=f"{result}\nYou: {choice} vs Computer: {computer}")
    score_label.config(text=f"Score: You {player_score} - {computer_score} Computer")

#UI
root = tk.Tk()
root.title("Rock Paper Scissors 🎮🔥")
root.geometry("500x400")
root.config(bg=bg_color)

title_label = tk.Label(root, text="Rock ✊ Paper ✋ Scissors ✌️", font=("Comic Sans MS", 20, "bold"), bg=bg_color, fg=text_color)
title_label.pack(pady=10)

score_label = tk.Label(root, text="Score: You 0 - 0 Computer", font=("Arial", 14, "bold"), bg="#fffae6")
score_label.pack(pady=10)

result_label = tk.Label(root, text="Choose your move!", font=("Arial", 14), bg=bg_color, fg=text_color)
result_label.pack(pady=15)

frame = tk.Frame(root, bg=bg_color)
frame.pack(pady=20)

def on_enter(e): e.widget["background"] = hover_color
def on_leave(e): e.widget["background"] = btn_color

def make_button(text, choice):
    btn = tk.Button(frame, text=text, width=12, font=("Arial", 14, "bold"), bg=btn_color, fg="white",
                    command=lambda: play(choice), relief="raised", bd=3)
    btn.pack(side=tk.LEFT, padx=10)
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    return btn

make_button("✊ Rock", "Rock")
make_button("✋ Paper", "Paper")
make_button("✌️ Scissors", "Scissors")

root.mainloop()