import csv
import os
from datetime import datetime, timedelta, date

from celery import shared_task

from extensions import db, mail
from models import Booking, Trek, User
from email_template import get_email_template

from flask_mail import Message
from sqlalchemy import func

# Background task to generate booking history as CSV
@shared_task(ignore_result=False)
def export_booking_history(user_id):

    bookings = (
        db.session.query(Booking, Trek)
        .join(Trek, Booking.trek_id == Trek.trek_id)
        .filter(Booking.user_id == user_id)
        .order_by(Booking.booking_date.desc())
        .all()
    )

    base_dir = os.path.abspath(os.path.dirname(__file__))
    exports_folder = os.path.join(base_dir, "exports")
    os.makedirs(exports_folder, exist_ok=True)

    filename = (
        f"booking_history_{user_id}_"
        f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    )

    filepath = os.path.join(exports_folder, filename)

    with open(filepath, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Booking ID",
            "Trek",
            "Location",
            "Booking Date",
            "Trek Status",
            "Booking Status"
        ])

        for booking, trek in bookings:
            writer.writerow([
                booking.booking_id,
                trek.name,
                trek.location,
                booking.booking_date.strftime("%Y-%m-%d"),
                trek.status,
                booking.booking_status
            ])

    return {"filename": filename}

@shared_task
def daily_trek_reminder():

    # Find all treks starting tomorrow
    tomorrow = date.today() + timedelta(days=1)

    bookings = db.session.query(
        Booking, Trek, User
    ).join(
        Trek, Booking.trek_id == Trek.trek_id
    ).join(
        User, Booking.user_id == User.user_id
    ).filter(
        Booking.booking_status == "Booked",
        Trek.status == "Open",
        Trek.start_date == tomorrow

        #testing
        #Trek.start_date >= date.today()
    ).all()

    sent = 0

    for booking, trek, user in bookings:

        # Email content for the participant
        content = f"""
        <p>Hello <b>{user.name}</b>,</p>

        <p>This is a reminder that your trek starts tomorrow.</p>

        <table border="1" cellpadding="8">
            <tr>
                <th>Trek</th>
                <td>{trek.name}</td>
            </tr>
            <tr>
                <th>Location</th>
                <td>{trek.location}</td>
            </tr>
            <tr>
                <th>Start Date</th>
                <td>{trek.start_date}</td>
            </tr>
            <tr>
                <th>Duration</th>
                <td>{trek.duration} Days</td>
            </tr>
        </table>

        <br>
        <p>We wish you a safe and enjoyable trekking experience!</p>
        """

        html = get_email_template("Trek Reminder", content)

        msg = Message(
            subject="Upcoming Trek Reminder",
            recipients=[user.email]
        )

        msg.html = html
        mail.send(msg)

        sent += 1

    return f"{sent} reminder emails sent."

#Monthly reports - 
@shared_task
def monthly_admin_report():

    current_month = datetime.now().strftime("%B %Y")

    # Dashboard statistics
    total_treks = Trek.query.count()

    completed_treks = Trek.query.filter(
        Trek.status == "Completed"
    ).count()

    upcoming_treks = Trek.query.filter(
        Trek.status == "Open"
    ).count()

    total_participants = Booking.query.filter(
        Booking.booking_status != "Cancelled"
    ).count()

    cancelled_bookings = Booking.query.filter(
        Booking.booking_status == "Cancelled"
    ).count()

    # Top 5 popular treks
    popular_treks = db.session.query(
        Trek.name,
        func.count(Booking.booking_id).label("participants")
    ).join(
        Booking, Trek.trek_id == Booking.trek_id
    ).filter(
        Booking.booking_status != "Cancelled"
    ).group_by(
        Trek.trek_id
    ).order_by(
        func.count(Booking.booking_id).desc()
    ).limit(5).all()

    popular_table = ""

    for trek_name, count in popular_treks:
        popular_table += f"""
        <tr>
            <td>{trek_name}</td>
            <td>{count}</td>
        </tr>
        """

    content = f"""
    <h3>Monthly Trekking Activity Report</h3>

    <p><strong>Month :</strong> {current_month}</p>
    <hr>

    <table border="1" cellpadding="8">
        <tr>
            <th>Total Treks</th>
            <td>{total_treks}</td>
        </tr>
        <tr>
            <th>Completed Treks</th>
            <td>{completed_treks}</td>
        </tr>
        <tr>
            <th>Upcoming Treks</th>
            <td>{upcoming_treks}</td>
        </tr>
        <tr>
            <th>Total Participants</th>
            <td>{total_participants}</td>
        </tr>
        <tr>
            <th>Cancelled Bookings</th>
            <td>{cancelled_bookings}</td>
        </tr>
    </table>

    <br>

    <h3>Top 5 Popular Treks</h3>

    <table border="1" cellpadding="8">
        <tr>
            <th>Trek</th>
            <th>Participants</th>
        </tr>
        {popular_table}
    </table>
    """

    html = get_email_template(
        "Monthly Trekking Report",
        content
    )

    admins = User.query.filter_by(role="admin").all()

    sent = 0

    for admin in admins:
        msg = Message(
            subject = f"Monthly Trekking Report - {current_month}",
            recipients=[admin.email]
        )
        msg.html = html
        mail.send(msg)
        sent += 1

    return f"Monthly report sent to {sent} admin(s)."