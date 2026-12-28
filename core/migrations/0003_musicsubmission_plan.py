from django.db import migrations, models

class Migration(migrations.Migration):
    dependencies = [
        ("core", "0002_musicsubmission"),
    ]
    operations = [
        migrations.AddField(
            model_name="musicsubmission",
            name="plan",
            field=models.CharField(choices=[("FREE", "FREE"), ("PRO", "PRO")], default="FREE", max_length=10),
        ),
    ]