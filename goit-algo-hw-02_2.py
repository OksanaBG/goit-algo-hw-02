from collections import deque

def is_palindrome(s: str) -> bool:
    """
    Перевіряє, чи є рядок паліндромом.
    - Використовує deque
    - Працює з рядками парної та непарної довжини
    - Ігнорує регістр і пробіли
    """
    normalized = ''.join(ch.lower() for ch in s if not ch.isspace())
    dq = deque(normalized)

    while len(dq) > 1:
        if dq.popleft() != dq.pop():
            return False
    return True


if __name__ == "__main__":
    user_input = input("Введіть рядок для перевірки: ")
    if is_palindrome(user_input):
        print("Це паліндром ✅")
    else:
        print("Це не паліндром ❌")
