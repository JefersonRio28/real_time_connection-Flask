import uuid
import qrcode

class Pix:
    def __init__(self):
        pass

    def create_payment(self, base_dir=""):
        #Create the payment in the financial institution (This section mimic a financial institution to generate payment info)
        bank_payment_id = str(uuid.uuid4())

        #Numerical value anotation
        hash_payment = f'hash_payment_{bank_payment_id}'

        #Qr code generation
        img = qrcode.make(hash_payment)

        #Saving the image as png file
        img.save(f"{base_dir}static/img/qr_code_payment_{bank_payment_id}.png")

        return{"bank_payment_id": bank_payment_id,
               "qr_code_path": f"qr_code_payment_{bank_payment_id}"
               }