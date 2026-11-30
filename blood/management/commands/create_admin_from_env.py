
import os

from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth import get_user_model


class Command(BaseCommand):
    help = "Create a Django superuser from Render environment variables."

    def handle(self, *args, **options):
        username = os.getenv("ADMIN_USERNAME")
        email = os.getenv("ADMIN_EMAIL")
        password = os.getenv("ADMIN_PASSWORD")

        if not all([username, email, password]):
            self.stdout.write("Admin bootstrap skipped: credentials not configured.")
            return

        User = get_user_model()
        username_field = User.USERNAME_FIELD
        email_field = User.get_email_field_name()

        lookup = {username_field: username}
        user = User.objects.filter(**lookup).first()

        if user:
            self.stdout.write(
                self.style.WARNING("This admin username already exists.")
            )
            return

        create_fields = dict(lookup)
        if email_field and email_field != username_field:
            create_fields[email_field] = email

        User.objects.create_superuser(**create_fields, password=password)

        self.stdout.write(
            self.style.SUCCESS("Admin account created successfully.")
        )
