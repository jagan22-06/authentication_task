from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views.auth import *
from .views.profile import *

urlpatterns = [
    path('sign-up/', SignUpView.as_view()),
    path('sign-in/', SignInView.as_view()),
    path('refresh-token/', TokenRefreshView.as_view()),
    path('log-out/', LogOutView.as_view()),
    path('user-profile/', UserProfileView.as_view()),
    path('update/', UpdateProfileView.as_view()),
    path('change-password/', ChangePasswordView.as_view()),
    path('delete/', DeleteProfileView.as_view()),
]