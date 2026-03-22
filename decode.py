from stegano import lsb

hidden_message = lsb.reveal("output_stego.png")
print("🔍 Hidden Message:", hidden_message)
 