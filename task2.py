from datetime import datetime

now_method = datetime.now()


current_time = now_method.strftime("%H:%M:%S")

print(current_time)