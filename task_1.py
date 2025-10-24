# =========================
# Складання розкладу (Set Cover, Greedy + tie by age)
# =========================

from dataclasses import dataclass, field
from typing import Set, List, Optional


# Визначення класу Teacher
@dataclass
class Teacher:
    first_name: str
    last_name: str
    age: int
    email: str
    can_teach_subjects: Set[str]
    # сюди запишемо призначені предмети (перетин з ще не покритими)
    assigned_subjects: Set[str] = field(default_factory=set)

    def copy_shallow(self) -> "Teacher":
        # допоміжний метод, щоб не псувати оригінальні об'єкти
        return Teacher(
            first_name=self.first_name,
            last_name=self.last_name,
            age=self.age,
            email=self.email,
            can_teach_subjects=set(self.can_teach_subjects),
            assigned_subjects=set(),
        )


def create_schedule(subjects: Set[str], teachers: List[Teacher]) -> Optional[List[Teacher]]:
    """
    Жадібно обираємо викладача, що покриває найбільше з непокритих предметів.
    За рівності — обираємо молодшого за віком.
    Повертаємо список призначених викладачів з полем assigned_subjects.
    Якщо покрити все неможливо — повертаємо None.
    """
    uncovered = set(subjects)
    # працюватимемо з копіями викладачів
    pool = [t.copy_shallow() for t in teachers]
    schedule: List[Teacher] = []

    while uncovered:
        # оцінюємо, скільки нових предметів може накрити кожен викладач
        best = None
        best_covers = 0

        for t in pool:
            can_cover_now = len(t.can_teach_subjects & uncovered)
            if can_cover_now > best_covers:
                best = t
                best_covers = can_cover_now
            elif can_cover_now == best_covers and can_cover_now > 0 and best is not None:
                # tie-breaker: молодший вік
                if t.age < best.age:
                    best = t
                    best_covers = can_cover_now

        # якщо ніхто не покриває жодного нового предмета — провал
        if best is None or best_covers == 0:
            return None

        # призначаємо best на саме ті предмети, які ще не покриті
        assigned = best.can_teach_subjects & uncovered
        best.assigned_subjects |= assigned
        uncovered -= assigned
        schedule.append(best)

        # видаляємо призначеного з пулу (щоб не обирати повторно)
        pool = [t for t in pool if t is not best]

    return schedule


if __name__ == '__main__':
    # Множина предметів
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}

    # Створення списку викладачів
    teachers = [
        Teacher("Олександр", "Іваненко", 45, "o.ivanenko@example.com", {"Математика", "Фізика"}),
        Teacher("Марія", "Петренко", 38, "m.petrenko@example.com", {"Хімія"}),
        Teacher("Сергій", "Коваленко", 50, "s.kovalenko@example.com", {"Інформатика", "Математика"}),
        Teacher("Наталія", "Шевченко", 29, "n.shevchenko@example.com", {"Біологія", "Хімія"}),
        Teacher("Дмитро", "Бондаренко", 35, "d.bondarenko@example.com", {"Фізика", "Інформатика"}),
        Teacher("Олена", "Гриценко", 42, "o.grytsenko@example.com", {"Біологія"}),
    ]

    # Виклик функції створення розкладу
    schedule = create_schedule(subjects, teachers)

    # Виведення розкладу
    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(sorted(teacher.assigned_subjects))}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")