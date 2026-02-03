from rest_framework import viewsets
from .models import First
from .serializers import FirstSerializer

class FirstViewSet(viewsets.ModelViewSet):
    queryset = First.objects.all()
    serializer_class = FirstSerializer
