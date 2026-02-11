alphabet=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']


def encryption(plain_text,shift_key):
    cipher_text=""
    for char in encryption:
        position=alphabet.index(char)
        new_position=position+shift_key
        cipher_text+=alphabet[new_position]




what_to_do = input("Type 'encrypt' for encryption, type ''decrypt' for decryptiom:\n ")
text = input("Type your message:\n")
shift=int(input("Enter shift key:\n"))
if what_to_do == 'encrypt':
    encryption(text,shift)
else if what_to_do == 'encrypt':
    decryption(text,shift)