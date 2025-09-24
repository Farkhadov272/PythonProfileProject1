system_convertor = {
    'A': '01',
    'B': '1000',
    'C': '1010',
    'D': '100',
    'E': '0',
    'F': '0010',
    'G': '110',
    'H': '0000',
    'I': '00',
    'J': '0111',
    'K': '101',
    'L': '0100',
    'M': '11',
    'N': '10',
    'O': '111',
    'P': '0110',
    'Q': '1101',
    'R': '010',
    'S': '000',
    'T': '1',
    'U': '001',
    'V': '0001',
    'W': '011',
    'X': '1001',
    'Y': '1011',
    'Z': '1100',
    '1': '01111',
    '2': '00111',
    '3': '00011',
    '4': '00001',
    '5': '00000',
    '6': '10000',
    '7': '11000',
    '8': '11100',
    '9': '11110',
    '0': '11111'
}


def morser(input_text):
    morsed_text = ''
    for i in input_text.upper():
        if i == ' ':
            morsed_text += ' '
        for k in system_convertor:
            if i == k:
                morsed_text += system_convertor[k]
                morsed_text += ' '
    return morsed_text


def unmorser(input_text):
    unmorsed = ''
    split_text = input_text.split(' ')

    for i in split_text:
        if i=='':
            unmorsed+=' '
        for key in system_convertor:
            if i==system_convertor[key]:
                unmorsed+=key
    return unmorsed.lower()


condition = True
while condition:
    choice = input('Do you want to encode/decode (type encode/decode/exit): ').lower()

    if choice=='encode':
        text = input("Enter a text to encode: ")
        print(morser(text))

    elif choice=='decode':
        text = input("Enter a text to decode: ")
        print(unmorser(text))

    elif choice=='exit':
        condition = False

    else:
        print("Enter valid command!")
