keypad = {
    '2': 'ABC', '3': 'DEF', '4': 'GHI', '5': 'JKL',
    '6': 'MNO', '7': 'PQRS', '8': 'TUV', '9': 'WXYZ'
}

def keypad_words(num, word=""):
    if not num:
        print(word)
        return
    for ch in keypad[num[0]]:
        keypad_words(num[1:], word + ch)

def hanoi(n, source, target, spare):
    if n == 0:
        return
    hanoi(n-1, source, spare, target)
    print(source, "->", target)
    hanoi(n-1, spare, target, source)

print("Keypad Words:")
keypad_words("23")

print("\nTower of Hanoi:")
hanoi(3, "A", "C", "B")