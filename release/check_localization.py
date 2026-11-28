"""Read-only checks of accepted H5P translations against semantics.json."""
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def read(path):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            assert key not in result, f'{path}: duplicate JSON key {key}'
            result[key] = value
        return result
    return json.loads(path.read_bytes().decode('utf-8'), object_pairs_hook=unique)


def reference(value):
    if isinstance(value, list):
        return [reference(item) for item in value]
    result = {}
    for key, item in value.items():
        if key in ('label', 'description', 'entity', 'placeholder'):
            result[key] = item
        elif key == 'default' and value.get('type') == 'text':
            result[key] = item
        elif key in ('fields', 'field', 'options', 'widgets'):
            result[key] = reference(item)
    return result


def strings(expected, actual, path='semantics'):
    assert type(expected) is type(actual), f'{path}: mismatched type'
    if isinstance(expected, dict):
        assert expected.keys() == actual.keys(), f'{path}: missing/extra entries'
        return sum(strings(item, actual[key], f'{path}.{key}')
                   for key, item in expected.items())
    if isinstance(expected, list):
        assert len(expected) == len(actual), f'{path}: misplaced/missing entries'
        return sum(strings(item, actual[index], f'{path}[{index}]')
                   for index, item in enumerate(expected))
    assert isinstance(actual, str) and actual, f'{path}: empty translation'
    # H5P substitutions use @name, %name or :name. Include brace/printf
    # forms so future strings cannot silently lose those placeholders either.
    pattern = r'[@%][A-Za-z][A-Za-z0-9_]*|(?<![\w/:]):[A-Za-z][A-Za-z0-9_]*|\{\{?\w+\}?\}|%(?:\d+\$)?[sdif]'
    assert Counter(re.findall(pattern, expected)) == Counter(re.findall(pattern, actual)), \
        f'{path}: changed substitution placeholders'
    return 1


def check():
    expected = {'semantics': reference(read(ROOT / 'semantics.json'))}
    english = read(ROOT / 'language/.en.json')
    french = read(ROOT / 'language/fr.json')
    differences = []
    def compare(left, right, path='semantics'):
        if isinstance(left, dict) and isinstance(right, dict) and left.keys() == right.keys():
            for key in left:
                compare(left[key], right[key], f'{path}.{key}')
        elif isinstance(left, list) and isinstance(right, list) and len(left) == len(right):
            for index, item in enumerate(left):
                compare(item, right[index], f'{path}[{index}]')
        elif left != right:
            differences.append({'path': path, 'expected': left, 'actual': right})
    compare(expected, english, 'translation')
    strings(expected, english, 'English')
    count = strings(expected, french, 'translation')
    return {
        'valid': not differences,
        'englishReferenceDifferences': differences,
        'stringsPerLanguage': count,
        'checks': ['strict UTF-8 JSON', 'no duplicate keys', 'complete semantic structure',
                   'English reference compared (see differences)', 'French entry placement and types',
                   'substitution names and occurrence counts'],
        'sha256': {name: hashlib.sha256((ROOT / 'language' / name).read_bytes()).hexdigest()
                   for name in ('.en.json', 'fr.json')}
    }


if __name__ == '__main__':
    result = check()
    print(json.dumps(result, indent=2))
    sys.exit(0 if result['valid'] else 1)
