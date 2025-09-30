from rest_framework import serializers
from .models import Book, SwapRequest, Message

class BookSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = Book
        fields = '__all__'

class SwapRequestSerializer(serializers.ModelSerializer):
    from_user = serializers.ReadOnlyField(source='from_user.username')
    to_user = serializers.ReadOnlyField(source='to_user.username')
    book_title = serializers.ReadOnlyField(source='book.title')
    book_author = serializers.ReadOnlyField(source='book.author')
    from_user_id = serializers.ReadOnlyField(source='from_user.id')
    to_user_id = serializers.ReadOnlyField(source='to_user.id')

    class Meta:
        model = SwapRequest
        fields = '__all__'

class MessageSerializer(serializers.ModelSerializer):
    sender = serializers.ReadOnlyField(source='sender.username')
    receiver = serializers.ReadOnlyField(source='receiver.username')
    sender_id = serializers.ReadOnlyField(source='sender.id')
    receiver_id = serializers.ReadOnlyField(source='receiver.id')

    class Meta:
        model = Message
        fields = '__all__'
