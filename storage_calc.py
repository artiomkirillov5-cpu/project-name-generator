# storage_calc.py
# Автор: Кириллов А.И.
# Вариант 21
# Программа запрашивает количество байт и выводит его в КБ, МБ, DEC, BIN, HEX

def main():
    print("=== Калькулятор размеров данных ===")
    try:
        # Запрашиваем количество байт
        bytes_input = input("Введите количество байт: ")
        bytes_value = int(bytes_input)

        if bytes_value < 0:
            print("Ошибка: количество байт не может быть отрицательным.")
            return
        
        # Конвертируем в килобайты и мегабайты
        kilobytes = bytes_value / 1024
        megabytes = kilobytes / 1024
        
        # Выводим результаты
        print("\n" + "=" * 40)
        print(f"Исходное значение: {bytes_value} байт")
        print(f"В килобайтах (КБ): {kilobytes:.2f} КБ")
        print(f"В мегабайтах (МБ): {megabytes:.4f} МБ")
        print("\nПредставление в разных системах счисления:")
        print(f"DEC (десятичное): {bytes_value}")
        print(f"BIN (двоичное): {bin(bytes_value)}")
        print(f"HEX (шестнадцатеричное): {hex(bytes_value)}")
        
    except ValueError:
        print("Ошибка: введите целое число.")
    except Exception as e:
        print(f"Произошла ошибка: {e}")
main()