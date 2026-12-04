"""
CodinGame: Encryption/Decryption of Enigma Machine

Вхід:
    рядок 1  - операція: ENCODE або DECODE
    рядок 2  - початковий зсув N
    рядки 3-5 - три ротори (перестановки 26 великих англійських літер)
    рядок 6  - повідомлення

ENCODE: зсув Цезаря, що зростає (i-та літера зсувається на N + i),
        потім заміна через ротор 1, ротор 2, ротор 3.
DECODE: усе навпаки: обернена заміна через ротор 3, 2, 1,
        потім зсув назад на N + i.
"""

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def shift(message: str, n: int, direction: int) -> str:
    """Перестановка: i-та літера зсувається на (n + i) * direction позицій."""
    return "".join(
        ALPHABET[(ALPHABET.index(ch) + direction * (n + i)) % 26]
        for i, ch in enumerate(message)
    )


def substitute(message: str, source: str, target: str) -> str:
    """Заміна: кожна літера з алфавіту source замінюється на відповідну з target."""
    table = str.maketrans(source, target)
    return message.translate(table)


def encode(message: str, n: int, rotors: list[str]) -> str:
    result = shift(message, n, +1)
    for rotor in rotors:
        result = substitute(result, ALPHABET, rotor)
    return result


def decode(message: str, n: int, rotors: list[str]) -> str:
    result = message
    for rotor in reversed(rotors):
        result = substitute(result, rotor, ALPHABET)
    return shift(result, n, -1)


def main() -> None:
    operation = input().strip()
    n = int(input())
    rotors = [input().strip() for _ in range(3)]
    message = input().strip()

    if operation == "ENCODE":
        print(encode(message, n, rotors))
    else:
        print(decode(message, n, rotors))


if __name__ == "__main__":
    main()
