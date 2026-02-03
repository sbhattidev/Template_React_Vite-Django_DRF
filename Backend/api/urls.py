from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import FirstViewSet

router = DefaultRouter()
router.register('Firsts', FirstViewSet)

urlpatterns = [path('', include(router.urls))]
