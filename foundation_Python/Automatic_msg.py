import pywhatkit

phone = input("Enter Mobile Number (+91): ")
msg = input("Enter Message: ")

day = int(input("Enter Day: "))
month = int(input("Enter Month: "))
year = int(input("Enter Year: "))

hour = int(input("Enter Hour (24-hour): "))
minute = int(input("Enter Minute: "))

pywhatkit.sendwhatmsg(
    phone, msg, hour, minute, wait_time=15,
    tab_close=True, close_time=3
)