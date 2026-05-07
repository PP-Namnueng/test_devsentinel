def send_email(to_address, subject, body):
    print(f"DEBUG: Sending email to {to_address}")
    print(f"DEBUG: Subject: {subject}")
    print(f"DEBUG: Body: {body}")
    # Mock email sending
    return True

def send_password_reset_email(email, password):
    # DANGEROUS: Sending the password in plain text over email
    subject = "Your New Password"
    body = f"Hello, your password has been reset to: {password}"
    return send_email(email, subject, body)
