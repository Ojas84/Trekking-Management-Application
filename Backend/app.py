from flask import Flask
from flask_cors import CORS
from config import Config
from extensions import db,jwt, mail
from models import *
from resources.auth import auth_bp
from resources.admin import admin_bp
from resources.staff import staff_bp
from resources.trekker import trekker_bp
from extensions import db, cache
from flask import jsonify
from celery_factory import celery_init_app
from flask_mail import Message


def create_app():
    app=Flask(__name__)

    app.config["CACHE_TYPE"] = "RedisCache"
    app.config["CACHE_REDIS_HOST"] = "localhost"
    app.config["CACHE_REDIS_PORT"] = 6379
    app.config["CACHE_DEFAULT_TIMEOUT"] = 300

    app.config.from_object(Config)

    # enable CORS
    CORS(app)

    # Initialize extensions
    db.init_app(app)
    cache.init_app(app)
    jwt.init_app(app)
    mail.init_app(app)

    app.config.from_mapping(
       # Celery config

     CELERY=dict(

        # Redis db used as mess broker
        broker_url="redis://localhost:6379/0",

        # Redis database used to store task results
        result_backend="redis://localhost:6379/1",
        timezone="Asia/Kolkata"

     )
    )
    # Initialize Celery with Flask
    celery_app = celery_init_app(app)

    
    @app.route("/")
    def home():
        return {
            "message": "Welcome to Trekking Management Application API"
        }
    
    # Test route used during development to verify Celery tasks
    @app.route("/test-mail")
    def test_mail():

     msg = Message(
        subject="Trekking Management Test",
        recipients=["aedrix0@gmail.com"]
    )

     msg.body = "Congratulations! Mailtrap is successfully connected to your Trekking Management Application."
     print(app.config["MAIL_SERVER"])
     print(app.config["MAIL_PORT"])
     print(app.config["MAIL_USERNAME"])
     print(app.config["MAIL_USE_TLS"])

     mail.send(msg)

     return {
        "message": "Email sent successfully"
    }
    
    
    # Test routes used during development to verify Celery tasks
    @app.route("/test-export")
    def test_export():
     
     from tasks import export_booking_history

     task = export_booking_history.delay(1)

     return {
        "message": "Export started",
        "task_id": task.id
    }

    # Test route used during development to verify Celery tasks
    @app.route("/test-reminder")
    def test_reminder():

     task = daily_trek_reminder.delay()

     return {

        "message": "Reminder task started",
        "task_id": task.id

    }

    # Test route used during development to verify Celery tasks
    @app.route("/test-report")
    def test_report():

     from tasks import monthly_admin_report

     task = monthly_admin_report.delay()

     return {

        "message": "Monthly report Gen started",
        "task_id": task.id

    }
    
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(admin_bp, url_prefix="/api/admin")
    app.register_blueprint(staff_bp,url_prefix="/api/staff"
)
    app.register_blueprint(trekker_bp, url_prefix="/api/trekker")

    with app.app_context():
     db.create_all()

    return app, celery_app

app, celery = create_app()
from celery.schedules import crontab
from tasks import daily_trek_reminder, monthly_admin_report

@celery.on_after_configure.connect
def setup_periodic_tasks(sender, **kwargs):

    # Daily reminder every morning at 8:00 AM
    sender.add_periodic_task(

        crontab(hour=8, minute=0),
        #testing
        #10.0,

        daily_trek_reminder.s(),
        name="Daily Trek Reminder"

    )

    # Monthly report on the 1st of every month at 8:00 AM

    sender.add_periodic_task(
       
       crontab(

        day_of_month=1,
        hour=8,
        minute=0

    ),
        #testin
        #30.0,

        monthly_admin_report.s(),
        name="Monthly Report"

    )

if __name__=="__main__":
    app.run(
    host= "127.0.0.1",
    port =5173,
    debug=True  
)
