
from datetime import date

from django.contrib.auth.hashers import make_password
from django.db import migrations


def seed_dummy_admin(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    UserProfile = apps.get_model('accounts', 'UserProfile')

    admin_user, created = User.objects.get_or_create(
        username='admin',
        defaults={
            'email': 'admin@gmail.com',
            'first_name': 'Admin Kampus',
            'password': make_password('12345678'),
            'is_staff': True,
            'is_superuser': True,
            'is_active': True,
        },
    )

    if not created and not admin_user.password:
        admin_user.password = make_password('12345678')
        admin_user.is_staff = True
        admin_user.is_superuser = True
        admin_user.save()

    UserProfile.objects.get_or_create(
        user=admin_user,
        defaults={
            'nama': 'Admin Kampus',
            'jurusan': 'Sains Data',
            'tanggal_lahir': date(2000, 1, 1),
            'role': 'admin',
            'gmail': 'admin@gmail.com',
        },
    )


def remove_dummy_admin(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    User.objects.filter(
        username='admin',
        email='admin@gmail.com'
    ).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('accounts', '0002_alter_userprofile_options_userprofile_gmail_and_more'),
    ]

    operations = [
        migrations.RunPython(
            seed_dummy_admin,
            remove_dummy_admin
        ),
    ]
