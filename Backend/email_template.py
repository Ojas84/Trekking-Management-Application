def get_email_template(title, content):

    return f"""
    <html>

    <body style="font-family: Arial; background:#f5f5f5; padding:20px;">
        <div style="background:white; padding:20px; border-radius:8px;">

            <h2>{title}</h2>

            {content}

            <br>
            <p>
                Regards,<br>
                Trekking Management Team
            </p>
        </div>
    </body>
    </html>
    """