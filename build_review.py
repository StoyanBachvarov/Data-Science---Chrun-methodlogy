"""Build a fresh review copy locally. Never write the identifier mappings."""
import csv
import gzip
import secrets
from datetime import date
from decimal import Decimal

from sales import LOCAL, REVIEW, purchase_dates


def build():
    # Only these source columns may contribute to the review dataset.
    fields = {
        "Дата на фактурата": "date", "Номер на фактурата": "INV",
        "Номер на Клиента": "C", "Име на Клиента": "customer_label",
        "Арт номер": "ITEM", "Количество": "quantity", "Оборот": "sign",
        "ТП": "REP", "Име на ТП": "rep_label",
        "ПГ1": "G1", "ПГ2": "G2", "ПГ3": "G3",
        "ТП, на което се води клиентът сега": "REP",
        "Име на ТП, на което се води": "assigned_label", "SO No.": "SO",
    }
    maps = {}
    used = set()

    def alias(role, value):
        if not value:
            return ""
        lookup = maps.setdefault(role, {})
        if value not in lookup:
            token = role + "-" + secrets.token_hex(5).upper()
            while token in used:
                token = role + "-" + secrets.token_hex(5).upper()
            used.add(token)
            lookup[value] = token
        return lookup[value]

    def label(token, company=False):
        if not token:
            return ""
        number = int(token.split("-")[1], 16)
        first = "青云星海竹月松泉雪风山川春秋晨光" if company else "李王林陈周吴赵孙郑许杨马徐黄张罗"
        second = "安宁明华新远清和乐阳文雨秀平欣杰"
        name = first[number % 16] + second[(number // 16) % 16]
        return ("虚构" + name + "公司" if company else "虚构" + name) + "-" + token

    REVIEW.parent.mkdir(exist_ok=True)
    tmp = REVIEW.with_suffix(".partial.gz")
    with LOCAL.open(encoding="utf-8-sig", newline="") as source, gzip.open(
        tmp, "wt", encoding="utf-8-sig", newline="", compresslevel=5
    ) as dest:
        reader = csv.reader(source)
        header = next(reader)
        columns = [(header.index(key), role) for key, role in fields.items()]
        writer = csv.writer(dest)
        writer.writerow(["Sales_Sign" if key == "Оборот" else key for key in fields])
        for n, row in enumerate(reader, 1):
            output = []
            for index, role in columns:
                value = row[index].strip()
                if role == "date":
                    value = date.fromisoformat(value).isoformat()
                elif role == "quantity":
                    quantity = Decimal(value)
                    if not quantity.is_finite():
                        raise ValueError("Invalid quantity")
                    value = str(quantity)
                elif role == "sign":
                    amount = Decimal(value)
                    value = (amount > 0) - (amount < 0)
                elif role.endswith("_label"):
                    value = label(output[-1], role == "customer_label")
                else:
                    value = alias(role, value)
                output.append(value)
            writer.writerow(output)
    if n != 646552:
        raise ValueError("Unexpected source size")
    with gzip.open(tmp, "rt", encoding="utf-8-sig", newline="") as check:
        rows = csv.reader(check, strict=True)
        next(rows)
        if sum(len(r) == len(fields) for r in rows) != n:
            raise ValueError("Unexpected review file dimensions")
    original = purchase_dates(LOCAL)
    expected = {(maps["C"][c], maps["G1"][g]): days for (c, g), days in original.items()}
    # Read the compressed file back before replacing any existing review copy.
    if purchase_dates(tmp) != expected:
        raise ValueError("Purchase dates changed")
    tmp.replace(REVIEW)
    print(n, "rows,", len(expected), "histories,", sum(map(len, expected.values())), "dates")
    print({role: len(mapping) for role, mapping in maps.items()})


if __name__ == "__main__":
    build()
