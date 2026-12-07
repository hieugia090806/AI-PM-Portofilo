print("-- Day 02 - Bill Splitter --")
AUD_TO_VND = 16500

#-- calculate_tip() function. --#
def calculate_tip(bill, tip_percent):
    return round(bill * tip_percent / 100, 2)

#-- split_bill() function. --#
def split_bill(bill, people, tip_percent=0):
    total = bill + calculate_tip(bill, tip_percent)
    return round(total / people, 2)
    
#-- aud_to_vnd() function. --#
def aud_to_vnd(amount, rate=AUD_TO_VND):
    return int(amount * rate)

#-- make_change() function. --#
def make_change(amount_vnd):
    n500 = amount_vnd // 500000
    amount_vnd %= 500000
    n200 = amount_vnd // 200000
    amount_vnd %= 200000
    n100 = amount_vnd // 100000
    amount_vnd %= 100000
    n50 = amount_vnd // 50000
    amount_vnd %= 50000
    n20 = amount_vnd // 20000
    amount_vnd %= 20000
    n10 = amount_vnd // 10000
    amount_vnd %= 10000
    return (n500, n200, n100, n50, n20, n10, amount_vnd)
    
#-- seconds_to_hms() function. --#
def seconds_to_hms(seconds):
    hours = seconds // 3600
    remainder = seconds % 3600
    minutes = remainder // 60
    secs = remainder % 60
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"

#-- main() function. --#
def main():
    bill = float(input("Enter the total bill amount (AUD): "))
    tip_percent = float(input("Enter the tip percentage: "))
    people = int(input("Enter the number of people to split the bill: "))

    tip = calculate_tip(bill, tip_percent)
    per_person_share_aud = split_bill(bill, people, tip_percent)
    per_person_share_vnd = aud_to_vnd(per_person_share_aud)
    print(f"Tip amount: ${tip:,.2f}")
    print(f"Per person share (AUD): ${per_person_share_aud:,.2f}")
    print(f"Per person share (VND): {per_person_share_vnd:,}")
    print(f"Change breakdown: {make_change(per_person_share_vnd)}")

if __name__ == "__main__":
    main()
