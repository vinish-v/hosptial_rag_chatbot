# Slot generation logic
from datetime import datetime, timedelta
from db.session import SessionLocal
from booking.models import DoctorSchedule, AppointmentSlot

def generate_slots(for_date):
    db = SessionLocal()
    day = for_date.isoweekday()

    schedules = db.query(DoctorSchedule).filter(
        DoctorSchedule.day_of_week == day
    ).all()

    for s in schedules:
        start = datetime.combine(for_date, s.start_time)
        end = datetime.combine(for_date, s.end_time)

        while start < end:
            slot = AppointmentSlot(
                doctor_id=s.doctor_id,
                slot_date=for_date,
                start_time=start.time(),
                end_time=(start + timedelta(minutes=s.slot_duration)).time()
            )
            db.add(slot)
            start += timedelta(minutes=s.slot_duration)

    db.commit()
    db.close()
