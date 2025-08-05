price={
    "big":200,
    "medium":140,
    "small":99,
    "topings":30
}
pizza_types={
     "mar":"Margarita(VEG)",
     "chee":"Cheese & Corn(VEG)",
     "spicy":"Spicy Chilli(VEG)",
     "mush":"Mushroomita(VEG)",
     "pan.spe":"Paneer Special(VEG)",
     "cri.chi":"Crispy Chicken(NON-VEG)",
     "spi.chi":"Spicy Chicken(NON-VEG) ",
     "spe.chi":"Special Chicken(NON-VEG)"
}
pizza_price={
     "mar":90,
     "chee":100,
     "spicy":90,
     "mush":130,
     "pan.spe":130,
     "cri.chi":130,
     "spi.chi":130,
     "spe.chi":150
}
a=0
def billPrint_out(now1,pizza_list,sizeOfpizza,topingsOfpizza,amount3):
    global a
    import qrcode 
    import json
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfgen import canvas
    from reportlab.lib.units import mm
    from PIL import Image
    a+=1
    pdf_file=f"pizza_order_{a}.pdf"
    pdf_files=str(pdf_file)
    c=canvas.Canvas(pdf_files,pagesize=A4)
    width,height=A4


    c.setFont("Helvetica",12)
    c.drawString(30,height-20,"---------------------------------------------")
    c.drawString(30,height-30,"                PIZZA SHOP               ")
    c.drawString(30,height-40,"---------------------------------------------")
#     c.drawString(30,height-60,f"Customer:{customer_name}")
    c.drawString(30,height-80,f"Date :{now1}")
    c.drawString(30,height-100,f"======================BILL==============================")
    c.drawString(30,height-120,"-----------------------------------------------")
    c.drawString(30,height-140,"  PIZZA NAME  |     QTY      |    AMOUNT   ")
    c.drawString(30,height-160,"-----------------------------------------------")
    y=180

    for m,n in pizza_list.items():
            if n!=0:
                line=f"{pizza_types[m]}:{n}X{pizza_price[m]}={n*pizza_price[m]}"
                c.drawString(30,height-y,line)
                y+=20
    y+=20
    for z,w in sizeOfpizza.items():
         if w!=0 and z!="topings" :
            lines=f"No.of {z} :{w}x{price[z]}={w*price[z]}"
            c.drawString(30,height-y,lines) 
            y+=20
    y+=20
    line1=f"Topings amount :{topingsOfpizza['toping']}X{price['topings']}={topingsOfpizza['toping']*price['topings']}"
    c.drawString(30,height-y,line1)
    y+=20
    c.drawString(30,height-y,"---------------------------------")
    y+=20
    c.drawString(30,height-y,f"Total:{amount3}")
    y+=20
    c.drawString(30,height-y,"----------------------------------")
    y+=20
    c.drawString(30,height-y,"==========================================================")
    c.save()
    print(f"Recipt saved as {pdf_file}")