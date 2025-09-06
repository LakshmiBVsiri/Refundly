
from django.core.management.base import BaseCommand
from django.core import serializers
from django.conf import settings
import json, os

class Command(BaseCommand):
    help = 'Load sample data from backend/sample_data.json'
    def handle(self, *args, **options):
        path = os.path.join(settings.BASE_DIR, 'sample_data.json')
        if not os.path.exists(path):
            self.stdout.write('sample_data.json not found')
            return
        with open(path) as f:
            objs = json.load(f)
        from django.core.serializers import deserialize
        for obj in objs:
            model = '%s.%s' % (obj['model'].split('.')[0], obj['model'].split('.')[1])
        # Simple: use loaddata instead
        os.system(f'python manage.py loaddata {path}')
        self.stdout.write('Loaded sample data (if fixtures valid)')
