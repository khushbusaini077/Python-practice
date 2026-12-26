def traffic_light_instruction(color):
  if color =='Red':
    print("Stop")
  elif color == 'Yellow':
    print("Wait")
  elif color=="Green":
    print("Go")
  else:
    print("Invalid signal")
traffic_light_instruction('Red')
traffic_light_instruction('Yellow')
traffic_light_instruction("Green")
traffic_light_instruction('Blue')