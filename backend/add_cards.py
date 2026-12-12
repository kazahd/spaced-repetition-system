"""
Универсальный скрипт для добавления карточек.
Отредактируй список new_cards ниже и запусти скрипт.
"""
from app.db.database import SessionLocal
from app.models.user import User
from app.models.card import Card
from app.models.deck import Deck
from datetime import date


# ============================================================
# НАСТРОЙКИ — меняй только это
# ============================================================

USERNAME = "gaben"
DECK_TITLE = "Python"

NEW_CARDS = [
    {
        "question": "Как перебирать элементы коллекции вместе с их номерами, не заводя отдельный счётчик?",
        "answer": "Использовать enumerate(): она выдаёт пары (номер, элемент). По умолчанию нумерация начинается с нуля, начальный номер можно задать:\nfor index, name in enumerate(['Ada', 'Guido'], start=1):\n    print(index, name)"
    },
    {
        "question": "Как создать итератор, который вызывает функцию до тех пор, пока она не вернёт стоп-значение?",
        "answer": "Передать в iter() функцию и стоп-значение: iter(callable, sentinel). Например, iter(file.readline, '') выдаёт строки файла до конца: readline() возвращает пустую строку '' при достижении конца файла."
    },
]

# ============================================================
# ============================================================
# НИЖЕ — НЕ ТРОГАЙ (логика скрипта)
# ============================================================


def main():
    if not NEW_CARDS:
        print("⚠️ Список NEW_CARDS пуст. Добавь карточки.")
        return

    db = SessionLocal()
    user = db.query(User).filter(User.username == USERNAME).first()
    if not user:
        print(f"Пользователь {USERNAME} не найден")
        return

    deck = db.query(Deck).filter(
        Deck.owner_id == user.id,
        Deck.title == DECK_TITLE
    ).first()

    if not deck:
        print(f"Колода '{DECK_TITLE}' не найдена у {USERNAME}")
        print("Доступные колоды:")
        for d in db.query(Deck).filter(Deck.owner_id == user.id).all():
            print(f"  - {d.title}")
        return

    # Move these cards from SQL if they were added there by mistake.
    source_deck = db.query(Deck).filter(
        Deck.owner_id == user.id,
        Deck.title == "SQL"
    ).first()
    source_cards = []
    if source_deck:
        questions = [card_data["question"] for card_data in NEW_CARDS]
        source_cards = db.query(Card).filter(
            Card.deck_id == source_deck.id,
            Card.question.in_(questions)
        ).all()

    existing_questions = {
        question for (question,) in db.query(Card.question).filter(
            Card.deck_id == deck.id
        ).all()
    }
    added = 0
    for card_data in NEW_CARDS:
        if card_data["question"] in existing_questions:
            continue
        card = next(
            (c for c in source_cards if c.question == card_data["question"]),
            None
        )
        if card:
            card.deck_id = deck.id
        else:
            card = Card(
                question=card_data["question"],
                answer=card_data["answer"],
                deck_id=deck.id,
                repetitions=0,
                interval=1,
                ease_factor=2.5,
                next_review=date.today(),
                is_active=True
            )
            db.add(card)
        added += 1

    db.commit()
    print(f"➕ Добавлено или перенесено карточек: {added}")
    print(f"Колода: {deck.title}")

    total = db.query(Card).filter(Card.deck_id == deck.id).count()
    print(f"Всего в колоде: {total}")


if __name__ == "__main__":
    main()
