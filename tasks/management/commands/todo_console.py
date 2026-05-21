import sys
from django.core.management.base import BaseCommand
from tasks.models import Task

class Command(BaseCommand):
    help = 'Консольное управление задачами'

    def handle(self, *args, **options):
        while True:
            print('\n=== МЕНЕДЖЕР ЗАДАЧ ===')
            print('1. Показать все задачи')
            print('2. Добавить задачу')
            print('3. Удалить задачу')
            print('4. Фильтр по приоритету')
            print('5. Выход')
            
            choice = input('Выберите действие: ')

            if choice == '1':
                tasks = Task.objects.all()
                if not tasks:
                    print('Список задач пуст.')
                for t in tasks:
                    print(f'[{t.id}] {t.title} | Статус: {t.status} | Приоритет: {t.priority}')

            elif choice == '2':
                title = input('Название задачи: ')
                priority = input('Приоритет (low/medium/high): ')
                if not title:
                    print('Название не может быть пустым!')
                    continue
                Task.objects.create(title=title, priority=priority)
                print('Задача успешно добавлена!')

            elif choice == '3':
                task_id = input('Введите ID задачи для удаления: ')
                try:
                    task = Task.objects.get(id=task_id)
                    task.delete()
                    print('Задача удалена!')
                except (Task.DoesNotExist, ValueError):
                    print('Задача с таким ID не найдена.')

            elif choice == '4':
                priority = input('Какой приоритет искать (low/medium/high): ')
                tasks = Task.objects.filter(priority=priority)
                if not tasks:
                    print('Задачи с таким приоритетом не найдены.')
                for t in tasks:
                    print(f'[{t.id}] {t.title} | Статус: {t.status}')

            elif choice == '5':
                print('Выход из программы.')
                sys.exit()
            else:
                print('Неверный пункт меню.')