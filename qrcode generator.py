import qrcode
import os
from datetime import datetime

def generate_qr_code():
    """
    Prompts the user for a URL and generates a QR code image file.
    """
    print("✨ QR Code Generator Script ✨")

    # 1. Get URL input from the user
    # Note: It's good practice to ensure the URL includes the protocol (http:// or https://)
    url = input("Enter the URL to encode (e.g., https://www.google.com): ").strip()

    if not url:
        print("❌ Error: URL cannot be empty. Exiting.")
        return

    # 2. Configure and create the QR code object
    try:
        # Create a QR code instance
        qr = qrcode.QRCode(
            version=1,  # Controls the size of the QR Code (1 is the smallest)
            error_correction=qrcode.constants.ERROR_CORRECT_L, # Low error correction
            box_size=10,  # How many pixels each box/dot of the QR code is
            border=4,     # How thick the border around the QR Code is
        )

        # Add the data (URL) to the QR code
        qr.add_data(url)
        qr.make(fit=True)

        # Create an image from the QR Code instance
        img = qr.make_image(fill_color="black", back_color="white")

        # 3. Define the filename
        # Use the current timestamp to ensure a unique filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"qrcode_{timestamp}.png"

        # 4. Save the image file
        img.save(filename)
        
        # 5. Output confirmation and file location
        print("-" * 30)
        print(f"✅ Success! QR code saved to: {os.path.abspath(filename)}")
        print(f"🔗 Encoded URL: {url}")
        print("-" * 30)

    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Run the function
if __name__ == "__main__":
    generate_qr_code()