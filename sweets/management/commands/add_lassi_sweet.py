from django.core.management.base import BaseCommand
from sweets.models import Sweet

class Command(BaseCommand):
    help = 'Add Lassi sweet to the database'

    def handle(self, *args, **options):
        # Check if Lassi already exists
        if Sweet.objects.filter(name__iexact='Lassi').exists():
            self.stdout.write(self.style.WARNING('Lassi sweet already exists in the database.'))
            return

        # Create Lassi sweet
        lassi = Sweet.objects.create(
            name='Lassi',
            category='Beverage',
            price=50.00,
            quantity=20
        )

        self.stdout.write(self.style.SUCCESS(f'Successfully added Lassi sweet: {lassi.name}'))
