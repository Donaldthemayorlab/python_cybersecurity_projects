# python_cybersecurity_projects
These are all the projects I did when learning python for cybersecurity

Log Line Analyzer (Python Strings Practice)

A small Python script that takes one messy security log line and turns it into a clean, readable report. I built it while learning Python strings and data types, with a cybersecurity use case in mind: real logs are messy, and parsing them is a core skill for analysts and pen testers.

What it does

Given a raw log line like this:

  2026-10-26 08:15:42 | 192.168.1.50 | FAILED_LOGIN | user=Admin

the script:

Cleans the extra whitespace and newline
Splits the line into its fields (timestamp, IP address, event, user)
Separates the date from the time
Extracts the username and lowercases it
Masks the IP address (192.168.1.50 becomes 192.168.x.x)
Prettifies the event name (FAILED_LOGIN becomes Failed Login)
Pulls the year and the seconds out using slicing
Prints a formatted report
Example output
Date     : 2026-10-26
Time     : 08:15:42
IP       : 192.168.x.x
Event    : Failed Login
User     : admin
Year: 2026 | Seconds: 42
How to run

You need Python 3 installed.

bash
python log_analyzer.py
Python concepts practiced
Concept	Where it's used
strip()	Removing whitespace and the newline from the raw line
split()	Breaking the line into fields, and splitting the date/time, IP octets and user=Admin
join()	Rebuilding the masked IP from its parts
replace()	Turning _ into spaces in the event name
Slicing ([:4], [-2:], [:2])	Getting the year, the seconds and the first two IP octets
Indexing ([1])	Picking the username out of ["user", "Admin"]
lower() / title()	Normalising the username and event text
f-strings	Building the aligned report
Method chaining	user_field.split("=")[1].lower()
Key lessons learned
Strings are immutable: every method returns a new string, so the result must be reassigned.
Slice stop positions are excluded: "Hello"[1:4] gives ell.
split() returns a list and slicing returns the same type it started with, so split(...)[1] means "split first, then pick an item from the resulting list".
Splitting on " | " (with spaces) is cleaner than splitting on "|", which leaves stray spaces on each piece.
Possible next steps
 Loop over many log lines instead of one
 Flag every line containing FAILED
 Read the log lines from a .txt file
 Count failed logins per IP address using a dictionary
Author

Donald, learning Python for cybersecurity.