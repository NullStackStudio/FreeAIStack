"""Print catalog coverage and pending reviews without external dependencies."""
import argparse
import json
from collections import Counter
from pathlib import Path

DEFAULT = Path(__file__).resolve().parents[1] / 'data' / 'resources.json'


def summarize(entries):
    return {
        'total': len(entries),
        'categories': dict(sorted(Counter(str(e.get('category') or 'Uncategorized') for e in entries).items())),
        'pending_reviews': sorted(str(e.get('name', 'Unnamed')) for e in entries if not e.get('review_date')),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--catalog', type=Path, default=DEFAULT)
    args = parser.parse_args()
    try:
        data = json.loads(args.catalog.read_text(encoding='utf-8'))
        entries = data.get('resources') if isinstance(data, dict) else data
        if not isinstance(entries, list) or not all(isinstance(e, dict) for e in entries):
            raise ValueError('Expected a list of resource objects')
    except (OSError, ValueError) as exc:
        parser.exit(1, f'Catalog error: {exc}\n')
    print(json.dumps(summarize(entries), indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
