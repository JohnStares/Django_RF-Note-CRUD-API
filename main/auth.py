from rest_framework_simplejwt.authentication import JWTAuthentication
from .models import ValidTokens
from rest_framework_simplejwt.exceptions import AuthenticationFailed


class CustomJWTAuthentication(JWTAuthentication):
    def authenticate(self, request):
        auth = super().authenticate(request)


        if auth is not None:
            user, token = auth

            jti = token.get('jti')

            if not ValidTokens.objects.filter(user=user, jti=jti).exists():
                raise AuthenticationFailed("Token have been blocked. Try logging in again.")
            
            return user, token
        
        return None
    