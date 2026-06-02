from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('books', '0001_initial'),
    ]

    operations = [
        migrations.AlterField(
            model_name='book',
            name='cover_url',
            field=models.CharField(blank=True, max_length=500, null=True, verbose_name='封面图'),
        ),
        migrations.AlterField(
            model_name='bookcategory',
            name='icon',
            field=models.CharField(blank=True, max_length=500, null=True, verbose_name='图标'),
        ),
        migrations.AlterField(
            model_name='bookimage',
            name='image_url',
            field=models.CharField(max_length=500, verbose_name='图片URL'),
        ),
    ]
