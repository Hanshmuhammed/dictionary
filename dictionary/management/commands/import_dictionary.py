import csv
import os
from django.conf import settings
from django.core.management.base import BaseCommand
from dictionary.models import DictionaryWord

class Command(BaseCommand):
    help = "Import dictionary entries from CSV"

    def handle(self, *args, **kwargs):
        csv_path = os.path.join(settings.BASE_DIR, "olam-enml.csv")  # file in project root

        if not os.path.exists(csv_path):
            self.stdout.write(self.style.ERROR(f"CSV file not found at {csv_path}"))
            return

        words = []
        with open(csv_path, encoding="utf-8") as f:
            reader = csv.DictReader(f, delimiter="\t")
            for row in reader:
                words.append(DictionaryWord(
                    english_word=row["english_word"],
                    part_of_speech=row["part_of_speech"],
                    malayalam_definition=row["malayalam_definition"]
                ))

        # Bulk insert all rows at once
        DictionaryWord.objects.bulk_create(words)

        self.stdout.write(self.style.SUCCESS(f"{len(words)} dictionary entries imported successfully"))
