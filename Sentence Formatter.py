def stringToSentences(sent: str) -> str:
    sentence = list(sent)
    punctuation = [".", "?", "!"]
    for i in range(0, len(sentence) - 1):
        if sentence[i] in punctuation:
            if sentence[i + 1] == " ":
                del sentence[i + 1]
            sentence.insert(i + 1, "\n\n")
    return "".join(sentence)

def main():
    isRunning = True
    while isRunning:
        paragraph = input("Type in a paragraph or type Q to quit.")
        match (paragraph):
            case "Q":
                break
            case _:
                print(f"\nYour new paragraph broken up is:\n\n{stringToSentences(paragraph)}\n\n")

if __name__ == "__main__":
    main()



