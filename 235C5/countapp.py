from datetime import datetime
target = datetime(datetime.now().year + 1, 1, 1)
print((target - datetime.now()).days, "days left")
