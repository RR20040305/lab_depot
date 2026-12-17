from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission


class Command(BaseCommand):
    help = "Создаёт группу 'Менеджеры выдач' и назначает ей права на Issue."

    def handle(self, *args, **options):
        group, created = Group.objects.get_or_create(name="Менеджеры выдач")
        codenames = [
            "view_issue",
            "change_issue",
            "cancel_issue",
            "manage_any_issue",
            "view_all_issues",
        ]
        perms = Permission.objects.filter(
            codename__in=codenames,
            content_type__app_label="issues",
        )
        group.permissions.set(perms)
        self.stdout.write(
            self.style.SUCCESS(
                f"Группа '{group.name}' {'создана' if created else 'обновлена'}, "
                f"прав: {perms.count()}"
            )
        )
