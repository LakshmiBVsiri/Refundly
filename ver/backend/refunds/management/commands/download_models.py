
from django.core.management.base import BaseCommand
from refunds.ai_engine import download_text_model, download_image_model
class Command(BaseCommand):
    help = 'Download AI models (text + image) to local cache'

    def handle(self, *args, **options):
        self.stdout.write('Downloading text model...')
        t = download_text_model()
        self.stdout.write('Text model downloaded: %s' % t)
        self.stdout.write('Downloading image model...')
        i = download_image_model()
        self.stdout.write('Image model downloaded: %s' % i)
