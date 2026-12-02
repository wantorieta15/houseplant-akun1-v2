#!/usr/bin/env python3
"""The Houseplant's Complaint — Akun 1 (reviser rewrite).

A monstera, dry and sarcastic, bills its owner for a week of unpaid
oxygen. The entry text is assembled from its two beats — the neglect
and the invoice — by a small complaint object, then handed to a
separate writer that owns the output directory and file permissions.
"""

import os


class HouseplantComplaint:
    """One grievance from a neglected monstera, in two beats."""

    def __init__(self, neglected_days=7):
        self.neglected_days = neglected_days

    def neglect_beat(self):
        week = "a week" if self.neglected_days == 7 else "%d days" % self.neglected_days
        return "You forgot me for %s, " % week

    def invoice_beat(self):
        return "so I've started charging rent for the oxygen you've been breathing."

    def compose(self):
        return self.neglect_beat() + self.invoice_beat()


class EntryValidator:
    """Check the finished complaint reads as one complete sentence."""

    REQUIRED_WORDS = ("oxygen", "rent")

    @classmethod
    def check(cls, text):
        if not text.endswith("."):
            raise ValueError("entry must end with a period")
        for word in cls.REQUIRED_WORDS:
            if word not in text:
                raise ValueError("entry is missing %r" % word)
        return text


def resolve_output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(text, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    return path


def build_entry():
    """Compose the complaint, then validate it before it is written."""
    complaint = HouseplantComplaint(neglected_days=7)
    return EntryValidator.check(complaint.compose())


def main():
    write_entry(build_entry(), resolve_output_dir())


if __name__ == "__main__":
    main()
