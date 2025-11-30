import sys
import os

# Добавляем обе папки в путь
sys.path.insert(0, os.path.dirname(__file__))  # корень проекта
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
