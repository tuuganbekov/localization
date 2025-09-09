from rest_framework.generics import GenericAPIView, ListAPIView
from rest_framework.response import Response

from system_messages import SYSTEM_ERROR, SUCCESS_MSG
from .models import Post
from .serializers import PostModelSerializer


class TestAPIView(GenericAPIView):
    def get(self, request):
        return Response({"message": SUCCESS_MSG})


class PostListAPIView(ListAPIView):
    queryset = Post.objects.all()
    serializer_class = PostModelSerializer
