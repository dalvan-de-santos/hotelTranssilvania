from django.db import models
from django.utils import timezone
import io
from decimal import Decimal
from reportlab.pdfgen import canvas
from django.http import FileResponse 


class Guest(models.Model):
    first_name = models.CharField(max_length=50, verbose_name="Nome")
    last_name = models.CharField(max_length=50, verbose_name="Sobrenome")
    cpf = models.CharField(max_length=11, unique=True, verbose_name="CPF")
    phone = models.CharField(max_length=15, verbose_name="Telefone")
    email = models.EmailField(max_length=100, unique=True, verbose_name="Email")

    class Meta:
        verbose_name = "Hóspede"
        verbose_name_plural = "Hóspedes"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Room(models.Model):
    room_number = models.CharField(max_length=10, unique=True, verbose_name="Número do Quarto")
    room_type = models.CharField(max_length=50, verbose_name="Tipo de Quarto")
    hours_rate = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Tarifa por Hora")
    status = models.CharField(max_length=20, choices=[('disponível', 'Disponível'), ('ocupado', 'Ocupado')], verbose_name="Status")

    class Meta:
        verbose_name = "Quarto"
        verbose_name_plural = "Quartos"

    def __str__(self):
        return f"{self.room_number} - {self.room_type}"




class Vacancy(models.Model):
    guest_id = models.ForeignKey(Guest, on_delete=models.CASCADE, verbose_name="Hóspede")
    room_id = models.ForeignKey('Room', on_delete=models.CASCADE, verbose_name="Quarto")
    entry_date = models.DateTimeField(auto_now_add=True, verbose_name="Data de Entrada")
    departure_date = models.DateTimeField(verbose_name="Data de Saída", blank=True, null=True)

    class Meta:
        verbose_name = "Vaga"
        verbose_name_plural = "Vagas"

    def __str__(self):
        return f"{self.guest_id} - {self.room_id}"


class Contract(models.Model):
    guest_id = models.ForeignKey(Guest, on_delete=models.CASCADE, verbose_name="Hóspede")
    vacancy_id = models.ForeignKey(Vacancy, on_delete=models.CASCADE, verbose_name="Vaga")
    start_date = models.DateTimeField(auto_now_add=True, verbose_name="Data de Início")
    end_date = models.DateTimeField(verbose_name="Data de Término", blank=True, null=True)
    contract_value = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Valor do Contrato", blank=True, null=True)
    consumption_value = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Valor da Consumo", blank=True, null=True)
    total_value = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Valor Total", blank=True, null=True)
    status = models.CharField(max_length=20, choices=[('ativo', 'Ativo'), ('inativo', 'Inativo')], verbose_name="Status", blank=True, null=True)

    class Meta:
        verbose_name = "Contrato"
        verbose_name_plural = "Contratos"

    def __str__(self):
        return f"{self.guest_id} - {self.vacancy_id}"
    
    def close_contract(self, hourly_rate=Decimal('10.00')):
        self.end_date = timezone.now()
        self.status = 'inativo'

        duration = self.end_date - self.start_date
        total_hours = duration.total_seconds() / 3600
        self.consumption_value = sum(consumption.total_value for consumption in Consumption.objects.filter(contract_id=self))
        self.save()

        time_value = Decimal(total_hours) * hourly_rate
        self.total_value = (self.consumption_value or Decimal('0.00')) + time_value + (self.contract_value or Decimal('0.00'))
        self.contract_value = time_value
        self.save()

        self.vacancy_id.departure_date = self.end_date
        self.vacancy_id.save()

        

        buffer = io.BytesIO()
        p = canvas.Canvas(buffer)
        p.setFont("Helvetica", 14)
        p.drawString(100, 800, "Recibo de Encerramento de Contrato")
        p.setFont("Helvetica", 12)
        p.drawString(100, 770, f"Hóspede: {self.guest_id}")
        p.drawString(100, 750, f"Vaga: {self.vacancy_id}")
        p.drawString(100, 730, f"Início: {self.start_date.strftime('%d/%m/%Y %H:%M')}")
        p.drawString(100, 710, f"Término: {self.end_date.strftime('%d/%m/%Y %H:%M')}")
        p.drawString(100, 690, f"Tempo total: {total_hours:.2f} horas")
        p.drawString(100, 670, f"Valor por tempo: R$ {time_value:.2f}")
        p.drawString(100, 650, f"Consumo: R$ {self.consumption_value or 0:.2f}")
        p.drawString(100, 630, f"Valor Total: R$ {self.total_value:.2f}")
        p.showPage()
        p.save()

        buffer.seek(0)
        return FileResponse(buffer, as_attachment=True, filename='recibo_contrato.pdf')



class Consumption(models.Model):
    contract_id = models.ForeignKey(Contract, on_delete=models.CASCADE, verbose_name="Contrato")
    item_description = models.CharField(max_length=100, verbose_name="Descrição do item")
    quantity = models.PositiveIntegerField(verbose_name="Quantidade")
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Preço Unitário")
    total_value = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Valor Total")

    class Meta:
        verbose_name = "Consumo"
        verbose_name_plural = "Consumos"

    def __str__(self):
        return f"{self.item_description} - {self.quantity}"