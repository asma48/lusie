import os
import math
import random
import smtplib
from email.message import EmailMessage
from rest_framework.response import Response
from rest_framework import status


def Generate_OTP(to_email):
    try:
        otp = ""
        for i in range(6):
            otp += str(random.randint(0,9))

        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()

        from_mail = 'asmakaramatali48@gmail.com'
        server.login(from_mail, 'zpjl rwmg vfdc lhnf')


        msg =  EmailMessage()
        msg['Subject'] = "OTP verification"
        msg['From'] = from_mail
        msg['To'] = to_email
        msg.set_content("Your OTP is: " + otp)
        server.send_message(msg)
        server.quit()
        return {"status": True, "otp": otp}   

    except Exception as e:
        return {"status": False, "error": str(e)}   