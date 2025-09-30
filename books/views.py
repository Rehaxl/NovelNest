from rest_framework import generics, status, serializers
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from django.shortcuts import get_object_or_404
from django.db.models import Q
from .models import Book, SwapRequest, Message
from .serializers import BookSerializer, SwapRequestSerializer, MessageSerializer

class BookListCreateView(generics.ListCreateAPIView):
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Book.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class BookDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Book.objects.filter(owner=self.request.user)

class AvailableBooksView(generics.ListAPIView):
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Book.objects.filter(available=True).exclude(owner=self.request.user)

class SwapRequestListCreateView(generics.ListCreateAPIView):
    serializer_class = SwapRequestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return SwapRequest.objects.filter(from_user=self.request.user) | SwapRequest.objects.filter(to_user=self.request.user)

    def perform_create(self, serializer):
        book = get_object_or_404(Book, id=self.request.data['book'], available=True)
        if book.owner == self.request.user:
            raise serializers.ValidationError("Cannot request your own book.")
        serializer.save(from_user=self.request.user, to_user=book.owner, book=book)

class SwapRequestDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = SwapRequestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return SwapRequest.objects.filter(to_user=self.request.user)

class MessageListCreateView(generics.ListCreateAPIView):
    serializer_class = MessageSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        queryset = Message.objects.filter(sender=user) | Message.objects.filter(receiver=user)
        swap_request_id = self.request.query_params.get('swap_request')
        if swap_request_id:
            queryset = queryset.filter(swap_request_id=swap_request_id)
        since = self.request.query_params.get('since')
        if since:
            from django.utils.dateparse import parse_datetime
            since_dt = parse_datetime(since)
            if since_dt:
                queryset = queryset.filter(timestamp__gt=since_dt)
        return queryset.order_by('timestamp')

    def perform_create(self, serializer):
        user = self.request.user
        swap_request_id = self.request.data.get('swap_request')
        if swap_request_id:
            swap_request = get_object_or_404(SwapRequest, id=swap_request_id, status='accepted')
            receiver = swap_request.to_user if swap_request.from_user == user else swap_request.from_user
            serializer.save(sender=user, receiver=receiver, swap_request=swap_request)
        else:
            serializer.save(sender=user)

class ChatListView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # This view doesn't use a model queryset directly, but we can override list method
        pass

    def list(self, request, *args, **kwargs):
        user = request.user
        # Get all accepted swap requests involving the user
        swap_requests = SwapRequest.objects.filter(
            Q(from_user=user) | Q(to_user=user),
            status='accepted'
        ).select_related('from_user', 'to_user', 'book')

        chats = []
        for req in swap_requests:
            other_user = req.to_user if req.from_user == user else req.from_user
            last_message = Message.objects.filter(swap_request=req).order_by('-timestamp').first()
            unread_count = Message.objects.filter(swap_request=req, receiver=user, read=False).count()
            chats.append({
                'swap_request_id': req.id,
                'other_user_id': other_user.id,
                'other_user_username': other_user.username,
                'book_title': req.book.title,
                'last_message': last_message.content if last_message and last_message.content else 'File' if last_message and last_message.file else 'Video' if last_message and last_message.video else 'Location' if last_message and last_message.location else 'No messages yet',
                'last_message_time': last_message.timestamp if last_message else req.created_at,
                'unread_count': unread_count,
            })

        return Response(chats)
