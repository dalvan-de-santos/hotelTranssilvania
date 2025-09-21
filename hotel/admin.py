from django.contrib import admin
from .models import Guest, Room, Vacancy, Contract, Consumption

@admin.register(Guest)
class GuestAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'cpf', 'phone', 'email')

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('room_number', 'room_type', 'hours_rate', 'status')
    list_filter = ('status',)

@admin.register(Vacancy)
class VacancyAdmin(admin.ModelAdmin):
    list_display = ('guest_id', 'room_id', 'entry_date', 'departure_date')
    

@admin.register(Contract)
class ContractAdmin(admin.ModelAdmin):
    list_display = ('guest_id', 'vacancy_id', 'start_date', 'end_date', 'contract_value', 'consumption_value', 'total_value', 'status')

@admin.register(Consumption)
class ConsumptionAdmin(admin.ModelAdmin):
    list_display = ('contract_id', 'item_description', 'quantity', 'unit_price', 'total_value')



