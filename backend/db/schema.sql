-- Raw SQL schema
CREATE TABLE departments (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE
);

CREATE TABLE doctors (
    id SERIAL PRIMARY KEY,
    full_name VARCHAR(150) NOT NULL,
    specialization VARCHAR(100) NOT NULL,
    department_id INT REFERENCES departments(id),
    is_active BOOLEAN DEFAULT TRUE
);

CREATE TABLE doctor_schedules (
    id SERIAL PRIMARY KEY,
    doctor_id INT REFERENCES doctors(id),
    day_of_week INT CHECK (day_of_week BETWEEN 1 AND 7),
    start_time TIME,
    end_time TIME,
    slot_duration INT
);

CREATE TABLE appointment_slots (
    id SERIAL PRIMARY KEY,
    doctor_id INT REFERENCES doctors(id),
    slot_date DATE,
    start_time TIME,
    end_time TIME,
    status VARCHAR(20) DEFAULT 'available'
);

CREATE TABLE patients (
    id SERIAL PRIMARY KEY,
    full_name VARCHAR(150),
    phone VARCHAR(20)
);

CREATE TABLE appointments (
    id SERIAL PRIMARY KEY,
    patient_id INT REFERENCES patients(id),
    doctor_id INT REFERENCES doctors(id),
    slot_id INT REFERENCES appointment_slots(id),
    status VARCHAR(20) DEFAULT 'confirmed',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
