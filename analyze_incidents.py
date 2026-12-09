"""Count reported incident codes in the group's yearly coding files."""
import argparse
import csv
import re
from collections import Counter
from pathlib import Path
from uuid import UUID

CODES = {
    'Affected_service': 'EHR IMG LAB SCH PHR COM NET FIN ADM OTH UNK',
    'Operational_effect': 'UNA DEG DEL DIS UNAFF UNK',
    'Care_delivery_effect': 'CARE-D CARE-L CARE-DIV CARE-M CARE-N CARE-U',
    'Workaround': 'PAPER MANUAL ALT BACKUP DIVERT NONE UNK',
    'Recovery_milestone': 'TECH OPS CARE FULL PART ONGOING UNK',
    'Continuing_limitations': 'REPORTED REPORTED_ABSENT NOT_REPORTED',
    'evidence_status': 'REPORTED REPORTED_ABSENT NOT_REPORTED CONFLICTING',
}


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return [{k.strip(): (v or '').strip() for k, v in row.items() if k is not None}
                for row in csv.DictReader(f)]


def extract_codes(value, allowed):
    # Only read code prefixes, not words inside the evidence description.
    pattern = '|'.join(sorted(allowed, key=len, reverse=True))
    token = rf'(?:{pattern})(?![\w-])'
    prefix = rf'({token}(?:\s*[,;/]\s*{token})*)'
    found = set()
    for match in re.finditer(rf'(?:^|;)\s*{prefix}(?=\s*(?:[\u2014\u2013]| - |$|;))', value):
        found.update(re.split(r'\s*[,;/]\s*', match.group(1)))
    return found


def write_csv(path, header, rows):
    with path.open('w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=Path('.'))
    parser.add_argument('--out', type=Path, default=Path('analysis_results'))
    parser.add_argument('--allow-partial', action='store_true')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    issues, counts, coverage, matrix = [], Counter(), Counter(), []
    for year in range(2020, 2024):
        log = args.repo / f'exclusion_log_{year}.csv'
        coding = args.repo / f'{year}_incident_coding.csv'
        if not log.exists():
            issues.append(f'{year}: missing exclusion log')
            continue
        selected = {r['uuid'] for r in read_csv(log) if r.get('decision', '').lower() == 'accepted'}
        if len(selected) != 6:
            issues.append(f'{year}: expected 6 accepted UUIDs, found {len(selected)}')
        if not coding.exists():
            issues.append(f'{year}: missing coding file')
            continue
        seen = set()
        for row in read_csv(coding):
            uid = row.get('UUID', '')
            try:
                UUID(uid)
            except ValueError:
                issues.append(f'{year}: invalid UUID or repeated header {uid!r}')
                continue
            if uid not in selected or uid in seen:
                issues.append(f'{year}: unexpected or duplicate UUID {uid}')
                continue
            seen.add(uid)
            coverage[year] += 1
            parsed = {}
            for field, options in CODES.items():
                parsed[field] = extract_codes(row.get(field, ''), options.split())
                if not parsed[field]:
                    issues.append(f'{year} {uid}: missing or unrecognized {field}')
                    counts[year, field, 'UNPARSED'] += 1
                for code in parsed[field]:
                    counts[year, field, code] += 1
            for service in parsed['Affected_service'] - {'UNK'}:
                for effect in parsed['Care_delivery_effect']:
                    matrix.append((year, uid, service, effect))
            if not row.get('Source_URL') or not row.get('Supporting_Evidence'):
                issues.append(f'{year} {uid}: missing source or supporting evidence')
        for uid in sorted(selected - seen):
            issues.append(f'{year}: missing coding for {uid}')
    (args.out / 'validation.txt').write_text('\n'.join(issues) or 'No structural issues found. Evidence still requires human review.', encoding='utf-8')
    if issues and not args.allow_partial:
        print('Validation issues found. See validation.txt. Use --allow-partial for draft results.')
        return 1
    write_csv(args.out / 'code_counts.csv', ['year', 'category', 'code', 'incident_count', 'coded_incidents'],
              [(y, f, c, counts[y, f, c], coverage[y]) for y in range(2020, 2024)
               for f, options in CODES.items() for c in options.split() + ['UNPARSED']])
    m = Counter((s, e) for _, _, s, e in matrix)
    write_csv(args.out / 'service_care_cooccurrence.csv', ['service', 'care_effect', 'incident_count'],
              [(s, e, n) for (s, e), n in sorted(m.items())])
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print('CSV results saved. Install matplotlib to generate graphs.')
        return 0
    for field, options in CODES.items():
        codes = options.split()
        totals = [sum(counts[y, field, c] for y in range(2020, 2024)) for c in codes]
        fig, ax = plt.subplots(figsize=(9, 5))
        ax.barh(codes[::-1], totals[::-1])
        ax.set_xlabel('Number of coded incident records')
        ax.set_title(f'{field.replace("_", " ")} (n={sum(coverage.values())}, {"draft" if issues else "structurally validated"})')
        ax.xaxis.get_major_locator().set_params(integer=True)
        fig.tight_layout()
        fig.savefig(args.out / f'{field}.png', dpi=160)
        plt.close(fig)
    print(f'Analyzed {sum(coverage.values())} coded records. See {args.out}.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
