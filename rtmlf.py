import re
from tkinter import Tk, Button, Label, filedialog, scrolledtext, messagebox

# Словарь переводов (RTML -> HTML)
RTML_TO_HTML = {
    'яртр': 'html', 'заголовок': 'head', 'тело': 'body',
    'артикль': 'article', 'раздел': 'section', 'навигационный_блок': 'nav',
    'боковая_панель': 'aside', 'нижний_колонтитул': 'footer',
    'абзац': 'p', 'заголовок1': 'h1', 'заголовок2': 'h2', 'заголовок3': 'h3',
    'заголовок4': 'h4', 'заголовок5': 'h5', 'заголовок6': 'h6',
    'ссылка': 'a', 'картинка': 'img', 'мета': 'meta', 'связь': 'link',
    'скрипт': 'script', 'таблица': 'table', 'строка_таблицы': 'tr',
    'ячейка_заголовка': 'th', 'ячейка_данных': 'td', 'неупорядоченный_список': 'ul',
    'упорядоченный_список': 'ol', 'элемент_списка': 'li', 'деление': 'div',
    'промежуток': 'span', 'сильное_выделение': 'strong', 'курсив': 'em',
    'подчёркнутый': 'u', 'зачёркнутый': 's',

    # Атрибуты
    'идентификатор': 'id', 'класс': 'class', 'якорь': 'href',
    'источник': 'src', 'альт': 'alt', 'название': 'title', 'тип': 'type',
    'содержимое': 'content', 'кодировка': 'charset', 'стиль': 'style',
    'данные': 'data'
}

# Функция компиляции
def rtml_to_html(rtml_code):
    # 1. Замена <!Документ rtml> на <!DOCTYPE html>
    html_code = rtml_code.replace('<!Документ rtml>', '<!DOCTYPE html>')

    # 2. Замена атрибутов (сохраняем = и кавычки)
    html_code = re.sub(
        r'(\w+)=(["\'])',
        lambda m: f'{RTML_TO_HTML.get(m.group(1), m.group(1))}={m.group(2)}',
        html_code
    )

    # 3. Самозакрывающиеся теги
    html_code = re.sub(
        r'<(\w+)([^>]*)/>',
        lambda m: f'<{RTML_TO_HTML.get(m.group(1), m.group(1))}{m.group(2)} />',
        html_code
    )

    # 4. Открывающие теги
    html_code = re.sub(
        r'<(\w+)([^>]*)>',
        lambda m: f'<{RTML_TO_HTML.get(m.group(1), m.group(1))}{m.group(2)}>',
        html_code
    )

    # 5. Закрывающие теги
    html_code = re.sub(
        r'</(\w+)>',
        lambda m: f'</{RTML_TO_HTML.get(m.group(1), m.group(1))}>',
        html_code
    )

    return html_code

# Функция для выбора файла и компиляции
def choose_file_and_compile():
    file_path = filedialog.askopenfilename(
        filetypes=[("RTML files", "*.rtml"), ("All files", "*.*")]
    )

    if not file_path:
        return

    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            rtml_content = file.read()
    except Exception as e:
        output_area.delete("1.0", "end")
        output_area.insert("1.0", f"Ошибка при чтении файла:\n{e}")
        return

    html_result = rtml_to_html(rtml_content)
    output_area.delete("1.0", "end")
    output_area.insert("1.0", html_result)

# Функция копирования в буфер обмена (используем встроенный метод Tkinter)
def copy_to_clipboard():
    result_text = output_area.get("1.0", "end-1c")
    root.clipboard_clear()  # Очищаем буфер обмена
    root.clipboard_append(result_text)  # Добавляем текст в буфер
    root.update()  # Обновляем буфер обмена
    messagebox.showinfo("Успех", "Код скопирован в буфер обмена!")

# Создаём окно
root = Tk()
root.title("RTML Compiler - Загрузка файла")
root.geometry("800x600")

# Кнопка выбора файла
Button(root, text="Выбрать файл .rtml", command=choose_file_and_compile).pack(pady=5)

# Кнопка копирования
Button(root, text="Копировать в буфер обмена", command=copy_to_clipboard, bg="lightgreen").pack(pady=5)

# Поле вывода результата (сюда можно копировать)
Label(root, text="Результат компиляции (HTML):", font=("Arial", 10, "bold")).pack()
output_area = scrolledtext.ScrolledText(root, height=20, width=100, wrap='word')
output_area.pack(padx=10, pady=5, fill='both', expand=True)

root.mainloop()
