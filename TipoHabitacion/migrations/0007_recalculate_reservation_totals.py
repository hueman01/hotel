from django.db import migrations


def recalculate_reservation_totals(apps, schema_editor):
    Reserva = apps.get_model('TipoHabitacion', 'Reserva')

    for reserva in Reserva.objects.select_related('habitacion__tipo'):
        noches = (reserva.check_out - reserva.check_in).days
        if noches <= 0:
            continue
        reserva.total = reserva.habitacion.tipo.precio_noche * noches
        reserva.save(update_fields=['total'])


class Migration(migrations.Migration):

    dependencies = [
        ('TipoHabitacion', '0006_sync_room_states'),
    ]

    operations = [
        migrations.RunPython(recalculate_reservation_totals, migrations.RunPython.noop),
    ]
