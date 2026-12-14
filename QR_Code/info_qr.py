import qrcode as qr

info = """
Name: Gunjan Kumar Sah
Profession: Python Developer
LinkedIn: https://www.linkedin.com/in/gunjan-kumar-sah-3b0b28435
YouTube: https://www.youtube.com/@GunjanX143
WhatsApp Channel: https://whatsapp.com/channel/0029VaydDfXAjPXMovng2o0U
"""

img = qr.make(info)
img.save("Gunjan_Profile_QR.png")

print("QR Code created successfully!")