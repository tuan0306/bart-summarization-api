# API Text Summarization

## Thông tin sinh viên:
* **MSSV:** 24120237
* **Họ và tên:** Nguyễn Đình Tuấn
* **Lớp:** Tư duy tính toán - 24CTT3
* **Trường:** Trường Đại học Khoa học Tự Nhiên, Đại học Quốc Gia Thành Phố Hồ Chí Minh

---

## Thông tin mô hình:
* **Tên mô hình:** `facebook/bart-large-cnn`
* **Nguồn (Hugging Face):** [https://huggingface.co/facebook/bart-large-cnn](https://huggingface.co/facebook/bart-large-cnn)
* **Chức năng:** Mô hình dành cho các nhiệm vụ xử lý ngôn ngữ tự nhiên (NLP), giúp tóm tắt văn bản dài bằng tiếng anh thành văn bản ngắn bằng tiếng anh ngắn hơn, súc tích nhưng vẫn giữ nguyên lý nghĩa cốt lõi

---

## Chức năng của hệ thống
Xây dựng một API sử dụng **FastAPI** để phục vụ tóm tắt văn bản tiếng anh. Do mô hình AI có kích thước lớn nên server FastAPI được triển khai trên **Google Colab** và sử dụng **Pinggy** để kết nối công khai ra Internet. Người dùng máy tính cá nhân có thể dùng script **Python** để gọi API và nhận kết quả.

---

## Hướng dẫn cài đặt
Trước khi chạy, bạn cần đảm bảo máy tính đã cài đặt Python và thực hiện các bước sau:
1. **Clone dự án từ Github**

   Mở Terminal/Comand Prompt trên máy lệnh và gõ lệnh
   ```bash
   git clone https://github.com/tuan0306/bart-summarization-api.git
   cd bart-summarization-api
   ```

2. **Cài đặt các thư viện cần thiết**
   ```bash
   pip install -r requirements.txt
   ```
   (Lưu ý: Các thư viện nặng như transformers, torch, fastapi, uvicorn sẽ được cài đặt và chạy trực tiếp trên môi trường Google Colab)

---

## Hướng dẫn chạy chương trình
**Bước 1: Thiết lập trên Google Colab**
1. Mở file `test.ipynb` trên Google Colab và chạy các ô từ đầu đến hết phần **Run local server** (Nếu muốn gọi Local API ngay trên Google Colab thì có thể chạy thêm phần **Call Local API**)
2. Tại phần **Run Pinggy Server**, copy lệnh ở dưới và dán vào Terminal của Google Colab
   ```bash
   ssh -o StrictHostKeyChecking=no -p 443 -R0:localhost:8000 a.pinggy.io
   ```
3. Tại phần Terminal của Google Colab hiện ra link có đuôi `.pinggy.link`, sao chép link này (Nếu muốn gọi Public API ngay trên Google Colab thì tại phần **Call Public API**, thay các chỗ `< YOUR PINGGY LINK >` bằng đường link vừa sao chép) **Lưu ý: Không tắt Terminal này**

**Bước 2: Chạy kiểm thử tại máy tính cá nhân**
1. Mở Terminal tại thư mục dự án trên máy tính
2. Chạy file script
   ```bash
   python test_api.py
   ```
3. Dán đường link đã sao chép ở Bước 1 và đoạn văn bản tiếng Anh muốn tóm tắt

---

## Quy định về dữ liệu đầu vào
Để đảm bảo mô hình hoạt động chính xác và không gây quá tải hệ thống, vui lòng tuân thủ các quy định sau:

* **Ngôn ngữ:** Chỉ hỗ trợ **Tiếng Anh (English)**. 
* **Độ dài văn bản:**
    * **Tối thiểu:** 20 ký tự (để có đủ thông tin tóm tắt).
    * **Tối đa:** 5000 ký tự (để tối ưu hóa tốc độ xử lý của GPU và tránh lỗi tràn bộ nhớ).
* **Định dạng:** Dữ liệu gửi lên phải là một đối tượng JSON có khóa (key) là `"text"`.

---

## Hướng dẫn gọi API
1. **Kiểm tra thông tin hệ thống**
* **Endpoint:** /
* **Method:** GET
* **Chức năng:** Trả về tổng quan về dự án và tác giả
* **Ví dụ Requests:** `requests.get(< YOUR PINGGY LINK >)`
* **Ví dụ Respone:**
  ```json
  {
  "system_name": "BART Text Summarizer API",
  "description": "An API that uses facebook/bart-large-cnn to summarize English text",
  "author": "Nguyen Van A"
  }
  ``` 
2. **Kiểm tra tình trạng mô hình**
* **Endpoint:** /health
* **Method:** GET
* **Chức năng:** Xác nhận server đang sống và mô hình AI đã được nạp vào bộ nhớ (RAM/GPU) thành công
* **Ví dụ Requests:** `requests.get(< YOUR PINGGY LINK >/health)`
* **Ví dụ Respone:**
  ```json
  {
  "status": "success",
  "model_load": true,
  "message": "Model is loaded and ready for inference"
  }
  ``` 
3. **Tóm tắt văn bản**
* **Endpoint:** /generate
* **Method:** POST
* **Chức năng:** Nhận một đoạn văn bản dài và trả về bản tóm tắt ngắn gọn
* **Cấu trúc Request Body (JSON)**:
  * `text` (string, bắt buộc): Đoạn văn bản cần tóm tắt
* **Ví dụ Requests:**
  ```python
  import requests
  url = "< YOUR PINGGY LINK >/generate"
  data = {
    "text": "The Eiffel Tower is a wrought-iron lattice tower on the Champ de Mars in Paris, France. It is named after the engineer Gustave Eiffel, whose company designed and built the tower. Constructed from 1887 to 1889 as the entrance to the 1889 World's Fair, it was initially criticized by some of France's leading artists and intellectuals for its design, but it has become a global cultural icon of France"
    }
    response = requests.post(url, json=data)
    print(response.json())
    ```
* **Ví dụ Respone:**
  ```json
  {
  "status": "success",
  "summarized document": "The Eiffel Tower was constructed from 1887 to 1889 as the entrance to the 1889 World's Fair. It is named after the engineer Gustave Eiffel, whose company designed and built the tower. It has since become a global cultural icon of France"
  }
  ``` 

## Video Giới thiệu
Xem Video tại đây: [https://drive.google.com/file/d/1coA4npgl-7px1arzQ56QLF77_a0ffcUx/view?usp=drive_link](https://drive.google.com/file/d/1coA4npgl-7px1arzQ56QLF77_a0ffcUx/view?usp=drive_link)