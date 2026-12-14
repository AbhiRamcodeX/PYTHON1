# Convert seconds into hours, minutes and seconds
total = int(input("Enter seconds: "))

hours = total // 3600
minutes = (total % 3600) // 60
seconds = total % 60

print(hours, "hours", minutes, "minutes", seconds, "seconds")
