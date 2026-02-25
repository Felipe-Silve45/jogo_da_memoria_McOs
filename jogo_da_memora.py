import tkinter as tk
from tkinter import messagebox
import random

# --- Configurações do jogo ---
NUM_ROWS = 4
NUM_COLS = 4
CARD_SIZE_W = 10
CARD_SIZE_H = 5
CARD_COLORS = ['red', 'blue', 'green', 'yellow', 'purple', 'orange', 'cyan', 'magenta']
BG_COLOR = '#343a40'
FONT_COLOR = 'white'
FONT_STYLE = ('Arial', 12, 'bold')
MAX_ATTEMPTS = 25

def create_card_grid():
    colors = CARD_COLORS * 2
    random.shuffle(colors)
    grid = []
    for _ in range(NUM_ROWS):
        row = []
        for _ in range(NUM_COLS):
            color = colors.pop()
            row.append(color)
        grid.append(row)
    return grid

def card_clicked(row, col):
    card = cards[row][col]
    color = card.cget('bg')

    if color == 'black' and len(revealed_cards) < 2:
        card.configure(bg=grid[row][col], highlightbackground=grid[row][col])
        revealed_cards.append(card)

        if len(revealed_cards) == 2:
            window.after(500, check_match)

def check_match():
    card1, card2 = revealed_cards
    if card1.cget('bg') == card2.cget('bg'):
        card1.config(state="disabled")
        card2.config(state="disabled")
        matched_cards.extend([card1, card2])
        check_win()
    else:
        card1.config(bg='black', highlightbackground='black')
        card2.config(bg='black', highlightbackground='black')

    revealed_cards.clear()
    update_score()

def check_win():
    if len(matched_cards) == NUM_ROWS * NUM_COLS:
        messagebox.showinfo('Parabéns!', f'Você venceu com {attempts} tentativas!')
        window.quit()

def update_score():
    global attempts
    attempts += 1
    attempts_label.config(text=f'Tentativas: {attempts}/{MAX_ATTEMPTS}')
    if attempts >= MAX_ATTEMPTS:
        messagebox.showinfo('Fim de Jogo', 'Você atingiu o limite de tentativas!')
        window.quit()

# --- Janela principal ---
window = tk.Tk()
window.title('Jogo de Memória - Aula 01')
window.configure(bg=BG_COLOR)

grid = create_card_grid()
cards = []
revealed_cards = []
matched_cards = []
attempts = 0

for row in range(NUM_ROWS):
    row_of_cards = []
    for col in range(NUM_COLS):
        card = tk.Button(window, width=CARD_SIZE_W, height=CARD_SIZE_H,
                         bg='black', highlightbackground='black',
                         relief=tk.RAISED, bd=3,
                         fg=FONT_COLOR, font=FONT_STYLE,
                         command=lambda r=row, c=col: card_clicked(r, c))
        card.grid(row=row, column=col, padx=5, pady=5)
        row_of_cards.append(card)
    cards.append(row_of_cards)

attempts_label = tk.Label(window, text=f'Tentativas: {attempts}/{MAX_ATTEMPTS}',
                          fg=FONT_COLOR, bg=BG_COLOR, font=FONT_STYLE)
attempts_label.grid(row=NUM_ROWS, columnspan=NUM_COLS, padx=10, pady=10)

window.mainloop()
