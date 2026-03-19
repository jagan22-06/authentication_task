from rest_framework.views import APIView
from rest_framework.status import HTTP_200_OK
from rest_framework.permissions import IsAuthenticated

from core.utils.response import success_response
from core.serializers.user_profile import UserProfileSerializer
from core.serializers.update_profile import UpdateSerializer
from core.serializers.change_password import ChangePasswordSerializer
from core.services.check_validity import check_validity


class UserProfileView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        user = request.user

        serializer = UserProfileSerializer(user)

        return success_response(
            message="user profile fetched",
            status_code=HTTP_200_OK,
            data=serializer.data
        )



class UpdateProfileView(APIView):

    permission_classes = [IsAuthenticated]

    def patch(self, request):

        user = request.user

        serializer = UpdateSerializer(
            user,
            data=request.data,
            partial=True,
            context={"request": request}
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return success_response(
            message="user data updated",
            status_code=HTTP_200_OK,
            data=serializer.data
        )


class ChangePasswordView(APIView):

    permission_classes = [IsAuthenticated]

    def patch(self, request):

        user = request.user

        serializer = ChangePasswordSerializer(
            user,
            data=request.data,
            partial=True,
            context={"request": request}
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()


        return success_response(
            message="password changed",
            status_code=HTTP_200_OK
        )
    

class DeleteProfileView(APIView):

    permission_classes = [IsAuthenticated]

    def delete(self, request):

        user = check_validity(request)
        user.delete()

        return success_response(
            message="User deleted successfully",
            status_code=HTTP_200_OK
        )