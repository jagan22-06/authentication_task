from datetime import datetime
from rest_framework.exceptions import ValidationError


def check_validity(request):

    user = request.user
    user_dob = user.dob
    user_email = user.email

    try: 
        email = request.data.get("email")
        dob = request.data.get("dob")
    except:
        raise ValidationError("email and dob required")
        

    if email != user_email:
        raise ValidationError("Email not matching")
    
    dob = datetime.strptime(dob, "%Y-%m-%d").date()
    if dob != user_dob:
        raise ValidationError("DOB is not matching")
    
    return user
    
    
