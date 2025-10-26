# app/app/serializers/input/contact.py
from rest_framework import serializers
from app.utils import normalize_phone

class CreateContactInputSerializer(serializers.Serializer):
    first_name = serializers.CharField(required=True, max_length=30)
    last_name = serializers.CharField(required=False, allow_blank=True, max_length=30)
    # allow international-ish input, will be normalized in validator
    phone_number = serializers.CharField(required=True, max_length=20, min_length=7)

    def validate_phone_number(self, value):
        """
        Normalize phone (strip non-digits, keep last 10 digits).
        Returns normalized phone (10 digits) or raises ValidationError.
        """
        normalized = normalize_phone(value)
        if not normalized or len(normalized) != 10:
            raise serializers.ValidationError("Invalid phone number.")
        return normalized
