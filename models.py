from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


# -----------------------------
# Parking Model
# -----------------------------
class Parking(db.Model):
    __tablename__ = "parking"

    id = db.Column(db.Integer, primary_key=True)
    location = db.Column(db.String(100), nullable=False)
    rate_per_hour = db.Column(db.Integer, nullable=False)
    available_slots = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f"<Parking {self.location} | Slots: {self.available_slots}>"



# -----------------------------
# Booking Model
# -----------------------------
class Booking(db.Model):
    __tablename__ = "booking"

    id = db.Column(db.Integer, primary_key=True)
    parking_id = db.Column(db.Integer, db.ForeignKey("parking.id"), nullable=False)
    hours = db.Column(db.Integer, nullable=False)
    total_cost = db.Column(db.Integer, nullable=False)

    parking = db.relationship("Parking", backref=db.backref("bookings", lazy=True))

    def __repr__(self):
        return f"<Booking ParkingID: {self.parking_id} | Cost: {self.total_cost}>"
