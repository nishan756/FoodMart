from .repository import UserRepo , User , PasswordResetTokenRepo
from django.db.models import Q
from core.exceptions import ObjectAlreadyExists
from django.core.exceptions import ValidationError
from django.contrib.auth.password_validation import validate_password

class UserService:
    repo = UserRepo()

    def create_user(self , validated_data):

        if User.objects.filter(username = validated_data.get("username")).exists():
            raise ObjectAlreadyExists("User with this username is already exists")

        if User.objects.filter(email = validated_data.get("email")).exists():
            raise ObjectAlreadyExists("User with this username is already exists")

        validated_data.pop("password2")

        validated_data["password"] = validated_data.pop("password1")
        return self.repo.create_user(**validated_data)

    def user_delete(self , user):
        return self.repo.user_delete(user)

    def change_password(self , user , old_password , new_password):
        if not user.check_password(old_password):
            raise ValidationError("Old password is incorrect")

        validate_password(new_password , user)
        user.set_password(new_password)
        user.save()
        return 

    def reset_password(self , user , new_password):

        validate_password(new_password)
        
        user.set_password(new_password)

        user.save(update_fields = ["password"]) 

        return

    @staticmethod
    def check_user_is_exists(email):
        return UserRepo.check_user_is_exists(email)

class PasswordResetTokenService:


    @staticmethod
    def create_password_reset_token(user):
        return PasswordResetTokenRepo.create_password_reset_token(user)

    @staticmethod
    def validate_token(uuid , token):
        return PasswordResetTokenRepo.validate_token(uuid , token)

    @staticmethod
    def invalidate_token(token):
        return PasswordResetTokenRepo.invalidate_token(token)