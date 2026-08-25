from django.contrib.auth.hashers import make_password
from django.db import migrations


ADMIN_USERNAME = 'adminhotel'
ADMIN_PASSWORD = 'ClaveSegura2026!'
CLIENT_USERNAME = 'clientehotel'
CLIENT_PASSWORD = 'ClaveSegura2026!'


def _permission(apps, model_name, action):
    ContentType = apps.get_model('contenttypes', 'ContentType')
    Permission = apps.get_model('auth', 'Permission')
    content_type, _ = ContentType.objects.get_or_create(
        app_label='TipoHabitacion',
        model=model_name,
    )
    permission, _ = Permission.objects.get_or_create(
        content_type=content_type,
        codename=f'{action}_{model_name}',
        defaults={'name': f'Can {action} {model_name}'},
    )
    return permission


def create_groups_and_demo_users(apps, schema_editor):
    Group = apps.get_model('auth', 'Group')
    User = apps.get_model('auth', 'User')

    model_names = ['tipohabitacion', 'habitacion', 'cliente', 'reserva', 'servicio']

    admin_group, _ = Group.objects.get_or_create(name='Administradores')
    client_group = Group.objects.filter(name='Operadores').first()
    if client_group is None:
        client_group, _ = Group.objects.get_or_create(name='Clientes')
    else:
        client_group.name = 'Clientes'
        client_group.save(update_fields=['name'])

    admin_permissions = []
    client_permissions = []
    for model_name in model_names:
        for action in ('view', 'add', 'change', 'delete'):
            permission = _permission(apps, model_name, action)
            admin_permissions.append(permission)
            if action == 'view':
                client_permissions.append(permission)

    admin_group.permissions.set(admin_permissions)
    client_group.permissions.set(client_permissions)

    admin_user, _ = User.objects.get_or_create(username=ADMIN_USERNAME)
    admin_user.first_name = 'Administrador'
    admin_user.last_name = 'Hotel'
    admin_user.email = 'adminhotel@demo.local'
    admin_user.is_staff = True
    admin_user.is_superuser = True
    admin_user.is_active = True
    admin_user.password = make_password(ADMIN_PASSWORD)
    admin_user.save()
    admin_user.groups.add(admin_group)

    client_user, _ = User.objects.get_or_create(username=CLIENT_USERNAME)
    client_user.first_name = 'Cliente'
    client_user.last_name = 'Demo'
    client_user.email = 'clientehotel@demo.local'
    client_user.is_staff = False
    client_user.is_superuser = False
    client_user.is_active = True
    client_user.password = make_password(CLIENT_PASSWORD)
    client_user.save()
    client_user.groups.add(client_group)


def remove_groups_and_demo_users(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    Group = apps.get_model('auth', 'Group')
    User.objects.filter(username__in=[ADMIN_USERNAME, CLIENT_USERNAME]).delete()
    Group.objects.filter(name__in=['Administradores', 'Clientes']).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('TipoHabitacion', '0003_create_default_groups'),
    ]

    operations = [
        migrations.RunPython(create_groups_and_demo_users, remove_groups_and_demo_users),
    ]
