"""Check LED-network arithmetic and supplied measurements, not CAD or safety DRC.

Usage: python pcb_checks.py input.json
No packages, network access, file mutation or private CAD are required.
"""
import argparse
import json
from decimal import Decimal, InvalidOperation
from pathlib import Path


def positive_integer(value, name):
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ValueError(name + ' must be a positive integer')
    return value


def decimal_number(value, name):
    if isinstance(value, bool):
        raise ValueError(name + ' must be a finite number')
    try:
        result = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError(name + ' must be a finite number') from exc
    if not result.is_finite():
        raise ValueError(name + ' must be a finite number')
    return result


def topology_counts(data):
    p = positive_integer(data['P'], 'P')
    s = positive_integer(data['S'], 'S')
    c = positive_integer(data.get('channels', 1), 'channels')
    arrangement = data.get('arrangement')
    shared = data.get('shared_between_channels', 'none')
    if arrangement not in {'parallel-stages', 'parallel-strings'}:
        raise ValueError('Specify parallel-stages or parallel-strings explicitly')
    if shared not in {'none', 'positive', 'negative', 'both'}:
        raise ValueError('Invalid sharing of channel terminals')
    per_channel = s + 1 if arrangement == 'parallel-stages' else 2 + p * (s - 1)
    common_terminals = {'none': 0, 'positive': 1, 'negative': 1, 'both': 2}[shared]
    count = c * per_channel - (c - 1) * common_terminals
    result = {
        'P': p, 'S': s, 'channels': c, 'arrangement': arrangement,
        'led_count': p * s * c, 'nets_per_channel_before_terminal_sharing': per_channel,
        'led_network_nets': count, 'shared_between_channels': shared,
        'scope': 'Ideal uniform LED network only; not total nets of a driver/DOB circuit',
    }
    if arrangement == 'parallel-stages':
        result['explanation'] = f'{s - 1} internal nets + 2 terminal nets = {s + 1} nets per channel; K(k) and A(k+1) are the same net'
        result['stage_rule'] = 'stage k: P anodes on n(k-1), P cathodes on nk, k=1..S'
    else:
        result['explanation'] = f'2 common terminal nets + {p} * {s - 1} separate internal nets = {per_channel} nets per channel'
    if 'driver_current_a' in data:
        current = decimal_number(data['driver_current_a'], 'driver_current_a')
        if current < 0:
            raise ValueError('Current cannot be negative')
        result['ideal_led_current_a'] = str(current / p)
        result['current_assumption'] = 'Supplied current is for ONE channel and divides equally; sharing is not guaranteed in hardware'
    return result


def check_measurements(items):
    results = []
    seen = set()
    for item in items:
        ident = item.get('id')
        if not isinstance(ident, str) or not ident.strip() or ident in seen:
            raise ValueError('Use a unique nonblank id for each location and measured quantity')
        seen.add(ident)
        value = item.get('value')
        minimum = item.get('minimum')
        preferred = item.get('preferred_minimum')
        row = {'id': ident, 'mandatory_status': 'unknown', 'preference_status': 'not_specified'}
        if value is not None and minimum is not None:
            v = decimal_number(value, 'value')
            m = decimal_number(minimum, 'minimum')
            row['mandatory_status'] = 'pass' if v >= m else 'fail'
            row['mandatory_shortfall'] = str(max(m - v, Decimal('0')))
        if preferred is not None:
            target = decimal_number(preferred, 'preferred_minimum')
            if minimum is not None and target < decimal_number(minimum, 'minimum'):
                raise ValueError('Preferred minimum must not be lower than mandatory minimum')
            row['preference_status'] = 'unknown' if value is None else ('met' if decimal_number(value, 'value') >= target else 'not_met')
        results.append(row)
    return {
        'results': results,
        'mandatory_failure_count': sum(r['mandatory_status'] == 'fail' for r in results),
        'unverified_count': sum(r['mandatory_status'] == 'unknown' for r in results),
        'preference_not_met_count': sum(r['preference_status'] == 'not_met' for r in results),
        'scope': 'Comparison of supplied values only; no CAD measurement or whole-board DRC',
        'whole_board_compliance': 'not_determined',
    }


def check(data):
    result = {}
    if 'topology' in data:
        result['topology'] = topology_counts(data['topology'])
    if 'measurements' in data:
        result['measurements'] = check_measurements(data['measurements'])
    if not result:
        raise ValueError('Provide topology and/or measurements')
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding='utf-8-sig'))
        print(json.dumps(check(data), ensure_ascii=False, indent=2))
    except (ValueError, KeyError, TypeError) as exc:
        parser.exit(2, 'Invalid input: ' + str(exc) + '\n')
