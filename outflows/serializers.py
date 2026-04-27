from rest_framework import serializers
from .models import Outflows


class OutflowsSerializer(serializers.ModelSerializer):

    class Meta:
        model = Outflows
        fields = '__all__'
