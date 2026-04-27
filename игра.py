import tkinter as tk
from random import choice


# Функция для определения победителя и обновления счётчиков
def determine_winner(player_choice):
    global player_score, computer_score, draw_count

    choices = ["🪨 Камень", "📄 Бумага", "✂️ Ножницы"]
    computer_choice = choice(choices)
    lbl_computer_choice.config(text=f'Выбор компьютера: {computer_choice}')

    if player_choice == computer_choice:
        result = 'Ничья'
        draw_count += 1
    elif (
            (player_choice == '🪨 Камень' and computer_choice == '✂️ Ножницы') or
            (player_choice == '✂️ Ножницы' and computer_choice == '📄 Бумага') or
            (player_choice == '📄 Бумага' and computer_choice == '🪨 Камень')
    ):
        result = 'Вы выиграли!'
        player_score += 1
    else:
        result = 'Компьютер выиграл'
        computer_score += 1

    lbl_result.config(text=result)
    update_scores()

    color_map = {'Вы выиграли!': '#7CFC00', 'Компьютер выиграл': '#FF0000', 'Ничья': '#D3D3D3'}
    btn_rock.config(bg='SystemButtonFace'), btn_paper.config(bg='SystemButtonFace'), btn_scissors.config(
        bg='SystemButtonFace')
    if player_choice == '🪨 Камень':
        btn_rock.config(bg=color_map.get(result))
    elif player_choice == '📄 Бумага':
        btn_paper.config(bg=color_map.get(result))
    else:
        btn_scissors.config(bg=color_map.get(result))


# Сброс всех счётчиков и результатов
def reset_game():
    global player_score, computer_score, draw_count
    player_score = 0
    computer_score = 0
    draw_count = 0
    update_scores()
    lbl_computer_choice.config(text="Выбор компьютера:")
    lbl_result.config(text="Результат:")
    btn_rock.config(bg='SystemButtonFace'), btn_paper.config(bg='SystemButtonFace'), btn_scissors.config(
        bg='SystemButtonFace')


# Обновление значений счётчика на экране
def update_scores():
    lbl_player_score.config(text=f'Игрок: {player_score}')
    lbl_computer_score.config(text=f'Компьютер: {computer_score}')
    lbl_draws.config(text=f'Ничьи: {draw_count}')


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Камень 🪨 Ножницы ✂️ Бумага 📄")
    root.geometry('350x350')

    # Глобальные переменные для хранения счёта
    player_score = 0
    computer_score = 0
    draw_count = 0

    lbl_computer_choice = tk.Label(root, text="Выбор компьютера:", font=('Arial', 12))
    lbl_computer_choice.pack(pady=(10, 5))

    btn_frame = tk.Frame(root)
    btn_frame.pack(pady=10)

    btn_rock = tk.Button(btn_frame, text="🪨 Камень", width=12, command=lambda: determine_winner('🪨 Камень'))
    btn_rock.grid(row=0, column=0, padx=5)

    btn_paper = tk.Button(btn_frame, text="📄 Бумага", width=12, command=lambda: determine_winner('📄 Бумага'))
    btn_paper.grid(row=0, column=1, padx=5)

    btn_scissors = tk.Button(btn_frame, text="✂️ Ножницы", width=12, command=lambda: determine_winner('✂️ Ножницы'))
    btn_scissors.grid(row=0, column=2, padx=5)

    lbl_result = tk.Label(root, text="Результат:", font=('Arial', 12))
    lbl_result.pack(pady=(10, 5))

    score_frame = tk.Frame(root)
    score_frame.pack(pady=10)

    lbl_player_score = tk.Label(score_frame, text="Игрок: 0", font=('Arial', 12))
    lbl_player_score.grid(row=0, column=0, sticky='w')

    lbl_computer_score = tk.Label(score_frame, text="Компьютер: 0", font=('Arial', 12))
    lbl_computer_score.grid(row=0, column=1, sticky='w')

    lbl_draws = tk.Label(score_frame, text="Ничьи: 0", font=('Arial', 12))
    lbl_draws.grid(row=0, column=2, sticky='w')

    btn_reset = tk.Button(root, text="Новая игра", command=reset_game)
    btn_reset.pack(pady=10)

    root.mainloop()
