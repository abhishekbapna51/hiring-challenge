# app/app/api/viewsets/scam.py
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from app.serializers import input, output
from app.models.scam import ScamRecord
from django.db import transaction, IntegrityError
from app.utils import normalize_phone
from app.models.interaction import Interaction

class CreateScamRecord(APIView):
    permission_classes = (IsAuthenticated,)
    authentication_classes = (JWTAuthentication,)
    input_serializer_class = input.CreateScamRecordInputSerializer
    output_serializer_class = output.ScamRecordOutputSerializer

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
                scam = ScamRecord.objects.create(
                    phone_number=phone,
                    description=data.get('description', ''),
                    reported_by=user,
                    created_by=user,
                    updated_by=user
                )
        except IntegrityError:
            return Response({'error': 'You already reported this number.'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            Interaction.objects.create(initiator=user, phone_number=phone, type='spam_report', metadata={'description': scam.description})
        except Exception:
            pass

        return Response(self.output_serializer_class(scam).data, status=status.HTTP_201_CREATED)
