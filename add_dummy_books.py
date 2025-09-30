import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bookswap.settings')
django.setup()

from books.models import Book
from users.models import User

user = User.objects.get(username='test')
genres = ['Fiction', 'Non-Fiction', 'Mystery', 'Romance', 'Sci-Fi', 'Fantasy', 'Biography', 'History', 'Self-Help', 'Horror']
conditions = ['New', 'Like New', 'Good', 'Fair', 'Poor']
titles_authors = [
    ('The Alchemist', 'Paulo Coelho'),
    ('Sapiens', 'Yuval Noah Harari'),
    ('Atomic Habits', 'James Clear'),
    ('The Midnight Library', 'Matt Haig'),
    ('Educated', 'Tara Westover'),
    ('The Subtle Art of Not Giving a F*ck', 'Mark Manson'),
    ('Becoming', 'Michelle Obama'),
    ('The Four Winds', 'Kristin Hannah'),
    ('Where the Crawdads Sing', 'Delia Owens'),
    ('The Silent Patient', 'Alex Michaelides'),
    ('Circe', 'Madeline Miller'),
    ('Normal People', 'Sally Rooney'),
    ('The Vanishing Half', 'Brit Bennett'),
    ('Such a Fun Age', 'Kiley Reid'),
    ('Transcendent Kingdom', 'Yaa Gyasi'),
    ('The Guest List', 'Lucy Foley'),
    ('Anxious People', 'Fredrik Backman'),
    ('The Invisible Life of Addie LaRue', 'V.E. Schwab'),
    ('Klara and the Sun', 'Kazuo Ishiguro'),
    ('Shuggie Bain', 'Douglas Stuart')
]

for title, author in titles_authors:
    genre = random.choice(genres)
    condition = random.choice(conditions)
    notes = f'A great {genre.lower()} book'
    Book.objects.create(owner=user, title=title, author=author, genre=genre, condition=condition, notes=notes, available=True)

print('20 dummy books added')
