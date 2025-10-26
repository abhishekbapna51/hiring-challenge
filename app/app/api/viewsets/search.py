# app/app/api/viewsets/search.py
from rest_framework.response import Response
from app.models.user import User
from app.models.contact import Contact
from django.db.models import Q
from app.serializers import output
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from app.utils import normalize_phone
from rest_framework.pagination import PageNumberPagination

class StandardPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100

def get_query_type(query):
    if query is None:
        return None
    q = query.strip()
    if q == '':
        return None
    if q[0].isdigit():
        return 'phone_number'
    return 'name'

class SearchView(APIView):
    permission_classes = (IsAuthenticated,)
    authentication_classes = (JWTAuthentication,)
    output_serializer_class = output.SearchOutputSerializer
    pagination_class = StandardPagination

    def get(self, request):
        query = request.query_params.get('q', None)
        if not query:
            return Response({'error': 'Search query is required.'}, status=400)
        qtype = get_query_type(query)
        paginator = self.pagination_class()
        results = []
        if qtype == 'phone_number':
            phone = normalize_phone(query)
            if not phone:
                return Response({'results': []})
            users = list(User.objects.filter(phone_number=phone))
            contacts = list(Contact.objects.filter(phone_number=phone).exclude(phone_number__in=[u.phone_number for u in users]))
            results = users + contacts
        else:
            user_starts = list(User.objects.filter(Q(first_name__istartswith=query) | Q(last_name__istartswith=query)))
            contact_starts = list(Contact.objects.filter(Q(first_name__istartswith=query) | Q(last_name__istartswith=query)))
            user_contains = list(User.objects.filter(Q(first_name__icontains=query) | Q(last_name__icontains=query)).exclude(pk__in=[u.pk for u in user_starts]))
            contact_contains = list(Contact.objects.filter(Q(first_name__icontains=query) | Q(last_name__icontains=query)).exclude(pk__in=[c.pk for c in contact_starts]))
            results = user_starts + contact_starts + user_contains + contact_contains

        page_obj = paginator.paginate_queryset(results, request)
        serializer = self.output_serializer_class(page_obj, many=True)
        return paginator.get_paginated_response(serializer.data)

class SearchDetailsView(APIView):
    permission_classes = (IsAuthenticated,)
    authentication_classes = (JWTAuthentication,)
    output_user_serializer_class = output.SearchDetailsUserOutputSerializer
    output_contact_serializer_class = output.ContactOutputSerializer

    def get(self, request, id):
        try:
            user = User.objects.get(id=id)
            is_contact_of_user = user.created_contacts.filter(created_by=request.user).exists()
            data = self.output_user_serializer_class(user).data
            if is_contact_of_user:
                data['email'] = None
            return Response(data)
        except User.DoesNotExist:
            try:
                contact = Contact.objects.get(id=id)
                return Response(self.output_contact_serializer_class(contact).data)
            except Contact.DoesNotExist:
                return Response({'error': 'Not found.'}, status=404)
