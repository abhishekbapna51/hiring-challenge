# app/app/serializers/input/interaction.py
from rest_framework import serializers

class CreateInteractionInputSerializer(serializers.Serializer):
    phone_number = serializers.CharField(required=True)
    type = serializers.ChoiceField(choices=['call', 'message', 'spam_report'])
    metadata = serializers.JSONField(required=False)
