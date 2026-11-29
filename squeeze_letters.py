def squeeze_letters(text):
    text = list(text)
    count = 1
    squeezed = ""

    if len(text) <= 1: return "".join(text)

    for i in range(len(text)):
        if i == len(text)-1:
            squeezed += f"{text[i]}{count if count > 1 else ""}"
        elif text[i] == text[i + 1]:
            count += 1
        else: 
            squeezed += f"{text[i]}{count if count > 1 else ""}"
            count = 1 

    return squeezed