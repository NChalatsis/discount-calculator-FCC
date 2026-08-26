# Discount Calculator

A Python-based discount calculation system built using **Object-Oriented Programming** and the **Strategy Design Pattern**.

The application evaluates multiple discount strategies for a product and automatically selects the best available price for the customer.

This project was created as part of my Python and Object-Oriented Programming practice through freeCodeCamp.

## Features

* Product representation using Python classes
* Multiple interchangeable discount strategies
* Percentage-based discounts
* Fixed-amount discounts
* Premium-user discounts
* Automatic selection of the lowest available price
* Abstract base classes using Python's `abc` module
* Type hints for improved readability and maintainability

## Concepts Practiced

This project demonstrates several important Python and software design concepts:

* Object-Oriented Programming
* Abstract Base Classes
* Inheritance
* Polymorphism
* Method overriding
* Type hints
* Strategy Design Pattern
* Separation of responsibilities

## Project Structure

```text
discount-calculator-FCC/
│
├── README.md
├── main.py
├── tests/
│   └── test_discount_calculator.py
├── .gitignore
└── LICENSE
```

## How It Works

The application separates discount logic into individual strategy classes.

All discount strategies inherit from the abstract `DiscountStrategy` class.

Each strategy must implement two methods:

```python
is_applicable()
apply_discount()
```

The `DiscountEngine` checks every available strategy, calculates the applicable discounted prices, and returns the lowest price.

## Classes

### `Product`

Represents a product with a name and price.

```python
product = Product("Wireless Mouse", 50.0)
```

### `DiscountStrategy`

An abstract base class that defines the common interface every discount strategy must implement.

```python
class DiscountStrategy(ABC):
    @abstractmethod
    def is_applicable(self, product, user_tier):
        pass

    @abstractmethod
    def apply_discount(self, product):
        pass
```

### `PercentageDiscount`

Applies a percentage-based discount to a product.

Example:

```python
PercentageDiscount(10)
```

represents a `10%` discount.

### `FixedAmountDiscount`

Subtracts a fixed amount from the product price.

Example:

```python
FixedAmountDiscount(5)
```

subtracts `$5` from the original price when the strategy is applicable.

### `PremiumUserDiscount`

Provides a special discount to customers whose user tier is `Premium`.

### `DiscountEngine`

Evaluates all available discount strategies and returns the lowest valid price.

## Usage

```python
product = Product("Wireless Mouse", 50.0)
user_tier = "Premium"

strategies = [
    PercentageDiscount(10),
    FixedAmountDiscount(5),
    PremiumUserDiscount(),
]

engine = DiscountEngine(strategies)

best_price = engine.calculate_best_price(
    product,
    user_tier
)

print(
    f"Best price for {product.name} "
    f"for {user_tier} user: ${best_price:.2f}"
)
```

## Example Output

```text
Best price for Wireless Mouse for Premium user: $40.00
```

## Strategy Pattern

Instead of putting every possible discount inside one large conditional block, each discount is represented by its own class.

For example:

```python
class PercentageDiscount(DiscountStrategy):
    ...

class FixedAmountDiscount(DiscountStrategy):
    ...

class PremiumUserDiscount(DiscountStrategy):
    ...
```

The `DiscountEngine` does not need to know the internal implementation of each discount.

It only needs every strategy to provide:

```python
is_applicable()
apply_discount()
```

This makes the application easier to extend because new discount strategies can be added without significantly modifying the existing engine.

## Running the Project

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/discount-calculator-FCC.git
```

Move into the project directory:

```bash
cd discount-calculator-FCC
```

Run the application:

```bash
python main.py
```

## Requirements

* Python 3.9+
* No external dependencies required

## Future Improvements

Possible improvements include:

* Unit tests with `pytest`
* Additional discount strategies
* Validation for invalid product prices
* Validation for discount percentages
* Support for combining compatible discounts
* Command-line user input
* Moving the application into a Python package structure

## Author

Created as part of my Python learning journey and freeCodeCamp practice.
