DmStyle - เปลี่ยนหน้าตาปุ่มบนจอ (ไม่แตะตำแหน่ง/การกด)

สิ่งที่ต้องมี: Mac + Xcode command line tools, Sideloadly, ไฟล์ IPA เดิม

1) คอมไพล์ (บน Mac)
   cd dmstyle
   ./build.sh            -> ได้ DmStyle.dylib

2) ติดตั้ง
   Sideloadly > เลือก IPA > Advanced Options > "Inject dylibs/frameworks"
   > Add dylib > เลือก DmStyle.dylib > Start

3) เปิดเกม แล้วไปที่ Files > On My iPhone > (แอป) ดูไฟล์ dmstyle_log.txt
   ถ้าปุ่มไม่เปลี่ยน/ผิดปกติ ส่งไฟล์นี้กลับมา ผมจะแก้ตารางชื่อปุ่ม (kRows) ให้ตรง

ปิดชั่วคราว: สร้างไฟล์เปล่าชื่อ dmstyle_off.txt ในโฟลเดอร์แอปแล้วเปิดเกมใหม่

ข้อจำกัด: ยังไม่ได้คอมไพล์/ทดสอบบนเครื่องจริง ตำแหน่งปุ่มยังเป็นของเดิม

--- ไม่มี Mac: คอมไพล์ด้วย GitHub Actions (ฟรี) ---
1) สมัคร github.com แล้วสร้าง repository ใหม่ (Public)
2) กด Add file > Upload files ลากไฟล์ทั้งหมดในโฟลเดอร์นี้ขึ้นไป
   (ต้องมีโฟลเดอร์ .github/workflows/build.yml ด้วย ถ้าอัปโหลดแล้วโฟลเดอร์นี้ไม่ขึ้น
   ให้กด Add file > Create new file แล้วพิมพ์ชื่อ .github/workflows/build.yml วางเนื้อหาจากไฟล์)
3) แท็บ Actions > build-dylib > รอจนเขียว (ประมาณ 1-2 นาที)
4) กดเข้ารอบที่รันเสร็จ > Artifacts > ดาวน์โหลด DmStyle-dylib (ได้ zip ข้างในคือ DmStyle.dylib)
5) นำไปใส่ใน Sideloadly ตามขั้นตอนด้านบน
ถ้า build แดง ส่งข้อความ error มาให้ผม
