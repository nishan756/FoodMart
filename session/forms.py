from django import forms 
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm , PasswordChangeForm 

User = get_user_model()

class LoginForm(forms.Form):
    username = forms.CharField(
        max_length = 100,
        widget = forms.TextInput(
            attrs = {
                "type":"text",
                "placeholder":"Username / Password",
                "required":True,
                "id":"username",
                "class":'form-control form-control-lg'
            }
        )
    )

    password = forms.CharField(
        widget = forms.PasswordInput(
        attrs = {
            "placeholder":"Password",
            "required":True,
            "id":"password",
            "class":'form-control form-control-lg'
        }
    ))


class SignupForm(UserCreationForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field_name , field in self.fields.items():
            field.widget.attrs.update(
                {
                    "class":"form-control form-control-lg",
                    "placeholder":field_name.replace("_" , " ").title() if field_name not in {"password1" , "password2"} else ("Password" if field_name == "password1" else ("Confirm Password" if field_name == "password2" else None))
                }
            )
            field.label_suffix = " "
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ["first_name" , "last_name" , "username" , "email" , "date_of_birth"]

class CustomPasswordChangeForm(PasswordChangeForm):
    def __init__(self , *args , **kwargs):
        super().__init__(*args , **kwargs)

        for field_name , field in self.fields.items():
            field.widget.attrs.update(
                {
                    "class":"form-control form-control-lg",

                    "placeholder":field_name.replace("_" , " ").title() if field_name not in{"new_password1" , "new_password2"} else("New Password" if field_name == "new_password1" else("Confirm Password")),

                    "id":field_name,
                }
            )
            field.label_suffix = " "

class PasswordResetForm(forms.Form):
    new_password1 = forms.CharField(widget = forms.PasswordInput(
        attrs = {
            "type":"password",
            "class":"form-control form-control-lg",
            "placeholder":"New Password",
            "id":"new_password1",
        }
    ))

    new_password2 = forms.CharField(widget = forms.PasswordInput(
        attrs = {
            "type":"password",
            "class":"form-control form-control-lg",
            "placeholder":"Confirm Password",
            "id":"new_password2"
        }
    ))