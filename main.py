import csv

# 1. Load expenses from the CSV file and convert amount to float
def load_expenses(path):
	expenses = []
	
	with open(path, mode="r", encoding="utf-8") as file:
		reader = csv.DictReader(file)
		
		for row in reader:
			row["amount"] = float(row["amount"])
			expenses.append(row)
			
		return expenses
			
# 2. Calculate the overall total spent
def total_expenses(expenses):
	total = 0.0
	
	for item in expenses:
		total += item["amount"]
	
	return total

# 3. Group and sum expenses by category
def total_by_category(expenses):
	totals = {}
	
	for items in expenses:
		cat = items["category"]
		totals[cat] = totals.get(cat, 0.0) +items["amount"]
		
	return totals
	
# 4. Find the single largest expense row
def biggest_expenses(expenses):
	if not expenses:
		return None
		
	largest = expenses[0]
	for item in expenses:
		if item["amount"] > largest["amount"]:
			largest = item
	return largest
	
# 5. Stretch Goal: Calculate totals per month (YYYY-MM)
def totals_by_month(expenses):
    monthly = {}
    for item in expenses:
        month = item["date"][:7]
        monthly[month] = monthly.get(month, 0.0) + item["amount"]
    return monthly


# 6. Main Menu Loop	
def main():
    expenses = load_expenses("data/expenses.csv")



    while True:
        print("\n=== Expense Tracker ===")
        print("1) Show all")
        print("2) Totals by category")
        print("3) Biggest expense")
        print("4) Totals by month")
        print("5) Quit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            print(f"\n{'Date':<12} {'Category':<15} {'Description':<25} {'Amount':>10}")
            print("-" * 65)
            for item in expenses:
                print(
                    f"{item['date']:<12} {item['category']:<15} "
                    f"{item['description']:<25} {item['amount']:>10.2f}"
                )
            print("-" * 65)
            print(f"{'Total Spent:':<54} {total_expenses(expenses):>10.2f}")

        elif choice == "2":
            print(f"\n{'Category':<15} {'Total':>10}")
            print("-" * 26)
            cat_totals = total_by_category(expenses)
            for category, amount in cat_totals.items():
                print(f"{category:<15} {amount:>10.2f}")
            print("-" * 26)
            print(f"{'Overall Total:':<15} {total_expenses(expenses):>10.2f}")

        elif choice == "3":
            top = biggest_expenses(expenses)
            if top:
                print("\n--- Biggest Expense ---")
                print(f"Date:        {top['date']}")
                print(f"Category:    {top['category']}")
                print(f"Description: {top['description']}")
                print(f"Amount:      {top['amount']:.2f}")

        elif choice == "4":
            print(f"\n{'Month':<12} {'Total':>10}")
            print("-" * 23)
            month_totals = totals_by_month(expenses)
            for month, amount in month_totals.items():
                print(f"{month:<12} {amount:>10.2f}")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()


	




