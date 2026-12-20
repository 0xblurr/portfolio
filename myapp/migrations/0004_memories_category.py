from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("myapp", "0003_memories"),
    ]

    operations = [
        migrations.AddField(
            model_name="memories",
            name="category",
            field=models.CharField(default="other", max_length=50),
            preserve_default=False,
        ),
    ]
