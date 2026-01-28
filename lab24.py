import os
from pathlib import Path


def count_lines_in_files(directory: str, extension: str) -> int:
    """
    Подсчитывает количество строк во всех файлах с заданным расширением в директории.
    
    Args:
        directory: Путь к директории
        extension: Расширение файлов (например, '.py', '.txt')
    
    Returns:
        Общее количество строк
    """
    total_lines = 0
    dir_path = Path(directory)
    
    if not dir_path.exists():
        print(f"Директория '{directory}' не существует")
        return 0
    
    for file_path in dir_path.rglob(f"*{extension}"):
        if file_path.is_file():
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    lines = len(f.readlines())
                    total_lines += lines
                    print(f"{file_path}: {lines} строк")
            except Exception as e:
                print(f"Ошибка чтения {file_path}: {e}")
    
    return total_lines


if __name__ == "__main__":
    # Использование переменных окружения
    directory = os.getenv('TARGET_DIR', '.')
    extension = os.getenv('FILE_EXT', '.py')
    
    print(f"Подсчёт строк в файлах *{extension} в директории: {directory}")
    print("-" * 50)
    
    total = count_lines_in_files(directory, extension)
    
    print("-" * 50)
    print(f"Всего строк: {total}")
