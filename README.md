# bug-zoo

A small Python library for running an online shop: carts, coupons, orders and invoices.

## Setup

```
pip install -r requirements-dev.txt
pytest
```

## How the shop works

| Module | What it does |
| --- | --- |
| `shop/cart.py` | Cart items, totals and the summary box on the cart page |
| `shop/discounts.py` | Coupon codes |
| `shop/vouchers.py` | Gift voucher tokens |
| `shop/holds.py` | Keeping an item aside while a shopper pays |
| `shop/dates.py` | Order dates, return deadlines and displayed times |
| `shop/names.py` | Customer names and greetings |
| `shop/invoices.py` | Building and printing invoices |

- Prices are in rupees and do not include GST, which is 18%.
- Each coupon can be used once per order. Different coupons can be combined.
- A cart can be empty. All of its figures are then zero.
- A gift voucher token is a campaign name, a dash and eight letters or digits.
- A stock hold lasts ten minutes from the moment it starts.
- Orders are stored in UTC. Customers see Indian time everywhere, including the invoice date.
- Orders can be returned until seven days after the order date.
- Customer names can be written in any language and are printed the way they were typed.

## Checks

Every push to `main` and every pull request runs the tests and a SonarQube Cloud scan.

## Credits

The code, tests and documentation in this repo were written with the help of Claude (Anthropic), an AI assistant.
