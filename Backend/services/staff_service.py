from flask_jwt_extended import get_jwt_identity

from extensions import db, cache
from models import *

# Dashboard summary for logged-in staff
@cache.cached(timeout=60)
def dashboard_data():

    current_user = get_jwt_identity()

    user = User.query.get(current_user)

    if user is None:
        return {
            "message": "User not found."
        }, 404

    staff = StaffProfile.query.filter_by(
        user_id=user.user_id
    ).first()

    if staff is None:
        return {
            "message": "Staff profile not found."
        }, 404

    # Dashboard counts
    assigned_treks = Trek.query.filter_by(
        assigned_staff_id=staff.staff_id
    ).count()

    active_treks = Trek.query.filter(
        Trek.assigned_staff_id == staff.staff_id,
        Trek.status != "Completed"
    ).count()

    completed_treks = Trek.query.filter(
        Trek.assigned_staff_id == staff.staff_id,
        Trek.status == "Completed"
    ).count()

    registered_trekkers = db.session.query(
        Booking
    ).join(
        Trek, Booking.trek_id == Trek.trek_id
    ).filter(
        Trek.assigned_staff_id == staff.staff_id
    ).count()

    # Recent bookings
    recent_bookings = db.session.query(
        Booking,
        Trek,
        User
    ).join(
        Trek, Booking.trek_id == Trek.trek_id
    ).join(
        User, Booking.user_id == User.user_id
    ).filter(
        Trek.assigned_staff_id == staff.staff_id
    ).order_by(
        Booking.booking_date.desc()
    ).limit(5).all()

    recent_activity = []

    for booking, trek, user in recent_bookings:
        recent_activity.append({
            "user": user.name,
            "trek": trek.name,
            "status": booking.booking_status,
            "date": booking.booking_date.strftime("%Y-%m-%d")
        })

    # Assigned trek details
    treks = Trek.query.filter_by(
        assigned_staff_id=staff.staff_id
    ).all()

    assigned_trek_list = []

    for trek in treks:
        assigned_trek_list.append({
            "name": trek.name,
            "total_slots": trek.total_slots,
            "available_slots": trek.available_slots,
            "status": trek.status
        })

    return {
        "assigned_treks": assigned_treks,
        "active_treks": active_treks,
        "registered_trekkers": registered_trekkers,
        "completed_treks": completed_treks,
        "recent_activity": recent_activity,
        "assigned_trek_list": assigned_trek_list
    }, 200


# Return treks assigned to logged-in staff
@cache.cached(timeout=300)
def get_treks():

    current_user = get_jwt_identity()

    user = User.query.get(current_user)

    staff = StaffProfile.query.filter_by(
        user_id=user.user_id
    ).first()

    if staff is None:
        return {
            "message": "Staff profile not found."
        }, 404

    treks = Trek.query.filter_by(
        assigned_staff_id=staff.staff_id
    ).all()

    trek_list = []

    for trek in treks:

        trek_list.append({
            "id": trek.trek_id,
            "name": trek.name,
            "location": trek.location,
            "difficulty": trek.difficulty,
            "duration": trek.duration,
            "start_date": trek.start_date.strftime("%Y-%m-%d"),
            "end_date": trek.end_date.strftime("%Y-%m-%d"),
            "total_slots": trek.total_slots,
            "available_slots": trek.available_slots,
            "status": trek.status
        })

    return trek_list, 200


# Update assigned trek
def update_trek(trek_id, data):

    current_user = get_jwt_identity()

    user = User.query.get(current_user)

    staff = StaffProfile.query.filter_by(
        user_id=user.user_id
    ).first()

    if staff is None:
        return {
            "message": "Staff profile not found."
        }, 404

    trek = Trek.query.filter_by(
        trek_id=trek_id,
        assigned_staff_id=staff.staff_id
    ).first()

    if trek is None:
        return {
            "message": "Trek not found."
        }, 404

    available_slots = int(data.get("available_slots"))

    if available_slots > trek.total_slots:
        return {
            "message": "Available slots cannot be greater than total slots."
        }, 400

    if available_slots < 0:
        return {
            "message": "Available slots cannot be negative."
        }, 400

    trek.available_slots = available_slots
    trek.status = data.get("status")

    db.session.commit()
    cache.clear()

    return {
        "message": "Trek updated successfully."
    }, 200


# Return participants of an assigned trek
def get_participants(trek_id):

    current_user = get_jwt_identity()
    user = User.query.get(current_user)

    if user is None:
        return {
            "message": "User not found."
        }, 404

    staff = StaffProfile.query.filter_by(
        user_id=user.user_id
    ).first()

    if staff is None:
        return {
            "message": "Staff profile not found."
        }, 404

    # Check if trek belongs to logged-in staff
    trek = Trek.query.filter_by(
        trek_id=trek_id,
        assigned_staff_id=staff.staff_id
    ).first()

    if trek is None:
        return {
            "message": "Trek not found."
        }, 404

    bookings = db.session.query(
        Booking,
        User
    ).join(
        User, Booking.user_id == User.user_id
    ).filter(
        Booking.trek_id == trek_id
    ).all()

    participant_list = []

    for booking, user in bookings:

        participant_list.append({
            "booking_id": booking.booking_id,
            "name": user.name,
            "email": user.email,
            "booking_date": booking.booking_date.strftime("%Y-%m-%d"),
            "booking_status": booking.booking_status
        })

    return participant_list, 200