from django.contrib.auth import get_user_model
from django.core.exceptions import ObjectDoesNotExist
from .models import PasswordResetToken
from django.utils import timezone

User = get_user_model()

class UserRepo:

    def create_user(self , **validated_data):
        user =  User.objects.create(**validated_data)
        user.set_password(validated_data.pop("password"))
        user.save(update_fields = ["password"])
        return user

    def user_delete(self , user):
        return user.delete()

    @staticmethod
    def check_user_is_exists(email):
        return User.objects.filter(email = email).first()
    
    
class PasswordResetTokenRepo:

    @staticmethod
    def create_password_reset_token(user):
        PasswordResetToken.objects.filter(
            user=user,
            is_active=True
        ).update(is_active=False)

        return PasswordResetToken.objects.create(
            user=user
        )

    @staticmethod
    def validate_token(uuid, token):
        try:
            reset_token = PasswordResetToken.objects.get(
                id=uuid,
                token=token,
                is_active=True
            )

            if timezone.now() > reset_token.expires_at:
                PasswordResetTokenRepo.invalidate_token(reset_token)
                raise TimeoutError("This token has expired")

            return reset_token

        except PasswordResetToken.DoesNotExist:
            raise ObjectDoesNotExist(
                "Token not found, invalid, or already used."
            )

    @staticmethod
    def invalidate_token(token):
        token.is_active = False
        token.save(update_fields=["is_active"])