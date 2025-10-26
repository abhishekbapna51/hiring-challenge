# app/app/serializers/output/interaction.py
from rest_framework import serializers
from app.models.interaction import Interaction

class InteractionOutputSerializer(serializers.ModelSerializer):
    class Meta:
        model = Interaction
        fields = ('id', 'initiator', 'receiver', 'phone_number', 'type', 'timestamp', 'metadata')
