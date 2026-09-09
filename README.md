# ckanext-dquality

`ckanext-dquality` เป็นส่วนขยาย (Extension) สำหรับแพลตฟอร์ม **CKAN** ที่พัฒนาขึ้นเพื่อรองรับการตรวจสอบและประเมินคุณภาพข้อมูล (Data Quality)  
โดยสามารถตรวจสอบได้ทั้งในระดับ **ชุดข้อมูล (Package)** และระดับ **ไฟล์ทรัพยากร (Resource)**

ระบบถูกออกแบบให้สอดคล้องกับการใช้งานแพลตฟอร์ม Open Data ภาครัฐ  
พร้อมสนับสนุนการบริหารจัดการ การติดตาม และการรายงานผลคุณภาพข้อมูลอย่างเป็นระบบ

## ✨ ข้อตกลงการใช้งาน
[ข้อตกลงการใช้งาน D-Quality](D-Quality_EULA.md)

## ✨ Features

- ตรวจสอบคุณภาพข้อมูลทั้ง 2 ระดับ
  - 📦 ชุดข้อมูล (Package)
  - 📁 ไฟล์ทรัพยากร (Resource)
- รองรับมิติคุณภาพข้อมูล (Data Quality Dimensions) เช่น
  - ความถูกต้องของโครงสร้างตาราง (Data Validity)
  - ความสมบูรณ์ของข้อมูล (Completeness)
  - ความสอดคล้อง (Data Consistency)
  - ความสามารถในการเข้าถึงข้อมูล (Data Availability)
  - ความทันสมัยของข้อมูล (Timeliness)
  - ข้อมูลตรงตามความต้องการ (Relevancy)
  - ความเป็นเอกลักษณ์ของข้อมูล (Data Uniqueness)
- รองรับการสั่งรันตรวจสอบคุณภาพข้อมูลผ่าน
  - หน้าจอผู้ใช้งาน (UI)
  - คำสั่งผ่าน Command Line Interface (CLI)
- การประมวลผลทำงานในรูปแบบ **Background Job (RQ / ckan.lib.jobs)**
- แสดงผลการตรวจสอบคุณภาพข้อมูลผ่าน
  - Dashboard แสดงผลเชิงสถิติ
  - รายงานผลการตรวจสอบคุณภาพข้อมูล
- มีหน้า **Admin Interface**
  - สำหรับสั่งรันงานตรวจสอบ
  - ตรวจสอบสถานะของ Job ที่กำลังประมวลผล
  - จัดการเวอร์ชั่นผลการตรวจสอบคุณภาพข้อมูล

---

## 🧩 System Requirements
- CKAN >= 2.10.7
- Python 3.9

### Extensions ที่แนะนำให้ติดตั้งร่วม
  - `ckanext-scheming` (กรณีมีการใช้ schema เพิ่ม)
  - `ckanext-harvest` (กรณีมีการดึงข้อมูลจากแหล่งภายนอก)
  - `ckanext-thai_gdc` (version >= 3.0.0)

## 🔧 Installation

ขั้นตอนการติดตั้ง **ckanext-dquality** มีดังนี้

### 1. Activate CKAN Virtual Environment

ก่อนติดตั้ง extension ให้เข้าใช้งาน virtual environment ของ CKAN

```sh
source /usr/lib/ckan/default/bin/activate
```

### 2. ติดตั้ง Extension ลงใน Virtual Environment ของ CKAN

```sh
cd /usr/lib/ckan/default/src
```

```sh
git clone https://github.com/dga-devops/ckanext-dquality.git
```

```sh
pip install -e ckanext-dquality
```

```sh
pip install -r /usr/lib/ckan/default/src/ckanext-dquality/requirements.txt
```

### 3. Enable Plugin ใน CKAN

แก้ไขไฟล์ config ของ CKAN (โดยปกติคือ `/etc/ckan/default/ckan.ini`)

```sh
ckan.plugins = dquality ...
```

## Config settings สำหรับ ckanext-dquality

การตั้งค่าเพิ่มเติมสำหรับ **ckanext-dquality** ในไฟล์ CKAN config (`/etc/ckan/default/ckan.ini`)

### 1. (optional) อนุญาต ให้เข้าถึงหน้า table / dashboard report สำหรับผู้ใช้ทั่วไป
```sh
ckanext.dquality.public_endpoint = dquality.admin_report dquality.dashboard
```
### 2. (optional) กำหนดขนาดไฟล์ทรัพยากรของชุดข้อมูลในการตรวจคุณภาพที่มากกว่า 10MB
```sh
ckanext.dquality.filesize_limit = 20
```
### 3. (optional) กำหนดจำนวนแถวสูงสุดที่ต้องการให้การอ่านข้อมูลในไฟล์ทรัพยากรของชุดข้อมูลในการตรวจคุณภาพที่มากกว่าหรืน้อยกว่า 5000 แถว
```sh
ckanext.dquality.record_limit = 6000
```
### 4. (optional) แก้ไขการกำหนดระยะเวลาในการทำงานของ jobs worker สูงสุด (หน่วยเป็นวินาที)
```sh
ckan.jobs.timeout = 10800 #(3 ชั่วโมง)
```

## Restart CKAN Service

```sh
sudo supervisorctl reload
```

## Database init สำหรับ ckanext-dquality

ใช้สำหรับสร้างตารางที่จำเป็นของ extension ลงในฐานข้อมูล

```sh
sudo /usr/lib/ckan/default/bin/ckan -c /etc/ckan/default/ckan.ini dquality init
```

## Running data quality calculate by organization

### 1. ตรวจสอบคุณภาพชุดข้อมูลแบบระบุหน่วยงาน

```sh
sudo /usr/lib/ckan/default/bin/ckan -c /etc/ckan/default/ckan.ini quality calculate --organization org-name
```

>> `org-name` คือชื่อหน่วยงาน (organization name) ที่อยู่ใน CKAN

### 2. ตรวจสอบคุณภาพชุดข้อมูลของทุกหน่วยงาน

```sh
sudo /usr/lib/ckan/default/bin/ckan -c /etc/ckan/default/ckan.ini quality calculate --organization all
```
### *** ถ้าต้องการให้ตรวจคุณภาพชุดข้อมูลหรือทรัพยากรใหม่ทั้งหมดให้ใช้ option --mode full

```sh
sudo /usr/lib/ckan/default/bin/ckan -c /etc/ckan/default/ckan.ini quality calculate --organization org-name --mode full
```

## Stop and Delete Data Quality Job

### Stop

```sh
sudo /usr/lib/ckan/default/bin/ckan -c /etc/ckan/default/ckan.ini quality stop --job_id job-id
```

### Delete

```sh
sudo /usr/lib/ckan/default/bin/ckan -c /etc/ckan/default/ckan.ini quality delete --job_id job-id
```

>> `job-id` คือค่า `job_id` ที่อยู่ในตาราง `data_quality_job` ของฐานข้อมูล

## การตั้งเวลาในการตรวจคุณภาพชุดข้อมูลแบบอัตโนมัติด้วย crontab (optional)

```sh
crontab -e
```

```sh
0 4 1 */3 * /usr/lib/ckan/default/bin/ckan -c /etc/ckan/default/ckan.ini quality calculate --organization all
```
