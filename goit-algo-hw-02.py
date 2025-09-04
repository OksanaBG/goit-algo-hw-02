import time
import random
from queue import Queue

# створюємо чергу заявок
request_queue = Queue()
# лічильник заявок
request_id = 0  

def generate_request():
    """Генерує нову заявку та додає її в чергу"""
    global request_id
    request_id += 1
    request = f"Заявка #{request_id}"
    request_queue.put(request)
    print(f"[+] Створено {request}")

def process_request():
    """Обробляє заявку з черги"""
    if not request_queue.empty():
        request = request_queue.get()
        print(f"[✔] Обробка {request}...")
        # імітуємо час обробки
        time.sleep(random.uniform(0.5, 1.5))
        print(f"[✓] {request} оброблено")
    else:
        print("[!] Черга порожня, нема що обробляти")

def main():
    print("=== Система обробки заявок ===")
    print("Натисніть Ctrl+C для виходу")
    try:
        while True:
            # генеруємо нову заявку з імовірністю
            # ~70% шанс створення нової заявки
            if random.random() < 0.7:   
                generate_request()
            # обробка заявки
            process_request()
            # пауза між циклами
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n[!] Програма завершена користувачем.")

if __name__ == "__main__":
    main()
