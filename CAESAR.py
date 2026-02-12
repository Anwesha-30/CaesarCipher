alphabet=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']


def encryption(plain_text,shift_key):
    cipher_text=""
    for char in encryption:
        if char in alphabet:
            position=alphabet.index(char)
            new_position=(position+shift_key)%26
            cipher_text+=alphabet[new_position]
        else:# suppose hello 123  so for 123
            cipher_text+=char
    print("Here's is the text after encryption: {cipher_text}")

def decryption(cipher_text,shift_key):
    plain_text=""
   
    for char in decryption:
         if char in alphabet:
            position=alphabet.index(char)
            new_position=(position-shift_key)%26
            plain_text+=alphabet[new_position]
    print("Here's the text after decryption:{plain_text}")
flag = False
while not flag:
    what_to_do = input("Type 'encrypt' for encryption, type ''decrypt' for decryptiom:\n ")
    text = input("Type your message:\n")
    shift=int(input("Enter shift key:\n"))
    if what_to_do == 'encrypt':
        encryption(text,shift)
    elif what_to_do == 'encrypt':
        decryption(text,shift)
    play_again=input("Type 'yes' to continue, type 'no' to exit.\n")
    if play_again=='no':
        flag=True
        print("Have a nice day...Bye!")