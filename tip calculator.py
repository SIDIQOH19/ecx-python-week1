print('This is a Tip Calculator')
bill = float(input('What is your Total bill?\n'))
tip_percent = int(input('What percentage tip wpould you like to give? 10, 12 or 15\n'))
people = int(input('How many people are paying for the tip?\n'))

if people < 1:
  print('There must be at least two people')
else:
  tip = bill * (tip_percent / 100)
  total = bill + tip
  share = total / people
  print('Tip: ' + str(round(tip, 2)))
  print('Total: ' + str(round(total, 2)))
  print('Each person will pay: ' + str(round(share, 2)))





 
