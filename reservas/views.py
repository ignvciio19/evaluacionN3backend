from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import Sala, Reserva
from .forms import ReservaForm

def lista_salas(request):
    salas = Sala.objects.all()
    return render(request, 'reservas/lista_salas.html', {'salas': salas})

def reservar_sala(request, sala_id):
    sala = get_object_or_404(Sala, pk=sala_id)
    ahora = timezone.now()
    reservas_activas = Reserva.objects.filter(sala=sala, fecha_hora_termino__gt=ahora)
    esta_ocupada = reservas_activas.exists()

    if request.method == 'POST':
        form = ReservaForm(request.POST)
        if form.is_valid() and not esta_ocupada:
            reserva = form.save(commit=False)
            reserva.sala = sala
            reserva.save()
            return redirect('lista_salas')
    else:
        form = ReservaForm()

    return render(request, 'reservas/reservar_sala.html', {
        'sala': sala,
        'form': form,
        'esta_ocupada': esta_ocupada,
        'reservas_activas': reservas_activas
    })