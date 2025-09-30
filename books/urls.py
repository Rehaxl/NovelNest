from django.urls import path
from .views import (
    BookListCreateView, BookDetailView, AvailableBooksView,
    SwapRequestListCreateView, SwapRequestDetailView,
    MessageListCreateView, ChatListView
)

urlpatterns = [
    path('books/', BookListCreateView.as_view(), name='book-list-create'),
    path('books/<int:pk>/', BookDetailView.as_view(), name='book-detail'),
    path('available-books/', AvailableBooksView.as_view(), name='available-books'),
    path('swap-requests/', SwapRequestListCreateView.as_view(), name='swap-request-list-create'),
    path('swap-requests/<int:pk>/', SwapRequestDetailView.as_view(), name='swap-request-detail'),
    path('messages/', MessageListCreateView.as_view(), name='message-list-create'),
    path('chats/', ChatListView.as_view(), name='chat-list'),
]
