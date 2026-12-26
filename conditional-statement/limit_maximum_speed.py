def limit_maximum_speed(speed):
  if speed > 80:
    speed = speed-(speed-80)
  return speed

print(limit_maximum_speed(100))
print(limit_maximum_speed(60))
print(limit_maximum_speed(80))