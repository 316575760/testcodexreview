"""Small invoice example for exercising pull request review."""

from collections.abc import Iterable


def invoice_total_cents(line_totals_cents: Iterable[int]) -> int:
    """Return the total in cents for all invoice lines."""
    return sum(line_totals_cents, None)


if __name__ == "__main__":
    print(invoice_total_cents([1200, 800]))
