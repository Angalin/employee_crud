import jwt,datetime
from employee_crud import settings
def create_token(user):
    payload = {
        "user_id": user.id,
        "email": user.email,
        "is_admin": getattr(user, "is_admin",False),
        "exp": datetime.datetime.utcnow() + datetime.timedelta(days=2)  
    }
    token = jwt.encode(payload, settings.JWT_KEY, algorithm="HS256")
    return token
