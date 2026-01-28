# SQLAlchemy models
from sqlalchemy import Column, Integer, String, Boolean, Date, Time, ForeignKey
from db.session import Base

class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True)
    full_name = Column(String)
    specialization = Column(String)
    department_id = Column(Integer, ForeignKey("departments.id"))
    is_active = Column(Boolean, default=True)


class DoctorSchedule(Base):
    __tablename__ = "doctor_schedules"

    id = Column(Integer, primary_key=True)
    doctor_id = Column(Integer, ForeignKey("doctors.id"))
    day_of_week = Column(Integer)
    start_time = Column(Time)
    end_time = Column(Time)
    slot_duration = Column(Integer)


class AppointmentSlot(Base):
    __tablename__ = "appointment_slots"

    id = Column(Integer, primary_key=True)
    doctor_id = Column(Integer)
    slot_date = Column(Date)
    start_time = Column(Time)
    end_time = Column(Time)
    status = Column(String, default="available")


class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True)
    full_name = Column(String)
    phone = Column(String)


class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True)
    patient_id = Column(Integer)
    doctor_id = Column(Integer)
    slot_id = Column(Integer)
    status = Column(String, default="confirmed")
