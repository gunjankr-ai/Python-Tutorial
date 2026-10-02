import qrcode
from PIL import Image
qr = qrcode.QRCode(
    version=1,
    error_correction = qrcode.constants.ERROR_CORRECT_H,
    box_size = 10,
    border = 4)
qr.add_data("https://www.linkedin.com/in/gunjan-kumar-sah-3b0b28435")
qr.make(fit = True)
img = qr.make_image(fill_color = "red", back_color = "white")
img.save("Linkedin_Gunjan_Kumar_Sah_qr.png")