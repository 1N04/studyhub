"""Формы регистрации пользователей."""
from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class RegisterForm(UserCreationForm):
    """Форма регистрации с выбором роли и указанием группы."""
    email = forms.EmailField(
        label='Электронная почта',
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'student@example.com'})
    )

    class Meta:
        model = User
        fields = ('username', 'email', 'role', 'group_name', 'password1', 'password2')
        labels = {
            'username': 'Логин',
            'role': 'Роль',
            'group_name': 'Учебная группа',
        }
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ваш логин'}),
            'role': forms.Select(attrs={'class': 'form-select'}),
            'group_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'ПОВТ-1-24'}),
        }

    def __init__(self, *args, **kwargs):
        """Добавляем класс form-control ко всем полям, включая password1 и password2."""
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if 'class' not in field.widget.attrs:
                field.widget.attrs['class'] = 'form-control'

    def clean_email(self) -> str:
        email = self.cleaned_data['email'].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('Пользователь с такой почтой уже зарегистрирован.')
        return email

    def clean_username(self) -> str:
        username = self.cleaned_data['username'].strip()
        if len(username) < 3:
            raise forms.ValidationError('Логин должен содержать не менее 3 символов.')
        return username