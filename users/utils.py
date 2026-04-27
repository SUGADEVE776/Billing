from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import *



def get_tokens_for_user(user):

    try:
        refresh = RefreshToken.for_user(user)
        return {
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }
    except TokenError:
        return {"error": "An error occurred while authentication."}