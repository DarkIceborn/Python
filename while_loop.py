#While Loop
i = 1
while i < 6:
  print(i)
  i += 1

#Loop with break
i = 1
while i < 6:
  print(i)
  if i == 3:
    break
  i += 1

#Loop with continue
i = 0
while i < 6:
  i += 1
  if i == 3:
    continue
  print(i)

