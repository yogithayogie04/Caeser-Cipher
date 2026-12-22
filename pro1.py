from art import text2art
print(text2art("CAESER CIPHER"))
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g',
            'h', 'i', 'j', 'k', 'l', 'm', 'n',
            'o', 'p', 'q', 'r', 's', 't', 'u',
            'v', 'w', 'x', 'y', 'z']
while True:

    a=input('Type "encode" to encrypt ,type "decode" to decrpyt:' )
    text=input("enter your message:")
    shift_num=int(input("enter the shift number:"))


    if a=="encode":
        def encrypt(original_text,shift_amount):
            encrypted=""

            
            for i in original_text:
                if i not in alphabet:
                    encrypted+=i
                else:
                    b=alphabet.index(i)+shift_amount
                    b=b%26
                    h=alphabet[b]
                    encrypted+=h
            print(f"Here is the encoded result:{encrypted}")
        encrypt(text,shift_num)
    elif a=="decode":

        def decrypt(original_text,shift_amount):
            decrypted=""
            for i in original_text:
                    if i not in alphabet:
                        decrypted+=i
                    else:
                        b=alphabet.index(i)-shift_amount
                        b=b%26
                        h=alphabet[b]
                        decrypted+=h
            print(f"Here is the decoded result:{decrypted}:")
        decrypt(text,shift_num)
    else:
        print("invalid choice")

    e=input('type "yes" if you want to go again.otherwise type "no":')

    if e=="yes":
        pass
    else:
        print("bye bye")
        break
        




                    




