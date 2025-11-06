from django.shortcuts import render, redirect, get_object_or_404
from .models import Sucursal
from django.utils import timezone

def inicio_jugueteria(request):
    contexto = {'fecha': timezone.now()}
    return render(request, 'inicio.html', contexto)

def agregar_sucursal(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre', '')
        direccion = request.POST.get('direccion', '')
        ciudad = request.POST.get('ciudad', '')
        estado = request.POST.get('estado', '')
        telefono = request.POST.get('telefono', '')
        codigo_postal = request.POST.get('codigo_postal', '')
        email = request.POST.get('email', '')

        sucursal = Sucursal.objects.create(
            nombre=nombre,
            direccion=direccion,
            ciudad=ciudad,
            estado=estado,
            telefono=telefono,
            codigo_postal=codigo_postal,
            email=email
        )

        if request.FILES.get('imagen'):
            sucursal.imagen = request.FILES['imagen']
            sucursal.save()

        return redirect('ver_sucursales')
    return render(request, 'agregar_sucursal.html')

def ver_sucursales(request):
    sucursales = Sucursal.objects.all().order_by('id')
    return render(request, 'sucursal/ver_sucursales.html', {'sucursales': sucursales})

def actualizar_sucursal(request, id):
    sucursal = get_object_or_404(Sucursal, id=id)
    return render(request, 'sucursal/actualizar_sucursal.html', {'sucursal': sucursal})

def realizar_actualizacion_sucursal(request, id):
    if request.method == 'POST':
        sucursal = get_object_or_404(Sucursal, id=id)
        sucursal.nombre = request.POST.get('nombre', sucursal.nombre)
        sucursal.direccion = request.POST.get('direccion', sucursal.direccion)
        sucursal.ciudad = request.POST.get('ciudad', sucursal.ciudad)
        sucursal.estado = request.POST.get('estado', sucursal.estado)
        sucursal.telefono = request.POST.get('telefono', sucursal.telefono)
        sucursal.codigo_postal = request.POST.get('codigo_postal', sucursal.codigo_postal)
        sucursal.email = request.POST.get('email', sucursal.email)
        if request.FILES.get('imagen'):
            sucursal.imagen = request.FILES['imagen']
        sucursal.save()
        return redirect('ver_sucursales')
    return redirect('actualizar_sucursal', id=id)

def borrar_sucursal(request, id):
    sucursal = get_object_or_404(Sucursal, id=id)
    if request.method == 'POST':
        sucursal.delete()
        return redirect('ver_sucursales')
    return render(request, 'sucursal/borrar_sucursal.html', {'sucursal': sucursal})
