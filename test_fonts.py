# Создайте файл test_fonts.py
import os
from django.conf import settings

def check_fonts():
    """Проверка наличия шрифтов"""
    font_paths = [
        os.path.join(settings.BASE_DIR, 'static', 'fonts', 'arial.ttf'),
        os.path.join(settings.BASE_DIR, 'static', 'fonts', 'DejaVuSans.ttf'),
        os.path.join(settings.BASE_DIR, 'crm', 'static', 'fonts', 'arial.ttf'),
        os.path.join(settings.BASE_DIR, 'crm', 'static', 'fonts', 'DejaVuSans.ttf'),
    ]
    
    for font_path in font_paths:
        if os.path.exists(font_path):
            print(f"✓ Найден шрифт: {font_path} ({os.path.getsize(font_path)} байт)")
        else:
            print(f"✗ Не найден: {font_path}")
    
    # Проверка структуры
    fonts_dir = os.path.join(settings.BASE_DIR, 'static', 'fonts')
    if os.path.exists(fonts_dir):
        print(f"\nСодержимое папки {fonts_dir}:")
        for f in os.listdir(fonts_dir):
            print(f"  - {f}")

# Запустите в Django shell
# python manage.py shell
# >>> from test_fonts import check_fonts
# >>> check_fonts()