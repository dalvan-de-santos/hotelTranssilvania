from django.utils import timezone
from django.shortcuts import render, redirect, get_object_or_404
from .models import Guest, Room, Vacancy, Contract, Consumption
from .forms import GuestForm, VacancyForm, ContractForm, ConsumptionForm
from django.http import HttpResponse
from decimal import Decimal
def homepage(request):
    return render(request, 'homepage.html')



def painel(request):
    return render(request, 'painel.html')


def create_guest(request):
    if request.method == 'POST':
        form = GuestForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('create_vacancy')
        else:
            return HttpResponse("Formulário inválido", status=400)
    else:
        form = GuestForm()
    return render(request, 'guest_create.html', {'form': form})


def room_available(request):
    available_rooms = Room.objects.filter(status='disponível')
    print(available_rooms)
    return render(request, 'room_available.html', {'available_rooms': available_rooms})


def create_vacancy(request):
    if request.method == 'POST':
        form = VacancyForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('create_contract')
        else:
            return HttpResponse("Formulário inválido", status=400)
    else:
        form = VacancyForm()
    return render(request, 'vacancy_create.html', {'form': form})


def create_contract(request):
    if request.method == 'POST':
        form = ContractForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('painel')
        else:
            return HttpResponse("Formulário inválido", status=400)
    else:
        form = ContractForm()
    return render(request, 'contract_create.html', {'form': form})


def create_consumption(request):
    if request.method == 'POST':
        form = ConsumptionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('painel')
        else:
            return HttpResponse("Formulário inválido", status=400)
    else:
        form = ConsumptionForm()
    return render(request, 'consumption_create.html', {'form': form})


def end_contract(request):
    if request.method == 'POST':
        
        cpf = request.POST.get('cpf')
        guest = get_object_or_404(Guest, cpf=cpf)

        contract = get_object_or_404(Contract, guest_id=guest, status='ativo')

        return contract.close_contract(hourly_rate=Decimal('10.00'))
    else:
    
        return render(request, 'end_contract.html')