from django import forms
from .models import Guest, Vacancy, Room, Contract, Consumption


class GuestForm(forms.ModelForm):
    class Meta:
        model = Guest
        fields = ['first_name', 'last_name', 'cpf', 'phone', 'email']


class VacancyForm(forms.ModelForm):
    class Meta:
        model = Vacancy
        fields = ['guest_id', 'room_id']


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['room_id'].queryset = Room.objects.filter(status='disponível')


class ContractForm(forms.ModelForm):
    class Meta:
        model = Contract
        fields = ['guest_id', 'vacancy_id', 'status']


class ConsumptionForm(forms.ModelForm):
    class Meta:
        model = Consumption
        fields = ['contract_id', 'item_description', 'quantity', 'unit_price', 'total_value']



