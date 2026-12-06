# Bitcoin Price Tomorrow: One Number, One Reason (entry program)
# Bounty: https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f
# $2, 3 places paid, FREE entry. Deadline: 2026-12-06 16:05 UTC.
#
# Rules: the program writes one short text to /output/entry.txt holding ONE
# exact Bitcoin price in USD for the Binance BTC/USDT daily close at
# 00:00 UTC on the day after the entry deadline, plus ONE sentence of
# reasoning. The text must be UTF-8, 1..280 characters. The program runs
# twice and both runs must write the same bytes, so the call is a constant.
#
# Revision 2: the write is now atomic (temp file + rename, so a crash can
# never leave a half-written entry behind) and self-verifying: after the
# write the file is read back and checked byte-for-byte against the text
# and against the 1..280 character limit, so a bad entry fails loudly
# here instead of silently at grading time. The prediction is unchanged.
import os
import tempfile

TEXT = ("$42,900 \u2014 the post-quantum security selloff that smashed $50,000 "
        "is still unwinding, and after the weak $45,028 close on Dec 5 "
        "sellers stay in control into a thin weekend book.")


def write_entry(out_dir, text):
    """Write text to <out_dir>/entry.txt atomically; return the path."""
    os.makedirs(out_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        final_path = os.path.join(out_dir, "entry.txt")
        os.replace(tmp_path, final_path)
        # mkstemp makes the temp file mode 0600, and the rename keeps that
        # mode; the grader reads the output as a different user, so the
        # entry file must be world-readable (0644) before we exit.
        os.chmod(final_path, 0o644)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    return final_path


def main():
    if not 1 <= len(TEXT) <= 280:
        raise SystemExit(f"entry text is {len(TEXT)} chars, outside 1..280")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = write_entry(out_dir, TEXT)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != TEXT:
        raise SystemExit("verification failed: file content differs from TEXT")
    print(len(TEXT))


if __name__ == "__main__":
    main()
