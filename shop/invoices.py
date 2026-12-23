"""Invoices for completed orders."""

from shop.dates import order_date
from shop.money import GST_RATE, format_money, to_money
from shop.names import clean_name, greeting


def invoice_total(cart):
    """The amount payable printed at the bottom of the invoice."""
    subtotal = cart.subtotal()
    tax = to_money(subtotal * GST_RATE)
    return to_money(subtotal + tax - cart.discount())


def build_invoice(number, customer, cart, placed_at):
    """Collect everything that is printed on an invoice."""
    return {
        "number": number,
        "customer": clean_name(customer),
        "greeting": greeting(customer),
        "date": order_date(placed_at),
        "lines": [(item.name, item.quantity, item.line_total) for item in cart.items],
        "discount": cart.discount(),
        "total": invoice_total(cart),
    }


def render_invoice(invoice):
    """Return the invoice as plain text."""
    rows = [
        f"INVOICE {invoice['number']}",
        f"Date: {invoice['date'].isoformat()}",
        "",
        invoice["greeting"],
        "",
    ]
    for name, quantity, line_total in invoice["lines"]:
        rows.append(f"{quantity} x {name}: {format_money(line_total)}")
    rows.append(f"Discount: {format_money(invoice['discount'])}")
    rows.append(f"Total (including GST): {format_money(invoice['total'])}")
    return "\n".join(rows)
