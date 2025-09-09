import csv
from django.core.management.base import BaseCommand
from blog.models import Post


class Command(BaseCommand):
    help = 'Importa i post da un file CSV con separatore |'

    def add_arguments(self, parser):
        parser.add_argument('csv_file', type=str, help='Percorso del file CSV')

    def handle(self, *args, **options):
        csv_file = options['csv_file']
        with open(csv_file, newline='', encoding='utf-8') as f:
            reader = csv.reader(f, delimiter='|')
            count = 0
            for emme, row in enumerate(reader):
                Post.objects.create(title=row[0], text=row[1], external_id=emme)
                count += 1
        self.stdout.write(self.style.SUCCESS(f'Importati {count} post'))
