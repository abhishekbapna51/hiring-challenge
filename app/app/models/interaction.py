# app/app/models/interaction.py
from app.models import TimeStampModelMixin
from django.db import models
import uuid

class Interaction(TimeStampModelMixin):
    INTERACTION_TYPES = (
        ('call', 'Call'),
        ('message', 'Message'),
        ('spam_report', 'Spam Report'),
    )

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    initiator = models.ForeignKey('User', on_delete=models.CASCADE, related_name='initiated_interactions')
    receiver = models.ForeignKey('User', on_delete=models.SET_NULL, related_name='received_interactions', null=True, blank=True)
    phone_number = models.CharField(max_length=10, null=True, blank=True)
    type = models.CharField(max_length=20, choices=INTERACTION_TYPES)
    timestamp = models.DateTimeField(auto_now_add=True)
    metadata = models.JSONField(default=dict, blank=True)

    class Meta:
        ordering = ['-timestamp']
