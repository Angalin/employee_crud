import jwt
from functools import wraps
from rest_framework.response import Response
from rest_framework import status
from employee_crud import settings


def is_authenticated(func):
    @wraps(func)
    def wrapper(view, request, *args, **kwargs):
        auth_header = request.headers.get("Authorization")
        if not auth_header:
            return Response({"error": "Authorization header missing"}, status=status.HTTP_401_UNAUTHORIZED)
        try:
            token = auth_header.split(" ")[1]
            payload = jwt.decode(token, settings.JWT_KEY, algorithms=["HS256"])
            if not payload.get("is_admin", False):
                return Response({"error": "Admin privileges required"}, status=status.HTTP_403_FORBIDDEN)
            request.user_id = payload.get("user_id")
            request.email = payload.get("email")
            request.is_admin = payload.get("is_admin")
        except jwt.ExpiredSignatureError:
            return Response({"error": "Token expired"}, status=status.HTTP_401_UNAUTHORIZED)
        except jwt.InvalidTokenError:
            return Response({"error": "Invalid token"}, status=status.HTTP_401_UNAUTHORIZED)

        return func(view, request, *args, **kwargs)

    return wrapper