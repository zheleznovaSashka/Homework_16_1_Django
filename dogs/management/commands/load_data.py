from django.core.management.base import BaseCommand
from django.core.management import call_command


class Command(BaseCommand):
    help = 'Load initial data (fixtures) for the application'

    def handle(self, *args, **kwargs):
        self.stdout.write('🔄 Loading fixtures...')

        fixtures = [
            'breeds',
            'dogs',
            'users'
        ]

        for fixture in fixtures:
            try:
                call_command('loaddata', fixture)
                self.stdout.write(f'✅ {fixture} loaded')
            except Exception as e:
                self.stdout.write(f'❌ Error loading {fixture}: {e}')

        self.stdout.write('✅ All fixtures loaded!')