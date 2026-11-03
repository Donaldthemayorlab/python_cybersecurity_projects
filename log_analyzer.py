raw_log = "  2026-10-26 08:15:42 | 192.168.1.50 | FAILED_LOGIN | user=Admin  \n"

done = raw_log.strip()
timestamp, ip, event, user = done.split(" |")

date, clock = timestamp.strip().split()
name = user.split('=')[1].lower()  # 'Admin' -> 'admin'
octets = ip.split(".")                          # ['192', '168', '1', '50']
first_two = octets[:2]                          # ['192', '168']   slicing works on lists too
masked_ip = ".".join(first_two + ["x", "x"])    # '192.168.x.x'
event_nice = event.replace("_", " ").title()
# "FAILED_LOGIN" -> "FAILED LOGIN" -> "Failed Login"
# 7. Slicing
year = date[:4]
seconds = clock[-2:]

print(f"Date       : {date}\nTime       : {clock}\nIP         :{masked_ip}\nEvent      :{event_nice}\nUser       : {name}\nYear       : {year} | Seconds: {seconds}")
#  Then ".".join(...) takes that list and puts a dot between every item:python
#  ".".join(['192', '168', 'x', 'x'])   →   '192.168.x.x'