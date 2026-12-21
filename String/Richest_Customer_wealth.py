def maximum_wealth(accounts):
  max_wealth = 0

  for customer in accounts:
    wealth = sum(customer)
    max_wealth = max(max_wealth, wealth)

  return max_wealth

accounts = eval(input())

print(maximum_wealth(accounts))