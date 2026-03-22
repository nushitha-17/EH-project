from stegano import lsb

# Hide a secret message inside an image
secret_message = "Nushitha is Crazy" 

stego_image = lsb.hide("image.png", secret_message)
stego_image.save("output_stego.png")

print("✅ Message hidden successfully in output_stego.png")
