# app/app/api/router/interaction.py
from django.urls import path
from app.api.viewsets.interaction import RecentInteractionsView, TopContactsView, SpamReportAggregateView

urlpatterns = [
    path('interactions/recent', RecentInteractionsView.as_view(), name='interactions-recent'),
    path('interactions/top', TopContactsView.as_view(), name='interactions-top'),
    path('interactions/spam/aggregate', SpamReportAggregateView.as_view(), name='interactions-spam-aggregate'),
]
