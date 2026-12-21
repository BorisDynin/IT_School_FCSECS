# ============================================================
#  СВІТ 1 · ЗАНЯТТЯ 1 · Місія «Злам сейфу інвестора»
#
#  Усередині play_game() є 3 основні етапи та 1 бонусний:
#    Етап 1 — Головне серце гри
#    Етап 2 — Захист від «зламу»
#    Етап 3 — Фінал гри
#    Бонусний етап — Власний валідатор без готових функцій за додаткові XP
#
#  Щоб перевірити гру автоматично — натисни синю кнопку «Тести» праворуч угорі!
# ============================================================

import random

MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_ATTEMPTS = 7
# Зашифрований токен доступу. Відкритий ключ не зберігається в коді!
# Після перемоги виведи KEY_HASH і розшифруй його у декодері зліва.
KEY_HASH = "S0VZLUYyLTUxNA=="


def play_game():
    print("=========================================")
    print("🔐 СИСТЕМА БЕЗПЕКИ ІНВЕСТОРА: РІВЕНЬ 1")
    print(f"Вгадай секретний код від {MIN_NUMBER} до {MAX_NUMBER}.")
    print(f"У тебе є {MAX_ATTEMPTS} спроб!")
    print("=========================================")

    secret_number = random.randint(MIN_NUMBER, MAX_NUMBER)
    attempts = 0
    valid_numbers = []
    used_numbers = []
    is_guessed = False
    for i in range(1, 101):
        valid_numbers.append(i)
    # Стартовий цикл (не видаляй відступи — у Python це 4 пробіли!):
    while attempts < MAX_ATTEMPTS:
        user_input = input(f"\n[Спроба {attempts + 1}/{MAX_ATTEMPTS}] Введи число: ").strip()
        try:
            if int(user_input) in valid_numbers:
                if int(user_input) not in used_numbers:
                    if int(user_input) > secret_number:
                        print("Менше.")
                        used_numbers.append(int(user_input))
                        attempts += 1
                        print("В тебе ще є", MAX_ATTEMPTS - attempts, "спроб!")
                    elif int(user_input) < secret_number:
                        print("Більше.")
                        used_numbers.append(int(user_input))
                        attempts += 1
                        print("В тебе ще є", MAX_ATTEMPTS - attempts, "спроб!")
                    else:
                        is_guessed = True  
                        print("Перемога за тобою!")
                        print("Ось твій ключ:", KEY_HASH)
                        break
                else:
                    print("Будь ласка, напиши саме число від 1 до 100. Цю спробу не зараховую:)")
                    continue
            else:
                 print("Будь ласка, напиши саме число від 1 до 100. Цю спробу не зараховую:)")
                 continue
        except ValueError:
            print("Будь ласка, напиши саме число від 1 до 100. Цю спробу не зараховую:)")
    
    if not is_guessed:
        print("🚨 СЕЙФ ЗАБЛОКОВАНО!")
        print("Загадане число:", secret_number)
        print("Використані числа:", used_numbers)

if __name__ == "__main__":
    play_game()