"""Sample data for the hosted demo: one admin, three doctors, three patients,
availability for the coming week, and past and upcoming appointments.

Row ids are deterministic, so every server instance builds the same data.
Demo logins: admin / admin123, doctor / doctor123, patient / patient123.
"""
from datetime import date, time, timedelta

from .models import (db, User, Department, Doctor, Patient, DoctorAvailability,
                     Appointment, Treatment)

DEPARTMENTS = [
    ('Cardiology', 'Heart and cardiovascular diseases'),
    ('Neurology', 'Brain and nervous system disorders'),
    ('Orthopedics', 'Bones and joints treatment'),
    ('Pediatrics', 'Medical care for children'),
    ('Dermatology', 'Skin diseases and treatments'),
]

DOCTORS = [  # username, first, last, dept index, specialization, years, fee
    ('doctor', 'Ananya', 'Rao', 0, 'Interventional Cardiology', 12, 800),
    ('dr_mehta', 'Rohan', 'Mehta', 2, 'Sports Injuries', 8, 600),
    ('dr_iyer', 'Kavya', 'Iyer', 4, 'Clinical Dermatology', 6, 500),
]

PATIENTS = [  # username, first, last, dob, gender, blood
    ('patient', 'Arjun', 'Sharma', date(1998, 4, 12), 'Male', 'B+'),
    ('priya', 'Priya', 'Nair', date(1990, 9, 3), 'Female', 'O+'),
    ('rahul', 'Rahul', 'Verma', date(1985, 1, 22), 'Male', 'A-'),
]


def _user(username, role, password):
    u = User(username=username, email=f'{username}@demo-hospital.com', role=role)
    u.set_password(password)
    db.session.add(u)
    db.session.flush()
    return u


def seed_demo():
    db.drop_all()
    db.create_all()

    _user('admin', 'admin', 'admin123')

    depts = []
    for name, desc in DEPARTMENTS:
        d = Department(name=name, description=desc)
        db.session.add(d)
        depts.append(d)
    db.session.flush()

    doctors = []
    for i, (uname, first, last, di, spec, years, fee) in enumerate(DOCTORS):
        u = _user(uname, 'doctor', 'doctor123')
        doc = Doctor(user_id=u.id, department_id=depts[di].id, first_name=first, last_name=last,
                     specialization=spec, experience=years, consultation_fee=fee,
                     phone=f'98000000{i + 1:02d}', license_number=f'MED-DEMO-{i + 1:03d}')
        db.session.add(doc)
        doctors.append(doc)
    db.session.flush()

    patients = []
    for i, (uname, first, last, dob, gender, blood) in enumerate(PATIENTS):
        u = _user(uname, 'patient', 'patient123')
        p = Patient(user_id=u.id, first_name=first, last_name=last, date_of_birth=dob,
                    gender=gender, blood_group=blood, phone=f'99000000{i + 1:02d}',
                    address='Hyderabad, India')
        db.session.add(p)
        patients.append(p)
    db.session.flush()

    today = date.today()
    for doc in doctors:
        for d in range(7):
            db.session.add(DoctorAvailability(doctor_id=doc.id, date=today + timedelta(days=d),
                                              start_time=time(10, 0), end_time=time(17, 0)))

    # Past, completed visits with treatments.
    history = [
        (0, 0, -40, 'Routine heart check-up', 'Mild hypertension', 'Amlodipine 5 mg, once daily'),
        (0, 1, -21, 'Knee pain after running', 'Patellar tendinitis', 'Rest, ice, physiotherapy'),
        (1, 2, -14, 'Skin rash', 'Contact dermatitis', 'Hydrocortisone cream, twice daily'),
        (2, 0, -7, 'Chest discomfort', 'Acid reflux, cardiac tests normal', 'Pantoprazole 40 mg'),
    ]
    for pi, di, days, reason, diagnosis, rx in history:
        a = Appointment(patient_id=patients[pi].id, doctor_id=doctors[di].id,
                        appointment_date=today + timedelta(days=days), appointment_time=time(11, 0),
                        status='completed', reason=reason)
        db.session.add(a)
        db.session.flush()
        db.session.add(Treatment(appointment_id=a.id, diagnosis=diagnosis, prescription=rx,
                                 notes='Follow up if symptoms persist.',
                                 follow_up_date=today + timedelta(days=days + 30)))

    # Upcoming visits.
    upcoming = [(0, 0, 1, 'Blood pressure review'), (1, 0, 2, 'ECG follow-up'),
                (2, 1, 3, 'Back pain'), (1, 2, 4, 'Acne consultation')]
    for pi, di, days, reason in upcoming:
        db.session.add(Appointment(patient_id=patients[pi].id, doctor_id=doctors[di].id,
                                   appointment_date=today + timedelta(days=days),
                                   appointment_time=time(10 + days, 30), status='scheduled',
                                   reason=reason))
    db.session.commit()
