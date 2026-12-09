from django.shortcuts import render

# Create your views here.

from django.shortcuts import render
from .models import Mahasiswa

def daftar_mahasiswa(request):
    semua_mahasiswa = Mahasiswa.objects.all()
    context = {
        'data_mahasiswa': semua_mahasiswa,
        'judul_halaman': 'Daftar Mahasiswa Aktif'
    }
    return render(request, 'akademik/daftar_mahasiswa.html', context)
