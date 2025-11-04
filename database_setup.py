from app import app, db, User, Appointment, Prescription, MedicalRecord
from werkzeug.security import generate_password_hash
from datetime import datetime, timedelta

def setup_database():
    """Initialize database with sample data"""
    with app.app_context():
        # Drop all tables and recreate
        db.drop_all()
        db.create_all()
        
        # Create admin user
        admin = User(
            email='admin@clinic.com',
            password_hash=generate_password_hash('admin123'),
            first_name='Admin',
            last_name='User',
            phone='+1234567890',
            role='admin'
        )
        db.session.add(admin)
        
        # Create doctors
        doctor1 = User(
            email='doctor@clinic.com',
            password_hash=generate_password_hash('doctor123'),
            first_name='Dr. Sarah',
            last_name='Johnson',
            phone='+1234567891',
            role='doctor',
            specialization='Cardiology'
        )
        db.session.add(doctor1)
        
        doctor2 = User(
            email='doctor2@clinic.com',
            password_hash=generate_password_hash('doctor123'),
            first_name='Dr. Michael',
            last_name='Smith',
            phone='+1234567893',
            role='doctor',
            specialization='Neurology'
        )
        db.session.add(doctor2)
        
        # Create patients
        patient1 = User(
            email='patient@clinic.com',
            password_hash=generate_password_hash('patient123'),
            first_name='John',
            last_name='Doe',
            phone='+1234567892',
            role='patient'
        )
        db.session.add(patient1)
        
        patient2 = User(
            email='patient2@clinic.com',
            password_hash=generate_password_hash('patient123'),
            first_name='Jane',
            last_name='Smith',
            phone='+1234567894',
            role='patient'
        )
        db.session.add(patient2)
        
        # Commit users first to get IDs
        db.session.commit()
        
        # Create sample appointments
        appointment1 = Appointment(
            patient_id=patient1.id,
            doctor_id=doctor1.id,
            appointment_date=datetime.now().date() + timedelta(days=1),
            appointment_time='10:00 AM',
            reason='Regular checkup',
            status='scheduled'
        )
        db.session.add(appointment1)
        
        appointment2 = Appointment(
            patient_id=patient1.id,
            doctor_id=doctor2.id,
            appointment_date=datetime.now().date() + timedelta(days=3),
            appointment_time='2:00 PM',
            reason='Headache consultation',
            status='scheduled'
        )
        db.session.add(appointment2)
        
        # Create sample prescription
        prescription1 = Prescription(
            appointment_id=1,
            medication='Aspirin 100mg',
            dosage='1 tablet daily',
            instructions='Take with food after breakfast'
        )
        db.session.add(prescription1)
        
        # Create sample medical record
        record1 = MedicalRecord(
            patient_id=patient1.id,
            doctor_id=doctor1.id,
            diagnosis='Hypertension',
            treatment='Lifestyle changes and medication',
            notes='Patient advised to reduce salt intake and exercise regularly'
        )
        db.session.add(record1)
        
        db.session.commit()
        
        print("🎉 Database setup completed successfully!")
        print("📊 Sample data created:")
        print(f"   - {User.query.count()} users")
        print(f"   - {Appointment.query.count()} appointments")
        print(f"   - {Prescription.query.count()} prescriptions")
        print(f"   - {MedicalRecord.query.count()} medical records")

if __name__ == '__main__':
    setup_database()
