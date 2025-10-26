# app/app/api/viewsets/contact.py
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from app.serializers import input, output
from app.models.contact import Contact
from django.db import transaction, IntegrityError
from app.utils import normalize_phone
from app.models.interaction import Interaction

class CreateContact(APIView):
    permission_classes = (IsAuthenticated,)
    authentication_classes = (JWTAuthentication,)
    input_serializer_class = input.CreateContactInputSerializer
    output_serializer_class = output.ContactOutputSerializer

    def post(self, request):
        input_serializer = self.input_serializer_class(data=request.data)
        input_serializer.is_valid(raise_exception=True)
        data = input_serializer.validated_data
        user = request.user

        phone = normalize_phone(data.get('phone_number'))
        if not phone:
            return Response({'error': 'Invalid phone number.'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            with transaction.atomic():
                contact = Contact.objects.create(
                    first_name=data.get('first_name'),
                    last_name=data.get('last_name', ''),
                    phone_number=phone,
                    created_by=user,
                    updated_by=user
                )
        except IntegrityError:
            return Response({'error': 'Contact already exists for this user.'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            Interaction.objects.create(initiator=user, phone_number=phone, type='message', metadata={'event': 'contact_created'})
        except Exception:
            pass

        return Response(self.output_serializer_class(contact).data, status=status.HTTP_201_CREATED)
