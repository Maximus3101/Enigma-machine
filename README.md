# Encryption/Decryption of Enigma Machine (CodinGame)

Розв'язок задачі з CodinGame мовою Python: [`solution.py`](solution.py).

## Ідея

Задача поєднує два базові криптографічні примітиви:

1. **Перестановка (зсув).** Зсув Цезаря, що зростає: літера з номером `i`
   зсувається на `N + i` позицій за модулем 26.
2. **Заміна (ротори).** Кожен ротор — це таблиця заміни: `ALPHABET[k] → rotor[k]`.
   Повідомлення по черзі проходить через ротори 1, 2, 3.

**DECODE** виконує ті самі кроки у зворотному порядку: обернена заміна
`rotor[k] → ALPHABET[k]` для роторів 3, 2, 1, потім зсув назад на `N + i`.

## Приклад

```
ENCODE
4
BDFHJLCPRTXVZNYEIWGAKMUSQO
AJDKSIRUXBLHWTMCQGZNPYFVOE
EKMFLGDQVZNTOWYHXUSPAIBRCJ
AAA
```

| Крок | A | A | A |
|---|---|---|---|
| зсув на 4, 5, 6 | E | F | G |
| ротор 1 | J | L | C |
| ротор 2 | B | H | D |
| ротор 3 | **K** | **Q** | **F** |

Результат: `KQF`.

## Запуск

```
python solution.py < input.txt
```
