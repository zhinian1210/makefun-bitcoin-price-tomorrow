# Bitcoin Price Tomorrow: One Number, One Reason (entry program)
# Bounty: https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f
# $2, 3 places paid, FREE entry. Deadline: 2026-12-06 16:05 UTC.
#
# Rules: the program writes one short text to /output/entry.txt holding ONE
# exact Bitcoin price in USD for the Binance BTC/USDT daily close at
# 00:00 UTC on the day after the entry deadline, plus ONE sentence of
# reasoning. The text must be UTF-8, 1..280 characters. The program runs
# twice and both runs must write the same bytes, so the call is a constant.
import os

TEXT = ("$42,900 \u2014 the post-quantum security selloff that smashed $50,000 "
        "is still unwinding, and after the weak $45,028 close on Dec 5 "
        "sellers stay in control into a thin weekend book.")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))
