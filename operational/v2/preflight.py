"""Resolve an explicit trusted knowledge topic before a model turn, without inference."""
import argparse,importlib.util,json,pathlib
HERE=pathlib.Path(__file__).resolve().parent
def packet(topic,version):
    # The fixed local provider validates topic, version, source hashes and response cap.
    spec=importlib.util.spec_from_file_location("orca_provider",HERE.parent/"provider.py")
    provider=importlib.util.module_from_spec(spec);spec.loader.exec_module(provider)
    result=provider.Knowledge().lookup({"topic":topic,"version":version,"mode":"procedure"})
    value=provider.encode(result)
    if len(value.encode())>provider.MAX_PROCEDURE:raise ValueError("packet exceeds cap")
    return value
def main():
    a=argparse.ArgumentParser();a.add_argument("topic");a.add_argument("version");x=a.parse_args()
    print(packet(x.topic,x.version))
if __name__=="__main__":main()
