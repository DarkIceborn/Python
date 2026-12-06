#1. Create a function called encrypt() that takes the original_text and shift_amount as inputs. Inside the function, shift each letter of the original_text by the shift_amount and return the encrypted text. Make sure to handle wrapping around the alphabet if the shift goes past 'z'.
#2. Call the encrypt() function with a sample text and shift amount, and print the result.

alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")
text = input("Type your message:\n").lower()
shift = int(input("Type the shift number:\n"))

'''
def encrypt(original_text, shift_amount):
    encrypted_text = ""
    for letter in original_text:
        if letter in alphabet:
            position = alphabet.index(letter) #.index returns the index of the first occurrence of the specified value
            new_position = (position + shift_amount) % 26 # % 26 ensures wrapping around the alphabet
            encrypted_text += alphabet[new_position] #Add the encrypted letter to the result
        else:
            encrypted_text += letter  # Non-alphabet characters are added unchanged
    return encrypted_text

# Call the encrypt function and print the result
print(f"Encrypted message: {encrypt(text, shift)}")

'''

#3. Create a function called decrypt() that takes the encrypted_text and shift_amount as inputs. Inside the function, shift each letter of the encrypted_text back by the shift_amount and return the decrypted text. Make sure to handle wrapping around the alphabet if the shift goes past 'a'.
#4. Call the decrypt() function with the encrypted text and shift amount, and print the result.
#5. Combine the encrypt() and decrypt() functions into a single function called caesar() that takes the text, shift amount, and direction ('encode' or 'decode') as inputs. Inside the function, call either encrypt() or decrypt() based on the direction input and return the result.


'''
def decrypt(encrypted_text, shift_amount):
    decrypted_text = ""
    for letter in encrypted_text:
        if letter in alphabet:
            position = alphabet.index(letter)
            new_position = (position - shift_amount) % 26 # % 26 ensures wrapping around the alphabet
            decrypted_text += alphabet[new_position]
        else:
            decrypted_text += letter
    return decrypted_text

# Call the decrypt function and print the result
print(f"Decrypted message: {decrypt(text, shift)}")
'''
def caesar(original_text, shift_amount, encode_or_decode):
    output_text = ""

    for letter in original_text:
        if letter in alphabet:
            position = alphabet.index(letter) # If letter is in alphabet, we ask for its index number.

            if encode_or_decode == "decode":
                shifted_position = position - shift_amount
            else:
                shifted_position = position + shift_amount

            shifted_position %= len(alphabet)
            output_text += alphabet[shifted_position]
        else:
            output_text += letter

    return output_text

result = caesar(
    original_text=text,
    shift_amount=shift,
    encode_or_decode=direction
)

print(f"Output text: {result}")

