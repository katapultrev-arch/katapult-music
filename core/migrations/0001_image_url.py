from django.db import migrations

class Migration(migrations.Migration):
    initial = True
    dependencies = []

    operations = [
        migrations.RunSQL(
            sql="ALTER TABLE core_post ADD COLUMN IF NOT EXISTS image_url varchar(500) NOT NULL DEFAULT '';",
            reverse_sql="ALTER TABLE core_post DROP COLUMN IF EXISTS image_url;",
        ),
    ]