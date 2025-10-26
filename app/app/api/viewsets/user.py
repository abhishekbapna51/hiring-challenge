# app/app/api/viewsets/user.py
from rest_framework.response import Response
from app.serializers import input, output
from app.models.user import User
from rest_framework.views import APIView
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import AllowAny
from django.db import transaction
from django.utils import timezone

class CreateUser(APIView):
    permission_classes = (AllowAny,)
    input_serializer_class = input.CreateUserInputSerializer
    output_serializer_class = output.UserOutputSerializer

    def post(self, request, *args, **kwargs):
        input_serializer = self.input_serializer_class(data=request.data)
        input_serializer.is_valid(raise_exception=True)
        data = input_serializer.validated_data
        with transaction.atomic():
            # instantiate without calling the manager.create to avoid manager signature issues
            user = User(
                first_name=data['first_name'],
                last_name=data.get('last_name', ''),
                phone_number=data['phone_number'],
                email=data.get('email', None)
            )
            user.set_password(data['password'])
            user.save()
            refresh = RefreshToken.for_user(user)
            return Response({
                'user': self.output_serializer_class(user).data,
                'access_token': str(refresh.access_token),
                'refresh_token': str(refresh)
            }, status=status.HTTP_201_CREATED)

class LoginUser(APIView):
    permission_classes = (AllowAny,)
    input_serializer_class = input.LoginUserInputSerializer
    output_serializer_class = output.UserOutputSerializer

    def post(self, request, *args, **kwargs):
        input_serializer = self.input_serializer_class(data=request.data)
        input_serializer.is_valid(raise_exception=True)
        phone = input_serializer.validated_data['phone_number']
        password = input_serializer.validated_data['password']

        try:
            user = User.objects.get(phone_number=phone)
            if not user.check_password(password):
                return Response({'error': 'Invalid password.'}, status=status.HTTP_400_BAD_REQUEST)
            refresh = RefreshToken.for_user(user)
            user.last_login = timezone.now()
            user.save()
            return Response({
                'user': self.output_serializer_class(user).data,
                'access_token': str(refresh.access_token),
                'refresh_token': str(refresh)
            }, status=status.HTTP_200_OK)
        except User.DoesNotExist:
            # auto-create user, minimal
            first_name = request.data.get('first_name') or phone
            email = request.data.get('email', None)
            with transaction.atomic():
                user = User(first_name=first_name, phone_number=phone, email=email)
                user.set_password(password)
                user.save()
                refresh = RefreshToken.for_user(user)
                return Response({
                    'user': self.output_serializer_class(user).data,
                    'access_token': str(refresh.access_token),
                    'refresh_token': str(refresh)
                }, status=status.HTTP_201_CREATED)
