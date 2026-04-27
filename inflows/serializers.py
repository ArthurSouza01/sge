from rest_framework import serializers
from .models import Inflows


class SerializerInflow(serializers.ModelSerializer):

    class Meta:
        model = Inflows
        fields = '__all__'
