from models import Expense
from manager import ExpensesManager
from datetime import date
import storage

def main():

        manager = ExpensesManager()
        manager.expenses = storage.load()
        running = True


        
        while running:
           print('Menu ')
           print('1. Add Expense ')
           print('2. View Expense ')
           print('3. Delete Expense ')
           print('4. Monthly Summary ')
           print('5. Quit')

           choice = input('Choose an option 1-5: ')

           if choice == '1':

                amount = float(input(' Enter the amount: '))
                category = str(input('Enter category: '))
                description = str(input('Enter description: '))
                expense_date = date.today()

                added_item = manager.add_expense(amount, category, description, expense_date)
                print((f'Added {added_item}'))

                storage.save(manager.expenses)


           elif choice == '2':
                expenses = manager.get_expenses()
                if not expenses:
                    print('No Expenses yet ')
                else:
                    for e in expenses:
                        print(f'{e.id}.1 {e.date}  {e.category}  ${e.amount:.2f}  {e.description}')               
            



           elif choice == '3':
                expenses = manager.get_expenses()
                if not expenses:
                     print('no expense to delete')
                else:
                     for e in expenses:
                          print(f'{e.id}.1 {e.date}  {e.category}  ${e.amount:.2f}  {e.description}') 
                try:
                    expense_id = int(input('Enter the ID you want to delete: '))
                    delete = manager.delete_expense(expense_id)
                    print(f"Deleted {delete.description}") 
                except ValueError as err:
                    print(err)
                storage.save(manager.expenses)





           elif choice == '4':
               try:
                    year = int(input('Enter the year: '))
                    month = int(input('Enter the month (1-12) '))
               except ValueError:
                    print('Please enter numbers only ')
                    continue
               if not 1 <= month <= 12:
                    print('Month must be between 1-12')    
                    continue

               summary = manager.monthly_summary(year,month)

               if not summary['by_category']:
                         print('No expense to for that month ')
               else:
                    print(f'\n Summary for the {year}--{month:02d}')
                    print(f'Total: ${summary['total']:.2f}')
                    
                    for category, amount in summary['by_category'].items():
                          print(f'{category}: ${amount:.2f}')
                    



           elif choice == '5':
                print('Goodbye')
                running = False

           else: 
               print('Wrong input please choose between 1-4')


if __name__ == '__main__':
                    main()