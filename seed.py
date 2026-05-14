import os
import django
import random

from faker import Faker
from datetime import timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User
from django.utils import timezone

from emhana.models import Patient, Doctor, Appointment

fake = Faker('ru_RU')

# ----------------------------
# СОЗДАНИЕ ВРАЧЕЙ
# ----------------------------

specialties = [
    'Кардиолог',
    'Терапевт',
    'Невролог',
    'Хирург',
    'Офтальмолог'
]

doctors = []

for i in range(5):

    username = f'doctor{i}'

    user, created = User.objects.get_or_create(
        username=username,
        defaults={
            'first_name': fake.first_name(),
            'last_name': fake.last_name()
        }
    )

    doctor, created = Doctor.objects.get_or_create(
        user=user,
        defaults={
            'specialty': random.choice(specialties)
        }
    )

    doctors.append(doctor)

print("Врачи созданы")

# ----------------------------
# СОЗДАНИЕ ПАЦИЕНТОВ
# ----------------------------

patients = []

for i in range(1000):

    patient = Patient.objects.create(
        iin=str(random.randint(100000000000, 999999999999)),
        full_name=fake.name(),
        phone=fake.phone_number()
    )

    patients.append(patient)

print("Пациенты созданы")

# ----------------------------
# СОЗДАНИЕ ПРИЕМОВ
# ----------------------------

statuses = ['pending', 'completed', 'cancelled']

for i in range(3000):

    patient = random.choice(patients)
    doctor = random.choice(doctors)

    random_days = random.randint(-30, 30)

    appointment_date = timezone.now() + timedelta(days=random_days)

    Appointment.objects.create(
        patient=patient,
        doctor=doctor,
        date_time=appointment_date,
        status=random.choice(statuses),
        notes=fake.text(max_nb_chars=100)
    )

print("Приемы созданы")
print("Готово 🚀")