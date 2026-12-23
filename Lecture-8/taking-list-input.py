days = 7 
savings = [] # length = 0 
for day in range(1,days+1): 
    saving = int(input(f"Enter your Day-{day} savings: "))
    savings.append(saving)

print(f"Total savings: {sum(savings)}")