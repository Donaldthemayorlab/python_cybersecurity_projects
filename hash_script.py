# Demonstration on why bcrypt is better for storing hash password to md5

import hashlib

secret = "hunter2"
stored = hashlib.md5(secret.encode()).hexdigest()
print(stored)

common = ["password", "123456", "letmein", "hunter2", "qwerty", "admin"]

for attempt, word in enumerate(common, start=1):
	if hashlib.md5(word.encode()).hexdigest() == stored:
		print(f"Guessed the password {word} after {attempt} attempts")
		break
else:
	print("Not in common list")

#bcrypt part

import bcrypt

slow = bcrypt.hashpw(secret.encode(), bcrypt.gensalt(12))
print(slow)

for attempt, word in enumerate(common, start=1):
	if bcrypt.checkpw(word.encode(), slow):
		print("Took time but found the password")
		break
else:
	print("Found the password but will eventualy take longer time")
