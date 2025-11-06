# Generated manually for Timetable model

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('main_app', '0005_auto_20251105_2104'),
    ]

    operations = [
        migrations.CreateModel(
            name='Timetable',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('day', models.CharField(choices=[('MONDAY', 'Monday'), ('TUESDAY', 'Tuesday'), ('WEDNESDAY', 'Wednesday'), ('THURSDAY', 'Thursday'), ('FRIDAY', 'Friday'), ('SATURDAY', 'Saturday')], max_length=20)),
                ('period', models.CharField(choices=[('I', 'Period I (09:00AM - 09:50AM)'), ('II', 'Period II (09:50AM - 10:40AM)'), ('III', 'Period III (10:40AM - 11:30AM)'), ('IV', 'Period IV (11:40AM - 12:30PM)'), ('V', 'Period V (01:30PM - 02:20PM)'), ('VI', 'Period VI (02:20PM - 03:10PM)'), ('VII', 'Period VII (03:10PM - 04:00PM)')], max_length=10)),
                ('room_number', models.CharField(blank=True, max_length=50, null=True)),
                ('is_lab', models.BooleanField(default=False)),
                ('is_break', models.BooleanField(default=False)),
                ('is_activity', models.BooleanField(default=False)),
                ('notes', models.CharField(blank=True, max_length=200, null=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('course', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='main_app.course')),
                ('subject', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='main_app.subject')),
            ],
            options={
                'ordering': ['day', 'period'],
                'unique_together': {('course', 'day', 'period')},
            },
        ),
    ]
