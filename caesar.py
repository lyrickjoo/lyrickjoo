def rotate_string(text, rot):
    rotated = ''
    for char in text:
        if char.isupper():
            rotated += chr((ord(char) - ord('A') + rot) % 26 + ord('A'))
        elif char.islower():
            rotated += chr((ord(char) - ord('a') + rot) % 26 + ord('a'))
        else:
            rotated += char
    return rotated