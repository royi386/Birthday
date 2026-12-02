from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("employees", "0009_allow_photo_zoom_out")]

    operations = [
        migrations.AddField(
            model_name="employee",
            name="anniversary_photo_position_x",
            field=models.PositiveSmallIntegerField(default=50, validators=[MinValueValidator(0), MaxValueValidator(100)]),
        ),
        migrations.AddField(
            model_name="employee",
            name="anniversary_photo_position_y",
            field=models.PositiveSmallIntegerField(default=50, validators=[MinValueValidator(0), MaxValueValidator(100)]),
        ),
        migrations.AddField(
            model_name="employee",
            name="anniversary_photo_zoom",
            field=models.PositiveSmallIntegerField(default=160, validators=[MinValueValidator(25), MaxValueValidator(300)]),
        ),
        migrations.AddField(
            model_name="employee",
            name="recognition_photo_position_x",
            field=models.PositiveSmallIntegerField(default=50, validators=[MinValueValidator(0), MaxValueValidator(100)]),
        ),
        migrations.AddField(
            model_name="employee",
            name="recognition_photo_position_y",
            field=models.PositiveSmallIntegerField(default=50, validators=[MinValueValidator(0), MaxValueValidator(100)]),
        ),
        migrations.AddField(
            model_name="employee",
            name="recognition_photo_zoom",
            field=models.PositiveSmallIntegerField(default=160, validators=[MinValueValidator(25), MaxValueValidator(300)]),
        ),
    ]
