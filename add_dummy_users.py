import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bookswap.settings')
django.setup()

from users.models import User
from books.models import Book

# Dummy user data
users_data = [
    {'username': 'alice', 'email': 'alice@example.com', 'first_name': 'Alice', 'last_name': 'Smith', 'location': 'Pune', 'favorite_novel': 'Pride and Prejudice', 'favorite_writer': 'Jane Austen', 'books_read': 'To Kill a Mockingbird, 1984, The Great Gatsby', 'currently_reading': 'The Catcher in the Rye'},
    {'username': 'bob', 'email': 'bob@example.com', 'first_name': 'Bob', 'last_name': 'Johnson', 'location': 'Pune', 'favorite_novel': 'The Hobbit', 'favorite_writer': 'J.R.R. Tolkien', 'books_read': 'Harry Potter series, Lord of the Rings', 'currently_reading': 'Dune'},
    {'username': 'charlie', 'email': 'charlie@example.com', 'first_name': 'Charlie', 'last_name': 'Brown', 'location': 'Pune', 'favorite_novel': 'Neuromancer', 'favorite_writer': 'William Gibson', 'books_read': 'Snow Crash, Count Zero', 'currently_reading': 'The Alchemist'},
    {'username': 'diana', 'email': 'diana@example.com', 'first_name': 'Diana', 'last_name': 'Prince', 'location': 'Pune', 'favorite_novel': 'Circe', 'favorite_writer': 'Madeline Miller', 'books_read': 'The Song of Achilles, A Thousand Ships', 'currently_reading': 'Educated'},
    {'username': 'eve', 'email': 'eve@example.com', 'first_name': 'Eve', 'last_name': 'Adams', 'location': 'Pune', 'favorite_novel': 'Sapiens', 'favorite_writer': 'Yuval Noah Harari', 'books_read': '21 Lessons for the 21st Century, Homo Deus', 'currently_reading': 'Atomic Habits'},
    {'username': 'frank', 'email': 'frank@example.com', 'first_name': 'Frank', 'last_name': 'Miller', 'location': 'Pune', 'favorite_novel': 'The Midnight Library', 'favorite_writer': 'Matt Haig', 'books_read': 'How to Stop Time, The Humans', 'currently_reading': 'Becoming'},
    {'username': 'grace', 'email': 'grace@example.com', 'first_name': 'Grace', 'last_name': 'Lee', 'location': 'Pune', 'favorite_novel': 'Where the Crawdads Sing', 'favorite_writer': 'Delia Owens', 'books_read': 'The Four Winds, Educated', 'currently_reading': 'The Silent Patient'},
    {'username': 'henry', 'email': 'henry@example.com', 'first_name': 'Henry', 'last_name': 'Ford', 'location': 'Pune', 'favorite_novel': 'Normal People', 'favorite_writer': 'Sally Rooney', 'books_read': 'Conversations with Friends, Beautiful World, Where Are You', 'currently_reading': 'The Vanishing Half'},
    {'username': 'ivy', 'email': 'ivy@example.com', 'first_name': 'Ivy', 'last_name': 'Green', 'location': 'Pune', 'favorite_novel': 'The Invisible Life of Addie LaRue', 'favorite_writer': 'V.E. Schwab', 'books_read': 'A Darker Shade of Magic, The Ten Thousand Doors of January', 'currently_reading': 'Klara and the Sun'},
    {'username': 'jack', 'email': 'jack@example.com', 'first_name': 'Jack', 'last_name': 'Black', 'location': 'Pune', 'favorite_novel': 'Anxious People', 'favorite_writer': 'Fredrik Backman', 'books_read': 'A Man Called Ove, Beartown', 'currently_reading': 'Shuggie Bain'}
]

genres = ['Fiction', 'Non-Fiction', 'Mystery', 'Romance', 'Sci-Fi', 'Fantasy', 'Biography', 'History', 'Self-Help', 'Horror']
conditions = ['New', 'Like New', 'Good', 'Fair', 'Poor']
book_titles = [
    'The Great Gatsby', 'To Kill a Mockingbird', '1984', 'Pride and Prejudice', 'The Catcher in the Rye',
    'Harry Potter and the Sorcerer\'s Stone', 'The Hobbit', 'Dune', 'The Lord of the Rings', 'Neuromancer',
    'The Alchemist', 'Sapiens', 'Atomic Habits', 'The Midnight Library', 'Educated',
    'The Subtle Art of Not Giving a F*ck', 'Becoming', 'The Four Winds', 'Where the Crawdads Sing', 'The Silent Patient'
]

for user_data in users_data:
    user, created = User.objects.get_or_create(
        username=user_data['username'],
        defaults={
            'email': user_data['email'],
            'first_name': user_data['first_name'],
            'last_name': user_data['last_name'],
            'location': user_data['location'],
            'favorite_novel': user_data['favorite_novel'],
            'favorite_writer': user_data['favorite_writer'],
            'books_read': user_data['books_read'],
            'currently_reading': user_data['currently_reading'],
        }
    )
    if created:
        user.set_password('test123')  # Set a default password
        user.save()
        # Add 2-3 random books for each user
        num_books = random.randint(2, 3)
        for _ in range(num_books):
            title = random.choice(book_titles)
            author = 'Unknown'  # For simplicity
            genre = random.choice(genres)
            condition = random.choice(conditions)
            notes = f'A great {genre.lower()} book'
            Book.objects.create(owner=user, title=title, author=author, genre=genre, condition=condition, notes=notes, available=True)

print('10 dummy users added with profiles and books')
