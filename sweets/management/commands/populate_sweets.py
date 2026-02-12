from django.core.management.base import BaseCommand
from sweets.models import Sweet

class Command(BaseCommand):
    help = 'Populate the database with sample sweets data'

    def handle(self, *args, **options):
        # Sample sweets data
        sweets_data = [
            {'name': 'Anjeer Roll', 'category': 'Dry Fruit', 'price': 150.00, 'quantity': 50, 'image': 'sweets/anjeer_roll.png'},
            {'name': 'Badam Barfi', 'category': 'Barfi', 'price': 200.00, 'quantity': 30, 'image': 'sweets/badam_barfi.png'},
            {'name': 'Balushahi', 'category': 'Fried Sweet', 'price': 120.00, 'quantity': 40, 'image': 'sweets/balushahi.png'},
            {'name': 'Basundi', 'category': 'Milk Sweet', 'price': 180.00, 'quantity': 25, 'image': 'sweets/basundi.png'},
            {'name': 'Chhena Poda', 'category': 'Cheese Sweet', 'price': 250.00, 'quantity': 20, 'image': 'sweets/chhena_poda.png'},
            {'name': 'Chocolate Burfi', 'category': 'Barfi', 'price': 220.00, 'quantity': 35, 'image': 'sweets/chocolate_burfi.png'},
            {'name': 'Dry Fruit Laddu', 'category': 'Laddu', 'price': 160.00, 'quantity': 45, 'image': 'sweets/dry_fruit_laddu.png'},
            {'name': 'Gajar Halwa', 'category': 'Halwa', 'price': 140.00, 'quantity': 30, 'image': 'sweets/gajar_halwa.png'},
            {'name': 'Gulab Jamun', 'category': 'Dumpling', 'price': 100.00, 'quantity': 60, 'image': 'sweets/gulab_jamun.png'},
            {'name': 'Jalebi', 'category': 'Fried Sweet', 'price': 80.00, 'quantity': 70, 'image': 'sweets/jalebi.png'},
            {'name': 'Kaju Katli', 'category': 'Barfi', 'price': 300.00, 'quantity': 25, 'image': 'sweets/kaju_katli.png'},
            {'name': 'Kalakand', 'category': 'Milk Sweet', 'price': 190.00, 'quantity': 35, 'image': 'sweets/kalakand.png'},
            {'name': 'Kheer', 'category': 'Rice Pudding', 'price': 130.00, 'quantity': 40, 'image': 'sweets/kheer.png'},
            {'name': 'Kulfi', 'category': 'Ice Cream', 'price': 90.00, 'quantity': 50, 'image': 'sweets/kulfi.png'},
            {'name': 'Lassi', 'category': 'Drink', 'price': 60.00, 'quantity': 80, 'image': 'sweets/lassi.png'},
            {'name': 'Moong Dal Halwa', 'category': 'Halwa', 'price': 170.00, 'quantity': 30, 'image': 'sweets/moong_dal_halwa.png'},
            {'name': 'Motichoor Laddu', 'category': 'Laddu', 'price': 140.00, 'quantity': 45, 'image': 'sweets/motichoor_laddu.png'},
            {'name': 'Mysore Pak', 'category': 'Pak', 'price': 210.00, 'quantity': 25, 'image': 'sweets/mysore_pak.png'},
            {'name': 'Peda', 'category': 'Milk Sweet', 'price': 110.00, 'quantity': 55, 'image': 'sweets/peda.png'},
            {'name': 'Puran Poli', 'category': 'Flatbread', 'price': 160.00, 'quantity': 35, 'image': 'sweets/puran_poli.png'},
        ]

        for sweet_data in sweets_data:
            sweet, created = Sweet.objects.get_or_create(
                name=sweet_data['name'],
                defaults=sweet_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created sweet: {sweet.name}'))
            else:
                self.stdout.write(f'Sweet already exists: {sweet.name}')

        self.stdout.write(self.style.SUCCESS('Successfully populated sweets data'))
