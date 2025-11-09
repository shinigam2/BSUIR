# Restaurant Management System (RMS)

Система управления рестораном с поддержкой персонала, меню, заказов, доставки, инвентаря и финансовых операций.

## Структура классов

Address 4 2 →  
Courier 0 4 → DeliveryOrder  
DeliveryStatus 0 0 →  
DeliveryOrder 7 5 → Order, Address, Courier  

Customer 2 2 →  
Reservation 4 2 → Table, Customer  
Table 5 5 → Customer  

BankAccount 4 6 → Transaction  
Card 5 6 → BankAccount  
PasswordValidator 0 1 →  
Payment 3 2 → Order  
CashPayment 0 1 →  
CardPayment 3 2 → Card  
TransactionType 0 0 →  
Transaction 8 3 →  

DeliveryItem 2 1 → StockItem  
Delivery 3 2 → Supplier, Inventory  
Ingredient 3 4 → Unit  
Inventory 2 6 → StockItem  
StockItem 4 6 → Ingredient  
Supplier 2 2 →  
Unit 0 0 →  

Allergen 1 4 →  
Category 2 5 → Dish  
Dish 6 4 → Ingredient, Allergen  
Menu 2 6 → Category  

Bill 1 3 → Order  
OrderItem 2 3 → Dish  
OrderStatus 0 0 →  
Order 8 8 → Table, Customer, Worker, OrderItem  

Worker 5 8 → Restaurant  
Waiter 0 3 →  
Cook 0 3 →  
Manager 0 3 →  

Logger 1 3 →  
Restaurant 9 15 → Logger, Worker, Table, Menu, Order, Inventory  

## Исключения (17)

RestaurantError 0 0 →  
InvalidOperationError 0 0 →  
EntityNotFoundError 0 0 →  
PermissionDeniedError 0 0 →  
SystemNotReadyError 0 0 →  
WorkerNotAssignedError 0 0 →  
ShiftAlreadyStartedError 0 0 →  
WorkerNotOnShiftError 0 0 →  
InvalidQualificationError 0 0 →  
OrderNotPaidError 0 0 →  
DishNotAvailableError 0 0 →  
InvalidOrderStatusError 0 0 →  
InvalidCardNumberError 0 0 →  
InvalidCVVError 0 0 →  
CardExpiredError 0 0 →  
InsufficientFundsError 0 0 →  
InvalidPasswordError 0 0 →  

## Итоги

Поля: 151  

Поведения: 134  

Ассоциации: 34  

Исключения: 17