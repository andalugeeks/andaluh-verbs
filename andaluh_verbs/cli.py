import argparse
import sys
import json

from .core import (
    Conjugador,
    replace_ending,
    replace_first_h_letter,
    replace_first_x_letter,
    replace_uppercase_accent,
    replace_letter_k,
    replace_percent_symbol,
    verbo_mappings,
)


def get_request_params():
    parser = argparse.ArgumentParser(description='Generate Andaluz conjugations.')
    parser.add_argument('--q', '-q', help='Verb to conjugate', required=True)
    args = parser.parse_args()
    return {'q': [args.q]}


def output_json(data):
    print(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=False))


def main():
    params = get_request_params()
    query_values = params.get('q') or params.get('verb')
    if not query_values:
        raise SystemExit('A verb must be provided with --q.')

    query = query_values[0]
    query = verbo_mappings.get(query, query)
    query = replace_ending(query)
    query = replace_first_h_letter(query)
    query = replace_first_x_letter(query)
    query = replace_uppercase_accent(query)

    conjugador = Conjugador(query)
    conjugaciones = conjugador.conjugate()
    conjugaciones = replace_letter_k(conjugaciones)
    conjugaciones = replace_percent_symbol(conjugaciones)
    output_json(conjugaciones)
    conjugaciones = replace_percent_symbol(conjugaciones)
    output_json(conjugaciones)


if __name__ == '__main__':
    main()
