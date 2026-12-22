"""
Name: Sneh Patel
Date: 22-12-2026
Shop Name: Smart Stationery Shop
"""

notebook_qty = 5
notebook_rate = 62

pen_box_qty = 2
pen_box_rate = 148

file_qty = 1
file_rate = 165

note=notebook_qty * notebook_rate
pen=pen_box_qty * pen_box_rate
file=file_qty * file_rate
print("Notebook Amount:",note)
print("Pen Box Amount:",pen)
print("File Amount:", file)

subtotal=note+pen+file

discount_rate =0.05
discount_amount =subtotal * discount_rate

gst_rate = 0.05
gst_amount = (subtotal - discount_amount) * gst_rate

final_bill = subtotal - discount_amount + gst_amount

print("Subtotal:",subtotal)
print("Discount Rate:",discount_rate)
print("Discount Amount:",discount_amount)
print("GST Rate:",gst_rate)
print("GST Amount:",gst_amount)
print("Final Bill:",round(final_bill, 2))

notebook_rate = 64

note = notebook_qty * notebook_rate
subtotal = note + pen + file
discount_amount = subtotal * discount_rate
gst_amount = (subtotal - discount_amount) * gst_rate
final_bill = subtotal - discount_amount + gst_amount

print("Updated Notebook Rate:", notebook_rate)
print("Updated Subtotal:", subtotal)
print("Updated Final Bill:", round(final_bill, 2))

bill_status = 0
print("Bill Status:", bill_status)

bill_status = "PAID"
print("Bill Status:", bill_status)