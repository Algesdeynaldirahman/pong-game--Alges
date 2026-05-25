from tkinter import *
import random

# ukuran window
WIDTH = 800
HEIGHT = 500

# membuat window
root = Tk()
root.title("Pong Game AI")
root.resizable(False, False)

canvas = Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()

# paddle player
player = canvas.create_rectangle(30, 200, 40, 300, fill="white")

# paddle AI
ai = canvas.create_rectangle(760, 200, 770, 300, fill="white")

# bola
ball = canvas.create_oval(390, 240, 410, 260, fill="red")

# kecepatan bola
ball_x = random.choice([-4, 4])
ball_y = random.choice([-4, 4])

# score
player_score = 0
ai_score = 0

score_text = canvas.create_text(
    400,
    30,
    text="0 : 0",
    fill="white",
    font=("Arial", 24)
)

# gerakan player
def move_up(event):
    canvas.move(player, 0, -25)

def move_down(event):
    canvas.move(player, 0, 25)

root.bind("<w>", move_up)
root.bind("<s>", move_down)

# update game
def game_loop():
    global ball_x, ball_y
    global player_score, ai_score

    # gerakkan bola
    canvas.move(ball, ball_x, ball_y)

    # posisi bola
    ball_pos = canvas.coords(ball)

    # pantul atas bawah
    if ball_pos[1] <= 0 or ball_pos[3] >= HEIGHT:
        ball_y *= -1

    # posisi paddle
    player_pos = canvas.coords(player)
    ai_pos = canvas.coords(ai)

    # collision player
    if (
        ball_pos[0] <= player_pos[2]
        and ball_pos[2] >= player_pos[0]
        and ball_pos[3] >= player_pos[1]
        and ball_pos[1] <= player_pos[3]
    ):
        ball_x *= -1

    # collision AI
    if (
        ball_pos[2] >= ai_pos[0]
        and ball_pos[0] <= ai_pos[2]
        and ball_pos[3] >= ai_pos[1]
        and ball_pos[1] <= ai_pos[3]
    ):
        ball_x *= -1

    # AI bergerak otomatis
    ai_center = (ai_pos[1] + ai_pos[3]) / 2
    ball_center = (ball_pos[1] + ball_pos[3]) / 2

    if ai_center < ball_center:
        canvas.move(ai, 0, 4)
    else:
        canvas.move(ai, 0, -4)

    # score player
    if ball_pos[2] < 0:
        ai_score += 1
        reset_ball()

    # score AI
    if ball_pos[0] > WIDTH:
        player_score += 1
        reset_ball()

    # update score
    canvas.itemconfig(
        score_text,
        text=f"{player_score} : {ai_score}"
    )

    root.after(20, game_loop)

# reset bola
def reset_ball():
    global ball_x, ball_y

    canvas.coords(ball, 390, 240, 410, 260)

    ball_x = random.choice([-4, 4])
    ball_y = random.choice([-4, 4])

game_loop()

root.mainloop()