import requests
import json
import argparse

def parse_input():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        '--address',
        required=True,
        help='number of round for the program to run'
    )

    args = parser.parse_args()
    return args


if __name__ == "__main__":
    url = parse_input()

    myobj = {
        'name': 'Chayada',
        'program': 'sids'
    }
        
    x = requests.post(url.address, data = json.dumps(myobj))
    output = json.loads(x.text)
    print(output['y'])