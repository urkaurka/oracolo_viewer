import json
from pathlib import Path

from django.core.management.base import BaseCommand

from blog.models import Post


class Command(BaseCommand):
    help = 'Importa i post da un file json'

    def add_arguments(self, parser):
        parser.add_argument('json_file', type=str, help='Percorso del file json')

    def handle(self, *args, **options):
        json_file = Path(options['json_file'])
        # Cancella tutti i post esistenti
        Post.objects.all().delete()
        data = json.load(json_file.open())
        for emme, post in enumerate(data):
            Post.objects.create(title=post['title'], text=post['text'], external_id=emme)
        self.stdout.write(self.style.SUCCESS(f'Importati {len(data)} post'))
