import re
import io

def analyze_log(log_content):
    error_pattern = re.compile(r'.*ERROR.*', re.IGNORECASE)
    errors = []
    total_lines = 0

    for line in log_content.splitlines():
        total_lines += 1
        if error_pattern.match(line):
            errors.append(line.strip())

    return total_lines, errors

def main():
    # Пример лога (в реальном приложении можно читать из файла)
    sample_log = """INFO: Server started at 10:00
ERROR: Connection failed
INFO: User logged in
ERROR: Database timeout
WARNING: High CPU usage
ERROR: Invalid input detected"""

    print("Анализатор логов")
    print("Пример лога:")
    print(sample_log)
    print("\nРезультаты анализа:")
    
    total_lines, errors = analyze_log(sample_log)
    print(f"Всего строк: {total_lines}")
    print(f"Количество ошибок: {len(errors)}")
    if errors:
        print("Найденные ошибки:")
        for error in errors:
            print(f"  {error}")
    else:
        print("Ошибки не найдены.")

if __name__ == "__main__":
    main()
