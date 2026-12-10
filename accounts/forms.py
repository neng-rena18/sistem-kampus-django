
from django import forms
from django.contrib.auth import authenticate, get_user_model

from .models import UserProfile

User = get_user_model()


class LoginForm(forms.Form):
    identifier = forms.CharField(
        label='Gmail atau Username',
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'contoh@gmail.com atau admin',
            'autocomplete': 'username',
        }),
    )

    password = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': 'Masukkan password...',
            'autocomplete': 'current-password',
        }),
    )

    def clean(self):
        cleaned = super().clean()
        identifier = (cleaned.get('identifier') or '').strip()
        password = cleaned.get('password') or ''

        if not identifier or not password:
            return cleaned

        profile = UserProfile.objects.select_related('user').filter(
            gmail__iexact=identifier
        ).first()

        if profile:
            user_obj = profile.user
        else:
            user_obj = User.objects.filter(
                username__iexact=identifier
            ).first()

        if user_obj is None:
            raise forms.ValidationError(
                'Akun dengan Gmail atau username tersebut tidak ditemukan.'
            )

        authenticated = authenticate(
            username=user_obj.username,
            password=password
        )

        if authenticated is None:
            raise forms.ValidationError('Password tidak sesuai.')

        cleaned['user'] = authenticated
        return cleaned


class _BaseProfileForm(forms.ModelForm):

    password = forms.CharField(
        label='Password',
        required=False,
        min_length=8,
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': 'Minimal 8 karakter',
            'autocomplete': 'new-password',
        }),
    )

    confirm_password = forms.CharField(
        label='Confirm Password',
        required=False,
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': 'Ulangi password...',
            'autocomplete': 'new-password',
        }),
    )

    class Meta:
        model = UserProfile
        fields = [
            'foto',
            'nama',
            'jurusan',
            'tanggal_lahir',
            'gmail'
        ]

        widgets = {
            'foto': forms.FileInput(attrs={
                'class': 'form-input-file',
                'accept': 'image/*',
            }),
            'nama': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Nama lengkap...',
            }),
            'jurusan': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Contoh: Sains Data',
            }),
            'tanggal_lahir': forms.DateInput(
                attrs={
                    'class': 'form-input',
                    'type': 'date',
                },
                format='%Y-%m-%d',
            ),
            'gmail': forms.EmailInput(attrs={
                'class': 'form-input',
                'placeholder': 'nama@gmail.com',
            }),
        }

    def clean_gmail(self):
        gmail = (
            self.cleaned_data.get('gmail') or ''
        ).strip().lower()

        qs = UserProfile.objects.filter(gmail__iexact=gmail)

        if self.instance and self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)

        if qs.exists():
            raise forms.ValidationError(
                'Alamat Gmail ini sudah terdaftar.'
            )

        user_qs = User.objects.filter(
            username__iexact=gmail[:150]
        )

        if self.instance and self.instance.pk:
            user_qs = user_qs.exclude(
                pk=self.instance.user_id
            )

        if user_qs.exists():
            raise forms.ValidationError(
                'Akun dengan alamat Gmail ini sudah terdaftar.'
            )

        return gmail

    def _validate_passwords(self, cleaned, require_password=False):
        password = cleaned.get('password') or ''
        confirm = cleaned.get('confirm_password') or ''

        if require_password and not password:
            self.add_error(
                'password',
                'Password wajib diisi.'
            )

        if password or confirm:
            if len(password) < 8:
                self.add_error(
                    'password',
                    'Password minimal 8 karakter.'
                )

            if password != confirm:
                self.add_error(
                    'confirm_password',
                    'Konfirmasi password tidak cocok.'
                )

        return cleaned


class RegisterForm(_BaseProfileForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['tanggal_lahir'].required = True
        self.fields['password'].required = True
        self.fields['confirm_password'].required = True

    def clean(self):
        cleaned = super().clean()

        return self._validate_passwords(
            cleaned,
            require_password=True
        )

    def save(self, commit=True):
        gmail = self.cleaned_data['gmail']

        user = User.objects.create_user(
            username=gmail[:150],
            email=gmail,
            password=self.cleaned_data['password'],
            first_name=self.cleaned_data['nama'][:150],
        )

        profile = super().save(commit=False)
        profile.user = user
        profile.role = UserProfile.ROLE_USER

        if commit:
            profile.save()

        return profile
