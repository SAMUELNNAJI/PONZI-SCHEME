from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('authentication', '0005_pendingregistration_and_usd_currency'),
    ]

    operations = [
        migrations.AddField(
            model_name='profile',
            name='assigned_balance',
            field=models.DecimalField(
                decimal_places=2,
                default=0,
                help_text='Balance manually assigned to this user by an administrator.',
                max_digits=12,
            ),
        ),
    ]
