from django.db import migrations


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


def create_default_groups(apps, schema_editor):
    Group = apps.get_model('auth', 'Group')

    model_names = ['tipohabitacion', 'habitacion', 'cliente', 'reserva', 'servicio']

    admin_group, _ = Group.objects.get_or_create(name='Administradores')
    operator_group, _ = Group.objects.get_or_create(name='Operadores')

    admin_permissions = []
    operator_permissions = []

    for model_name in model_names:
        for action in ('view', 'add', 'change', 'delete'):
            permission = _permission(apps, model_name, action)
            admin_permissions.append(permission)
            if action == 'view':
                operator_permissions.append(permission)

    admin_group.permissions.set(admin_permissions)
    operator_group.permissions.set(operator_permissions)


def remove_default_groups(apps, schema_editor):
    Group = apps.get_model('auth', 'Group')
    Group.objects.filter(name__in=['Administradores', 'Operadores']).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('auth', '0012_alter_user_first_name_max_length'),
        ('TipoHabitacion', '0002_alter_habitacion_options_alter_cliente_table_and_more'),
    ]

    operations = [
        migrations.RunPython(create_default_groups, remove_default_groups),
    ]
