from flask_jwt_extended import get_jwt_identity

from extensions import db, cache
from models import *

from celery.result import AsyncResult
from flask import send_from_directory
import os

# Dashboard data for logged-in trekker
def dashboard_data():

    current_user = get_jwt_identity()

    user = User.query.get(current_user)

    if user is None:
        return {
            "message": "User not found."
        }, 404

    # Dashboard cards
    available_treks = Trek.query.filter(
        Trek.status == "Open",
        Trek.available_slots > 0
    ).count()

    my_bookings = Booking.query.filter_by(
        user_id=user.user_id
    ).count()

    upcoming_treks = db.session.query(
        Booking
    ).join(
        Trek, Booking.trek_id == Trek.trek_id
    ).filter(
        Booking.user_id == user.user_id,
        Booking.booking_status == "Booked",
        Trek.status != "Completed"
    ).count()

    completed_treks = db.session.query(
        Booking
    ).join(
        Trek, Booking.trek_id == Trek.trek_id
    ).filter(
        Booking.user_id == user.user_id,
        Booking.booking_status != "Cancelled",
        Trek.status == "Completed"
    ).count()

    # Recent bookings
    bookings = db.session.query(
        Booking,
        Trek
    ).join(
        Trek, Booking.trek_id == Trek.trek_id
    ).filter(
        Booking.user_id == user.user_id
    ).order_by(
        Booking.booking_date.desc()
    ).limit(5).all()

    recent_bookings = []

    for booking, trek in bookings:

        recent_bookings.append({
            "booking_id": booking.booking_id,
            "trek": trek.name,
            "booking_date": booking.booking_date.strftime("%Y-%m-%d"),
            "status": booking.booking_status
        })

    # Upcoming trek details
    upcoming = db.session.query(
        Booking,
        Trek
    ).join(
        Trek, Booking.trek_id == Trek.trek_id
    ).filter(
        Booking.user_id == user.user_id,
        Booking.booking_status == "Booked",
        Trek.status != "Completed"
    ).all()

    upcoming_list = []

    for booking, trek in upcoming:

        upcoming_list.append({
            "name": trek.name,
            "location": trek.location,
            "start_date": trek.start_date.strftime("%Y-%m-%d"),
            "status": trek.status
        })

    return {
        "available_treks": available_treks,
        "my_bookings": my_bookings,
        "upcoming_treks": upcoming_treks,
        "completed_treks": completed_treks,
        "recent_bookings": recent_bookings,
        "upcoming": upcoming_list
    }, 200


# Return all available treks
@cache.cached(timeout=300)
def get_treks():

    treks = Trek.query.filter(
        Trek.status == "Open",
        Trek.available_slots > 0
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
            "available_slots": trek.available_slots,
            "status": trek.status
        })

    return trek_list, 200


# Book a trek
def book_trek(data):

    current_user = get_jwt_identity()

    user = User.query.get(current_user)

    if user is None:
        return {
            "message": "User not found."
        }, 404

    trek_id = data.get("trek_id")
    trek = Trek.query.get(trek_id)

    if trek is None:
        return {
            "message": "Trek not found."
        }, 404

    # Trek should be open
    if trek.status != "Open":
        return {
            "message": "This trek is not open for booking."
        }, 400

    # Slots should be available
    if trek.available_slots <= 0:
        return {
            "message": "No slots available."
        }, 400

    # Check duplicate booking
    existing_booking = Booking.query.filter_by(
        user_id=user.user_id,
        trek_id=trek.trek_id
    ).first()

    if existing_booking:
        return {
            "message": "You have already booked this trek."
        }, 400

    # Create booking
    booking = Booking(
        user_id=user.user_id,
        trek_id=trek.trek_id,
        booking_status="Booked"
    )

    db.session.add(booking)

    # Reduce available slots
    trek.available_slots -= 1

    db.session.commit()
    cache.clear()

    return {
        "message": "Trek booked successfully."
    }, 201


# Return bookings of logged-in trekker
def get_bookings():

    current_user = get_jwt_identity()
    user = User.query.get(current_user)

    if user is None:
        return {
            "message": "User not found."
        }, 404

    bookings = db.session.query(
        Booking,
        Trek
    ).join(
        Trek, Booking.trek_id == Trek.trek_id
    ).filter(
        Booking.user_id == user.user_id
    ).order_by(
        Booking.booking_date.desc()
    ).all()

    booking_list = []

    # Prepare response for frontend
    for booking, trek in bookings:

        booking_list.append({
            "booking_id": booking.booking_id,
            "trek": trek.name,
            "location": trek.location,
            "booking_date": booking.booking_date.strftime("%Y-%m-%d"),
            "trek_status": trek.status,
            "booking_status": booking.booking_status
        })

    return booking_list, 200


# Start export in background
def export_history():

    from tasks import export_booking_history

    current_user = get_jwt_identity()

    # Send task to Celery worker
    task = export_booking_history.delay(current_user)

    return {
        "message": "Export started successfully.",
        "task_id": task.id
    }, 202


# Check current task status
def export_status(task_id):

    task = AsyncResult(task_id)

    if task.state == "PENDING":
        return {
            "status": "PENDING"
        }, 200

    if task.state == "SUCCESS":
        return {
            "status": "SUCCESS",
            "filename": task.result["filename"]
        }, 200

    if task.state == "FAILURE":
        return {
            "status": "FAILURE"
        }, 500

    return {
        "status": task.state
    }, 200


# Send CSV file to browser
def download_export(filename):

    exports_folder = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "exports"
    )

    return send_from_directory(
        exports_folder,
        filename,
        as_attachment=True
    )