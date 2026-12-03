import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--agent_workspace', required=False)
    args = parser.parse_args()
    return True
