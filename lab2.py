import random
import randtest
import math


def monobit_test(binary_sequence):
    n = len(binary_sequence)
    ones_count = sum(1 for bit in binary_sequence if bit == '1')
    S = 2 * ones_count - n
    p_value = math.erfc(abs(S) / (math.sqrt(2 * n)))
    is_random = p_value >= 0.01

    return {
        "ones_count": ones_count,
        "zeroes_count": n - ones_count,
        "S": S,
        "p_value": p_value,
        "is_random": is_random
    }


def runs_test(binary_sequence: str) -> None:
    """
    Wykonuje runs test (test serii) dla ciągu binarnego.
    Argument:
        binary_sequence (str): Ciąg binarny składający się z '0' i '1'.
    """
    n = len(binary_sequence)
    if n < 2:
        print("Ciąg zbyt krótki do testowania.")
        return

    # Policz liczbę zer i jedynek
    n1 = binary_sequence.count('1')
    n0 = binary_sequence.count('0')

    # Sprawdź, czy ciąg zawiera tylko 0 i 1
    if n1 + n0 != n:
        print("Ciąg zawiera znaki inne niż 0 i 1.")
        return

    # Policz liczbę serii
    runs = 1
    for i in range(1, n):
        if binary_sequence[i] != binary_sequence[i - 1]:
            runs += 1

    # Oblicz wartość oczekiwaną i wariancję liczby serii
    expected_runs = ((2 * n1 * n0) / n) + 1
    variance_runs = ((2 * n1 * n0) * (2 * n1 * n0 - n)) / (n**2 * (n - 1))

    # Wartość statystyki Z (dla rozkładu normalnego)
    z = (runs - expected_runs) / (variance_runs ** 0.5)

    print("Ciąg:", binary_sequence)
    print("Liczba zer:", n0)
    print("Liczba jedynek:", n1)
    print("Liczba serii:", runs)
    print("Wartość oczekiwana:", expected_runs)
    print("Wariancja:", variance_runs)
    print("Statystyka Z:", z)

    # Interpretacja wyniku
    # Przy poziomie ufności 95% (dla rozkładu normalnego dwustronnego), próg to około ±1.96
    if abs(z) > 1.96:
        print("Ciąg jest losowy (nie odrzucamy H0).")
    else:
        print("Ciąg nie jest losowy (odrzucamy H0).")


message = ""
with open("message.txt", "r", encoding="utf-8") as text:
    for line in text:
        message += line.strip()
print(message)
binary_message = ''.join(format(ord(char), '08b')
                         for char in message)  # zamiana tekstu na binarny
print(binary_message)
q = 383
p = 503
n = p*q
s = random.randint(1, n-1)  # generacja seeda
cipher = f'{(s*s)%n}'  # generacja klucza
for i in range(1, len(binary_message)):
    cipher += str((int(cipher[i-1]) ^ 2) % n)
print(cipher)
bit_cipher = ""
for i in cipher:
    bit_cipher += str(int(i) % 2)
print(bit_cipher)

print(monobit_test(bit_cipher))
runs_test(bit_cipher)


ciphered_message = ""
for i in range(len(binary_message)):  # szyfrowanie wiadomości
    if (binary_message[i] == '0' and bit_cipher[i] == '0') or (binary_message[i] == '1' and bit_cipher[i] == '1'):  # XOR
        ciphered_message += str(0)
    else:
        ciphered_message += str(1)
print(ciphered_message)
deciphered_message = ""
for i in range(len(binary_message)):  # deszyfrowanie wiadomości
    if (ciphered_message[i] == '0' and bit_cipher[i] == '0') or (ciphered_message[i] == '1' and bit_cipher[i] == '1'):  # XOR
        deciphered_message += str(0)
    else:
        deciphered_message += str(1)
print(deciphered_message)


def binary_to_text(binary_string):  # zamiana binary na text
    char_list = [binary_string[i:i+8] for i in range(0, len(binary_string), 8)]
    text = ''.join(chr(int(char, 2)) for char in char_list)

    return text


end_message = binary_to_text(deciphered_message)
print(end_message)
