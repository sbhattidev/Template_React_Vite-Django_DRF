from rest_framework import serializers
from .models import First

class FirstSerializer(serializers.ModelSerializer):
    class Meta:
        model = First
        fields = '__all__'
