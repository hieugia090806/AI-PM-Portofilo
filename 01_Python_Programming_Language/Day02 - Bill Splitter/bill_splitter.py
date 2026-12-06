"""Day 02: Bill Splitter. Fill in every TODO, then run: python -m pytest -v"""

AUD_TO_VND = 16500


def calculate_tip(bill, tip_percent):
    """Return the tip amount, rounded to 2 decimals."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def split_bill(bill, people, tip_percent=0):
    """Return what each person pays (bill + tip) / people, rounded to 2 decimals."""
    # TODO: reuse calculate_tip
    raise NotImplementedError("TODO: implement this")


def aud_to_vnd(amount, rate=AUD_TO_VND):
    """Return the amount converted to VND as an int (rounded)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def make_change(amount_vnd):
    """Return (n500k, n200k, n100k, n50k, n20k, n10k, leftover).

    Largest notes first. Use only // and %, no loops.
    """
    # TODO: n500 = amount_vnd // 500000; amount_vnd = amount_vnd % 500000; ...
    raise NotImplementedError("TODO: implement this")


def seconds_to_hms(seconds):
    """Return 'HH:MM:SS' for a number of seconds, e.g. 3725 -> '01:02:05'."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def main():
    # TODO: read bill (float), tip percent (float), people (int)
    # TODO: print tip, per person share (AUD and VND) and the make_change line
    #       use f"{value:,.2f}" and f"{value:,}" for nice numbers
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    main()
