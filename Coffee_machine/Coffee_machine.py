MENU = {
	"espresso": {
		"ingredients": {
			"water": 50,
			"coffee": 18,
		},
		"cost": 1.5,
	},
	"latte": {
		"ingredients": {
			"water": 200,
			"milk": 150,
			"coffee": 24,
		},
		"cost": 2.5,
	},
	"cappuccino": {
		"ingredients": {
			"water": 250,
			"milk": 100,
			"coffee": 24,
		},
		"cost": 3.0,
	}
}

resources = {
	"water": 300,
	"milk": 200,
	"coffee": 100,
	"money": 0,
}

'''
    penny = $0.01
    dime = $0.10
    nickel = $0.05
    quarter = $0.25 

    print report
    check resources sufficient
    process coins
    check transaction successful
    make coffee
'''

def to_check_resources(coffee):
	if resources["water"] - MENU[coffee]["ingredients"]['water'] >=0:
		resources["water"] -= MENU[coffee]["ingredients"]['water']

	else:
		return"Sorry there is not enough water."

	if resources['coffee'] - MENU[coffee]["ingredients"]['coffee'] >=0:
		resources['coffee'] -= MENU[coffee]["ingredients"]['coffee']
	else:
		return"Sorry there is not enough coffee."

	for key in resources:
		for word in MENU[coffee]["ingredients"]:
			if key == word  and  key == 'milk':
				if resources["milk"] - MENU[coffee]["ingredients"]['milk']:
					resources["milk"] -= MENU[coffee]["ingredients"]['milk']
				else:
					return"Sorry there is not enough milk."



	return (f"Here is your change {refund}.\n"
	        f"##################################### Here is your {coffee} ☕️. Enjoy!#############################")

should_continue = True
while should_continue:



	type_of_coffee = input("What would you like? (espresso,latte,cappuccino)")
	# print("Please insert coins")
	# quarter = int(input("how many quarters?")) * 0.25
	# dimes =int(input("how many dimes?")) * 0.10
	# nickles = int(input("how many nickles?")) * 0.05
	# pennies =int(input("how many pennies?")) * 0.01

	# total_money_acquired = quarter+dimes+nickles+pennies
	#
	# refund = total_money_acquired - MENU[type_of_coffee]['cost']
	# resources['money'] = MENU[type_of_coffee]['cost']


	if type_of_coffee =="off":
		should_continue = False


	if type_of_coffee == "report":
		for things in resources:
			print(f"{things}: {resources[things]}" )

	for check in MENU:
		if check  == type_of_coffee:
			print("Please insert coins")
			quarter = int(input("how many quarters?")) * 0.25
			dimes = int(input("how many dimes?")) * 0.10
			nickles = int(input("how many nickles?")) * 0.05
			pennies = int(input("how many pennies?")) * 0.01

			total_money_acquired = quarter + dimes + nickles + pennies

			refund = total_money_acquired - MENU[type_of_coffee]['cost']
			resources['money'] = MENU[type_of_coffee]['cost']

	if type_of_coffee == "espresso":
		updated_resources = to_check_resources(type_of_coffee)
		print(updated_resources)
	elif type_of_coffee == "latte":
		updated_resources = to_check_resources(type_of_coffee)
		print(updated_resources)
	elif type_of_coffee == "cappuccino":
		updated_resources = to_check_resources(type_of_coffee)
		print(updated_resources)






