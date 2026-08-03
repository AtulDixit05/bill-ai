from num2words import num2words


def amount_to_words(amount: float) -> str:

    words = num2words(
        amount,
        to="currency",
        lang="en_IN",
    )

    words = words.replace(
        "euro,",
        "Rupees",
    )

    words = words.replace(
        "cents",
        "Paise",
    )

    words = words.replace(
        "cent",
        "Paisa",
    )

    return words.title()