import os

# Absolute path of the backend folder
BASE_DIR= os.path.abspath(os.path.dirname(__file__) )


class Config:
    SECRET_KEY = "replace-me"
    JWT_SECRET_KEY = "replace-me"


    MAIL_SERVER = "sandbox.smtp.mailtrap.io"
    MAIL_PORT = 2525
    MAIL_USERNAME = "replace-me"
    MAIL_PASSWORD = "replace-me"

    MAIL_USE_TLS = True
    MAIL_USE_SSL = False
    MAIL_DEFAULT_SENDER = "noreply@trekapp.com"