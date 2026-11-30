from celery import Celery, Task
from flask import Flask

def celery_init_app(app: Flask) -> Celery:

    # Custom Task class so every Celery task runs inside the Flask application context.

    class FlaskTask(Task):
        def __call__(self, *args, **kwargs):

            # Makes Flask resources like db, config avail
            with app.app_context():
                return self.run(*args, **kwargs)
            
    # Create Celery application

    celery_app = Celery(app.name, task_cls=FlaskTask)

    # Create Celery application
    celery_app.config_from_object(app.config["CELERY"])

    # Make this the default Celery app
    celery_app.set_default()

    # Store Celery inside Flask extensions
    app.extensions["celery"] = celery_app

    return celery_app