
import streamlit as st
 

 st.set_page_config(
     page_title="Croissant House",
     page_icon="🥐"
 )
 

 prices = {
     "ครัวซองต์": 35,
     "เค้ก": 80,
     "คุกกี้": 15
 }
 
 st.title("🥐 CROISSANT HOUSE")
 st.write("ระบบจำหน่ายเบเกอรี่ออนไลน์")

 st.divider()
 
 st.subheader("รายการเบเกอรี่")
 col1, col2, col3 = st.columns(3)
 with col1:
     st.info("🥐 ครัวซองต์")
     st.write("35 บาท/ชิ้น")
 
 with col2:
     st.info("🍰 เค้ก")
     st.write("80 บาท/ชิ้น")
 
 with col3:
     st.info("🍪 คุกกี้")
     st.write("15 บาท/ชิ้น")
 
 st.divider()
 
st.subheader("แบบฟอร์มสั่งซื้อ")
 name = st.text_input("ชื่อผู้ซื้อ")
 product = st.selectbox(
     "เลือกสินค้า",
     ["ครัวซองต์", "เค้ก", "คุกกี้"]
 )
 quantity = st.number_input(
     "จำนวนสินค้า",
     min_value=1,
     max_value=6,
     value=1
 )
 
 price = prices[product]
 total = price * quantity
 
 st.write("ราคาต่อตัว: ",price,"บาท")
 st.write("จำนวน: ",quantity,"ตัว")
 st.subheader(f"ยอดรวม{total:,}บาท")
 st.divider()

 if st.button("ยืนยันการสั่งซื้อ"):
 if name.strip() == "":
     st.error("กรุณากรอกชื่อผู้ซื้อ")
   else:
     st.success("สั่งซื้อเบเกอรี่เรียบร้อยแล้ว!")
 
  st.subheader("สรุปคำสั่งซื้อ")
 
     st.write("ชื่อผู้ซื้อ:",name)
     st.write("ประเภทเบเกอรี่:",product)
     st.write("จำนวน:",quantity,"ชิ้น")
     st.write("ราคาต่อชิ้น:",price,"บาท")
 
     st.success(f"ยอดชำระ{total:,}บาท")
 st.caption("Croissant House")

from google.colab import files
files.download("003.py")
