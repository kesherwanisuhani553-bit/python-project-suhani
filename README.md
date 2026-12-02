# Shopping Bill Generator

A Python program that takes shopping items from the user and prints a
neat bill with subtotal, discount, GST and the final amount.

## Features

- Items are stored as (name, price, qty) tuples in a list
- Discount: 10% above Rs.1000, 5% above Rs.500, otherwise none
- 18% GST is added after the discount
- Input validation for wrong or negative values
- Option to generate another bill

## Concepts used

Functions, loops, conditionals, strings, lists and tuples.

## How to run

1. Install Python 3
2. Download or clone this repository
3. Run this command in the project folder:

```
python shopping_bill.py
```

## Sample output

```
=============================================
                 FINAL BILL
=============================================
Item              Price   Qty       Total
---------------------------------------------
Notebook          60.00     5      300.00
Bag              450.00     1      450.00
Pen               10.00     4       40.00
---------------------------------------------
Subtotal                              790.00
Discount                              -39.50
GST (18%)                             135.09
=============================================
FINAL AMOUNT                          885.59
=============================================
```

## Author

Suhani Kesharwani
