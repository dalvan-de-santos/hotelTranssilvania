from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Vacancy, Room

@receiver(post_save, sender=Vacancy)
def update_room_status_on_vacancy_save(sender, instance, created, **kwargs):
    if created:
        room = instance.room_id
        room.status = 'ocupado'
        room.save()
    else:
        room = instance.room_id
        room.status = 'disponível'
        room.save()
