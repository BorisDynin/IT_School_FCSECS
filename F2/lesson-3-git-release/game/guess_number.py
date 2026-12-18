#============================================================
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
KEY_HASH = "S0VZLUYyLTc0OA=="


def play_game():
    print("=========================================")
    print("🔐 СИСТЕМА БЕЗПЕКИ ІНВЕСТОРА: РІВЕНЬ 1")
    print(f"Вгадай секретний код від {MIN_NUMBER} до {MAX_NUMBER}.")
    print(f"У тебе є {MAX_ATTEMPTS} спроб!")
    print("=========================================")

    secret_number = random.randint(MIN_NUMBER, MAX_NUMBER)
    attempts = 0
    used_numbers = []
    is_guessed = False

    # Стартовий цикл (не видаляй відступи — у Python це 4 пробіли!):
    while attempts < MAX_ATTEMPTS:
        user_input = input(f"\n[Спроба {attempts + 1}/{MAX_ATTEMPTS}] Введи число: ").strip()

        allowed = [str(n) for n in range(1, 101)]

        if user_input not in allowed:
            print("Будь ласка, введіть ціле число від 1 до 100")
            continue
        if int(user_input) in used_numbers:
            print("Це число вже було використане!")
            continue
        # [ЕТАП 1]: перетвори user_input у int, збільш attempts і порівняй із secret_number
        guess = int(user_input)
        attempts += 1

        if guess < secret_number:
            print("замало секретний код більше")
        elif guess > secret_number:
            print("забагато секретний код менше")
        else:
            print("\nдоступ дозволено сейф зламано")
            print(f"key_hash {KEY_HASH}")
            is_guessed = True
            break

    # [ЕТАП 3]: ПІСЛЯ циклу while (на тому ж рівні відступу!) перевір if not is_guessed:
    if not is_guessed:
        print("\nДоступ заборонено!")
        print(f"Секретний код був: {secret_number}")


if __name__ == "__main__":
    play_game()