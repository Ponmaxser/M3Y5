from django.core.management.base import BaseCommand
from school.models import Subject


class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        name = input("Назва предмету:")
        description = input("Опис:")
        if Subject.objects.filter(name=name).exists():
            self.stdout.write("Такий предмет вже існує.")
            return
        Subject.objects.create(
            name=name,
            description=description
        )
        self.stdout.write("Предмет успішно додано!")