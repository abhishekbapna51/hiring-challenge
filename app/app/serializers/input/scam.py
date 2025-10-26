# app/app/serializers/input/scam.py
from rest_framework import serializers
from app.utils import normalize_phone

class CreateScamRecordInputSerializer(serializers.Serializer):
    phone_number = serializers.CharField(required=True, max_length=20, min_length=7)
    description = serializers.CharField(required=False, allow_blank=True)

    def validate_phone_number(self, value):
        normalized = normalize_phone(value)
        if not normalized or len(normalized) != 10:
            raise serializers.ValidationError("Invalid phone number.")
        return normalized
