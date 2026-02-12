import os
import re
from pathlib import Path
from django.core.management.base import BaseCommand
from django.core.files import File
from sweets.models import Sweet

class Command(BaseCommand):
    help = 'Match local images to Sweet objects with flexible naming'

    def handle(self, *args, **options):
        image_folder = Path(r'C:\Users\Rushi04\Desktop\demo\sweet_shop\sweets_photos')
        sweets = Sweet.objects.all()
        count = 0

        # Extensions to check
        valid_extensions = ['.png', '.jpg', '.jpeg', '.webp']

        for sweet in sweets:
            # 1. Cleaner Naming Logic
            # This turns "Jalebi (Per 100g)" into just "jalebi"
            clean_name = sweet.name.lower()
            clean_name = re.sub(r'\(.*?\)', '', clean_name) # Removes everything inside ( )
            clean_name = clean_name.replace(' ', '_').strip('_').replace('__', '_')

            found_file = None
            
            # 2. Try to find the file with different extensions
            for ext in valid_extensions:
                potential_file = image_folder / f"{clean_name}{ext}"
                if potential_file.exists():
                    found_file = potential_file
                    break

            # 3. Save if found
            if found_file:
                try:
                    with open(found_file, 'rb') as f:
                        sweet.image.save(found_file.name, File(f), save=True)
                    self.stdout.write(self.style.SUCCESS(f'✅ Matched: {found_file.name} to {sweet.name}'))
                    count += 1
                except Exception as e:
                    self.stdout.write(self.style.ERROR(f'❌ Error saving {sweet.name}: {e}'))
            else:
                self.stdout.write(self.style.WARNING(f'❓ Missing: No image found for "{sweet.name}". (Looked for "{clean_name}.png" or ".jpg")'))

        self.stdout.write(self.style.SUCCESS(f'\nFinished! Updated {count} sweets.'))