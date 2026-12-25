import os
TEXT = "I hid the snacks for your own good; the cheese is in witness protection and I'm not at liberty to say where."
def main():
    assert len(TEXT) <= 160
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt", "w").write(TEXT + "\n")
    print(TEXT)
if __name__ == "__main__":
    main()
