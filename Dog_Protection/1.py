import qrcode as qr

dog_info = """
DOG NAME: Priyam
OWNER: Pritam Kumar
PHONE: +91-7079503713
LOCATION: Radhe-Krishna Mandir, Maharishi Nagar, Lucknow, Uttar Pradesh
"""
img = qr.make(dog_info)
img.save("Priyam_QR.png")