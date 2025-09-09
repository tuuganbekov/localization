from django.urls import path

from .views import TestAPIView, PostListAPIView


urlpatterns = [
    path('test/', TestAPIView.as_view(), name='test'),
    path('posts/', PostListAPIView.as_view(), name='posts'),
]
