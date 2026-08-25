from django.db import migrations


def sync_room_states(apps, schema_editor):
    Habitacion = apps.get_model('TipoHabitacion', 'Habitacion')
    Reserva = apps.get_model('TipoHabitacion', 'Reserva')

    for habitacion in Habitacion.objects.all():
        ultima_reserva = (
            Reserva.objects.filter(habitacion_id=habitacion.id)
            .order_by('-id')
            .first()
        )
        if ultima_reserva is None:
            continue

        habitacion.estado = 'Ocupada' if ultima_reserva.estado == 'Confirmada' else 'Disponible'
        habitacion.save(update_fields=['estado'])


def unsync_room_states(apps, schema_editor):
    Habitacion = apps.get_model('TipoHabitacion', 'Habitacion')
    Habitacion.objects.filter(estado='Ocupada').update(estado='Disponible')


class Migration(migrations.Migration):

    dependencies = [
        ('TipoHabitacion', '0005_seed_dashboard_demo_data'),
    ]

    operations = [
        migrations.RunPython(sync_room_states, unsync_room_states),
    ]
