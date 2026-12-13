
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class RegisterForm(UserCreationForm):

    first_name = forms.CharField(
        max_length=150,
        required=True,
        label="Атыңыз"
    )

    email = forms.EmailField(
        required=False,
        label="Электрондук почта"
    )

    username = forms.CharField(
        label="Колдонуучунун аты"
    )

    password1 = forms.CharField(
        label="Сырсөз",
        widget=forms.PasswordInput,
        help_text="Сырсөз кеминде 8 белгиден турушу керек."
    )

    password2 = forms.CharField(
        label="Сырсөздү кайталаңыз",
        widget=forms.PasswordInput,
        help_text="Сырсөздү кайрадан киргизиңиз."
    )

    class Meta:
        model = User
        fields = [
            'first_name',
            'username',
            'email',
            'password1',
            'password2'
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].help_text = (
            "Логин катары колдоно турган атыңызды жазыңыз."
        )

        self.fields['password1'].help_text = (
            "Сырсөз кеминде 8 белгиден турушу керек."
        )

        self.fields['password2'].help_text = (
            "Сырсөздү кайрадан киргизиңиз."
        )

    def clean_password2(self):
        password = self.cleaned_data.get('password2')

        if password and len(password) < 8:
            raise forms.ValidationError(
                "Сырсөз кеминде 8 белгиден турушу керек."
            )

        return password
