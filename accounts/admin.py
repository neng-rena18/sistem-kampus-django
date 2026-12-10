from django.contrib import admin

# Register your models here.


from django.contrib import admin
from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = (
        'nama',
        'gmail',
        'jurusan',
        'role',
        'tanggal_lahir',
    )
    list_filter = ('role', 'jurusan')
    search_fields = ('nama', 'gmail', 'jurusan')
