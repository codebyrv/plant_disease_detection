from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("detector", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="prediction",
            name="mask_image",
            field=models.ImageField(
                blank=True,
                null=True,
                upload_to="masks/",
            ),
        ),
    ]
