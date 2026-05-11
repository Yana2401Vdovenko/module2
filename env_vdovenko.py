import os

surname = os.getenv("SURNAME")

if surname:
    print(f"Значення системної змінної: {surname}")
else:
    print("Системна змінна SURNAME не знайдена")