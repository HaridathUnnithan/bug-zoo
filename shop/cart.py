"""The shopping cart."""

from dataclasses import dataclass
from decimal import Decimal

from shop.discounts import is_known_coupon, normalize_code, total_discount
from shop.money import GST_RATE, to_money


@dataclass
class CartItem:
    name: str
    price: Decimal
    quantity: int = 1

    @property
    def line_total(self):
        return self.price * self.quantity


class Cart:
    def __init__(self):
        self.items = []
        self.coupons = []

    def add(self, name, price, quantity=1):
        """Add an item. Adding the same item again increases its quantity."""
        if quantity < 1:
            raise ValueError("quantity must be at least 1")
        for item in self.items:
            if item.name == name:
                item.quantity += quantity
                return
        self.items.append(CartItem(name, to_money(price), quantity))

    def remove(self, name):
        """Take an item out of the cart, whatever its quantity."""
        self.items = [item for item in self.items if item.name != name]

    def apply_coupon(self, code):
        """Apply a coupon code. Returns True if it was accepted, False if not."""
        code = normalize_code(code)
        if not is_known_coupon(code) or code in self.coupons:
            return False
        self.coupons.append(code)
        return True

    def subtotal(self):
        return sum((item.line_total for item in self.items), Decimal("0"))

    def discount(self):
        return total_discount(self.coupons, self.subtotal())

    def tax(self):
        return sum((to_money(item.line_total * GST_RATE) for item in self.items), Decimal("0"))

    def total(self):
        """The amount shown on the order page."""
        return to_money(self.subtotal() + self.tax() - self.discount())

    def summary(self):
        """The figures shown in the box at the top of the cart page."""
        count = sum(item.quantity for item in self.items)
        subtotal = self.subtotal()
        avg_price = to_money(subtotal / count) if count > 0 else Decimal("0.00")
        return {
            "item_count": count,
            "subtotal": to_money(subtotal),
            "average_item_price": avg_price,
            "total": self.total(),
        }
