import qrcode as qr

img = qr.make("https://whatsapp.com/channel/0029VaydDfXAjPXMovng2o0U")

img.save("Noteblend_whatsapp_channel_qr.png")