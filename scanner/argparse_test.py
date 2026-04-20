import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--target", required=True)
parser.add_argument("--ports", required=True)

args = parser.parse_args()

print("Target:", args.target)
print("Ports:", args.ports)