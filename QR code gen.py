import qrcode as qr

def qr_code_generator(QR):
    #print("===welcome to QR generator===")
    #QR=input("enter what you want to make QR of\n::")
    img=qr.make(QR)
    img.save("qr.png")

    img.show()

while True:
    print("===QR code generator===")
    print("1==enter 1 to generate QR code \n:")
    print("2==exit")

    choice=int(input("enter what you want ( 1 or 2 )\n:"))
    if choice==1:
        qr2=input("What would you like me to turn into a QR code?\n: ")
        print(qr_code_generator(qr2))
    else:
        print("thanks for using byee:)")
        break    
