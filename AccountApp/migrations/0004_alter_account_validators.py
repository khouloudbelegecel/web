from django.db import migrations, models
import django.core.validators


class Migration(migrations.Migration):

    dependencies = [
        ("AccountApp", "0003_alter_specialty_options"),
    ]

    operations = [
        migrations.AlterField(
            model_name="doctor",
            name="phone",
            field=models.CharField(
                max_length=8,
                validators=[
                    django.core.validators.RegexValidator(
                        message="Le numéro de téléphone doit contenir exactement 8 chiffres.",
                        regex=r"^\d{8}$",
                    )
                ],
            ),
        ),
        migrations.AlterField(
            model_name="patient",
            name="national_id",
            field=models.CharField(
                max_length=8,
                unique=True,
                validators=[
                    django.core.validators.RegexValidator(
                        message="Le numéro d'identité nationale doit contenir exactement 8 chiffres.",
                        regex=r"^\d{8}$",
                    )
                ],
            ),
        ),
        migrations.AlterField(
            model_name="patient",
            name="phone",
            field=models.CharField(
                max_length=8,
                validators=[
                    django.core.validators.RegexValidator(
                        message="Le numéro de téléphone doit contenir exactement 8 chiffres.",
                        regex=r"^\d{8}$",
                    )
                ],
            ),
        ),
    ]
