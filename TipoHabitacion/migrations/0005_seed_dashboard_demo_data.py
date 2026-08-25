from datetime import date

from django.db import migrations


def seed_dashboard_demo_data(apps, schema_editor):
    Cliente = apps.get_model('TipoHabitacion', 'Cliente')
    Habitacion = apps.get_model('TipoHabitacion', 'Habitacion')
    Reserva = apps.get_model('TipoHabitacion', 'Reserva')

    clientes = list(Cliente.objects.order_by('id'))
    habitaciones = list(Habitacion.objects.order_by('id'))
    if len(clientes) < 2 or len(habitaciones) < 3:
        return

    demo_reservas = [
        {
            'estado': 'Pendiente',
            'cliente': clientes[0],
            'habitacion': habitaciones[0],
            'check_in': date(2026, 5, 24),
            'check_out': date(2026, 5, 28),
            'total': 50000,
        },
        {
            'estado': 'Confirmada',
            'cliente': clientes[1],
            'habitacion': habitaciones[1],
            'check_in': date(2026, 6, 1),
            'check_out': date(2026, 6, 4),
            'total': 78000,
        },
        {
            'estado': 'Finalizada',
            'cliente': clientes[0],
            'habitacion': habitaciones[2],
            'check_in': date(2026, 4, 10),
            'check_out': date(2026, 4, 14),
            'total': 120000,
        },
        {
            'estado': 'Cancelada',
            'cliente': clientes[1],
            'habitacion': habitaciones[0],
            'check_in': date(2026, 7, 1),
            'check_out': date(2026, 7, 3),
            'total': 45000,
        },
    ]

    for datos in demo_reservas:
        Reserva.objects.get_or_create(
            estado=datos['estado'],
            cliente=datos['cliente'],
            habitacion=datos['habitacion'],
            check_in=datos['check_in'],
            check_out=datos['check_out'],
            defaults={'total': datos['total']},
        )


def unseed_dashboard_demo_data(apps, schema_editor):
    Reserva = apps.get_model('TipoHabitacion', 'Reserva')
    Reserva.objects.filter(
        check_in__in=[date(2026, 5, 24), date(2026, 6, 1), date(2026, 4, 10), date(2026, 7, 1)],
        check_out__in=[date(2026, 5, 28), date(2026, 6, 4), date(2026, 4, 14), date(2026, 7, 3)],
    ).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('TipoHabitacion', '0004_clientes_and_demo_users'),
    ]

    operations = [
        migrations.RunPython(seed_dashboard_demo_data, unseed_dashboard_demo_data),
    ]
