# Appointment booking logic
from db.session import SessionLocal
from booking.models import AppointmentSlot, Appointment, Patient

def book_appointment(patient_name, phone, slot_id):
    db = SessionLocal()

    slot = db.query(AppointmentSlot).filter(
        AppointmentSlot.id == slot_id,
        AppointmentSlot.status == "available"
    ).first()

    if not slot:
        return {"error": "Slot not available"}

    patient = Patient(full_name=patient_name, phone=phone)
    db.add(patient)
    db.flush()

    slot.status = "booked"

    appointment = Appointment(
        patient_id=patient.id,
        doctor_id=slot.doctor_id,
        slot_id=slot.id
    )

    db.add(appointment)
    db.commit()
    db.close()

    return {"message": "Appointment confirmed"}
