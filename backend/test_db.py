from db.session import SessionLocal

db = SessionLocal()
print("✅ Database connected successfully")
db.close()

