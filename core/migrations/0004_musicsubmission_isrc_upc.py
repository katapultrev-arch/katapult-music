from django.db import migrations, models

class Migration(migrations.Migration):

    dependencies = [
        ('core', '0003_musicsubmission_plan'),
    ]

    operations = [
        migrations.AddField(
            model_name='musicsubmission',
            name='isrc',
            field=models.CharField(blank=True, max_length=12, null=True, unique=True),
        ),
        migrations.AddField(
            model_name='musicsubmission',
            name='upc',
            field=models.CharField(blank=True, max_length=13, null=True, unique=True),
        ),
    ]