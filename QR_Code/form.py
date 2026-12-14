import qrcode as qr
img = qr.make("https://docs.google.com/forms/d/e/1FAIpQLSce-V3GMclxsYFvhSUNz1J0QMUQL3SKCU76DKAU67XFQUTV7Q/viewform?usp=dialog")
img.save("Contact_Form_QR.png")