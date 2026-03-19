from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.status import HTTP_201_CREATED, HTTP_200_OK
from rest_framework.exceptions import ValidationError

from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError, AuthenticationFailed

from core.serializers.user_serializers import UserCreateSerializer
from core.serializers.user_sign_in import UserSignInSerializer
from core.utils.response import success_response


class SignUpView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        serializer = UserCreateSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)
        serializer.save()


        return success_response(
            message="User created successfully..!",
            status_code=HTTP_201_CREATED
        )



class SignInView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        serializer = UserSignInSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.validated_data["user"]

        refresh = RefreshToken.for_user(user)

        return success_response(
            message="Sign In successfully",
            status_code=HTTP_200_OK,
            data={
                "access": str(refresh.access_token),
                "refresh": str(refresh)
            }
        )



class LogOutView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        try:
            refresh_token = request.data.get("refresh")

            if not refresh_token:
                raise ValidationError("refresh token required")
            
            token = RefreshToken(refresh_token)
            token.blacklist()

            return success_response(
                message="Logout SuccessFully",
                status_code=HTTP_200_OK
            )
        
        except TokenError:
            raise AuthenticationFailed("Invalid or expired token")