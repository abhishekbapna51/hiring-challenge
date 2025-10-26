# app/app/api/viewsets/interaction.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from app.models.interaction import Interaction
from app.serializers.output.interaction import InteractionOutputSerializer
from django.db.models import Count
from rest_framework.pagination import PageNumberPagination
from django.db.models import Q

class StandardPagination(PageNumberPagination):
    page_size = 10

class RecentInteractionsView(APIView):
    permission_classes = (IsAuthenticated,)
    authentication_classes = (JWTAuthentication,)

    def get(self, request):
        typ = request.query_params.get('type', None)
        qs = Interaction.objects.filter(Q(initiator=request.user) | Q(receiver=request.user)).order_by('-timestamp')
        if typ:
            qs = qs.filter(type=typ)
        paginator = StandardPagination()
        page = paginator.paginate_queryset(qs, request)
        serializer = InteractionOutputSerializer(page, many=True)
        return paginator.get_paginated_response(serializer.data)

class TopContactsView(APIView):
    permission_classes = (IsAuthenticated,)
    authentication_classes = (JWTAuthentication,)

    def get(self, request):
        n = int(request.query_params.get('n', 5))
        qs = Interaction.objects.filter(initiator=request.user).values('phone_number', 'receiver').annotate(cnt=Count('id')).order_by('-cnt')[:n]
        results = []
        for it in qs:
            results.append({'phone_number': it.get('phone_number'), 'receiver': it.get('receiver'), 'interactions': it.get('cnt')})
        return Response(results)

class SpamReportAggregateView(APIView):
    permission_classes = (IsAuthenticated,)
    authentication_classes = (JWTAuthentication,)

    def get(self, request):
        from_date = request.query_params.get('from')
        to_date = request.query_params.get('to')
        limit = int(request.query_params.get('limit', 50))
        qs = Interaction.objects.filter(type='spam_report')
        if from_date:
            qs = qs.filter(timestamp__gte=from_date)
        if to_date:
            qs = qs.filter(timestamp__lte=to_date)
        agg = qs.values('phone_number').annotate(reports=Count('id')).order_by('-reports')[:limit]
        return Response(list(agg))
