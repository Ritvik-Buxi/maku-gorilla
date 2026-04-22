from Q10x import *
# Create two Time objects
time1 = Time(2, 45, 30)
time2 = Time(1, 20, 45)
# Display the initial times
print("Time 1:", time1.display_time())
print("Time 2:", time2.display_time())
# Add time2 to time1
time1.add_time(time2)
# Display the result after addition
print("Time 1 after adding Time 2:", time1.display_time())
