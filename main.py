import os

class NotesManager:
    def __init__(self, folder: str = 'notes'):
        self.folder = folder
        if not os.path.exists(self.folder):
            os.mkdir(self.folder)

    def _note_path(self, title: str) -> str:
        title = title.strip()
        if not title:
            raise ValueError('Название заметки не может быть пустым.')

        bad_chars = ["/", "\\", ":", "*", "?", '"', "<", ">", "|"]
        for ch in bad_chars:
            if ch in title:
                raise ValueError("Название заметки содержит запрещённые символы.")

        return os.path.join(self.folder, f'{title}.txt')

    def add_notes(self, title: str, text: str) -> None:
        try:
            path = self._note_path(title)
            with open(path, 'w') as f:
                f.write(text)
            print(f'Заметка {title} сохранена.')
        except OSError:
            print('Проблема с файлом')
        except ValueError:
            print('Неправильное название заметки')

    def list_notes(self):
        try:
            files = os.listdir(self.folder)
            notes = []
            for f in files:
                if f.endswith('.txt'):
                    notes.append(f)

            if not notes:
                print("Заметок нет.")
                return

            print('Список всех заметок:')
            for i, filename in enumerate(notes, start=1):
                print(f'{i}. {filename[:-4]}')
        except OSError as e:
            print(f'Ошибка при чтении папки: {e}')

    def read_notes(self, title: str) -> None:
        try:
            path = self._note_path(title)
            if not os.path.exists(path):
                print(f'Заметка {title} не найдена.')
                return

            with open(path, 'r') as f:
                content = f.read()

            print(f"Название файла: {title}")
            print(content if content else "(пусто)")

        except (OSError, ValueError) as e:
            print(f"Не удалось прочитать заметку: {e}")

    def delete_note(self, title: str) -> None:
        try:
            path = self._note_path(title)
            if not os.path.exists(path):
                print(f'Заметка не найдена')
                return

            os.remove(path)
            print(f'Заметка {title} удалена.')
        except (OSError, ValueError) as e:
            print(f'Не удалось удалить заметку')

    def clear_notes(self) -> None:
        try:
            files = os.listdir(self.folder)

            notes = []
            for f in files:
                if f.endswith('.txt'):
                    notes.append(f)

            if not notes:
                print('Нечего удалять')
                return

            deleted = 0
            for filename in notes:
                path = os.path.join(self.folder, filename)
                if os.path.isfile(path):
                    os.remove(path)
                    deleted += 1
            print(f'Готово. Удалено заметок {deleted}')
        except OSError as e:
            print(f'Не удалось очистить заметки: {e}')

def menu():
    manager = NotesManager('notes')

    actions = {
        '1': 'Создать/перезаписать заметку',
        '2': 'Показать список заметок',
        '3': 'Прочитать заметку',
        '4': 'Удалить заметку',
        '5': 'Удалить все заметки',
        '0': 'Выход'
    }

    while True:
        print('Менеджер задач: ')
        for k in sorted(actions.keys()):
            print(f'{k}. {actions[k]}')

        choice = input('Выберите действие: ').strip()

        if choice == '1':
            title = input("Название заметки: ")
            print("Введите текст заметки. Чтобы закончить ввод, напишите строку: END")
            lines = []
            while True:
                line = input()
                if line == "END":
                    break
                lines.append(line)
            text = "\n".join(lines)
            manager.add_notes(title, text)

        elif choice == '2':
            manager.list_notes()

        elif choice == "3":
            title = input("Название заметки для чтения: ")
            manager.read_notes(title)

        elif choice == "4":
            title = input("Название заметки для удаления: ")
            manager.delete_note(title)

        elif choice == "5":
            confirm = input("Точно удалить ВСЕ заметки? (да/нет): ").strip().lower()
            if confirm == "да":
                manager.clear_notes()
            else:
                print("Ок, отменено.")

        elif choice == "0":
            print("👋 Выход.")
            break

        else:
            print("Неизвестная команда. Попробуйте ещё раз.")

if __name__ == "__main__":
    menu()