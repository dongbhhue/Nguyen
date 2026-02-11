# Hướng dẫn - Chạy TeacherAI với Ollama

Tôi đã chuyển đổi thành công backend sang sử dụng **Ollama** (để tạo văn bản) và **Dịch vụ Âm thanh Miễn phí** (gTTS cho giọng nói, SpeechRecognition cho nhận dạng giọng nói). Ứng dụng hiện có thể chạy hoàn toàn miễn phí!

## 1. Yêu cầu tiên quyết

### Ollama
Đảm bảo Ollama đang chạy và bạn đã tải model `llama3` (hoặc model bạn thích).
```bash
ollama run llama3
```
*Lưu ý: Backend mặc định dùng `llama3`. Nếu bạn dùng model khác, hãy cập nhật `llm_model` trong `backend/config.py`.*

### Cài đặt thư viện Python (Backend)
Bạn cần cài đặt các thư viện mới để ứng dụng hoạt động. Hãy mở terminal tại thư mục `backend` và chạy lệnh sau:

```bash
cd backend
pip install -r requirements.txt
```

Nếu lệnh trên gặp lỗi, cài thủ công: `pip install gTTS SpeechRecognition pydub`

## 2. Kiểm tra (Test)
Sau khi cài đặt xong thư viện, hãy chạy script kiểm tra:
```bash
python verify_changes.py
```
Nếu bạn thấy dòng "✅ Ollama Connection Successful!" và "✅ TTS Generation Successful!", nghĩa là mọi thứ đã hoạt động tốt.

## 3. Chạy ứng dụng

### Backend
```bash
cd backend
python main.py
# Hoặc: uvicorn main:app --reload --port 8000
```

### Frontend (QUAN TRỌNG: Cần cài đặt trước khi chạy)
```bash
cd frontend
npm install  # <--- BẮT BUỘC CHẠY LỆNH NÀY LẦN ĐẦU
npm run dev
```

## 4. Hướng dẫn đẩy lên GitHub

Để đẩy toàn bộ code (bao gồm cả file hướng dẫn này) lên GitHub, bạn hãy làm theo các bước sau trong Terminal (tại thư mục gốc của dự án `d:\Ngoai Ngu\Archive`):

### Bước 1: Tạo Repository trên GitHub
1.  Truy cập [GitHub](https://github.com/new) và tạo một repository mới.
2.  Đặt tên cho repository (ví dụ: `teacher-ai-ollama`).
3.  **Không** chọn "Initialize with README" (vì chúng ta đã có code sẵn).
4.  Copy đường dẫn HTTPS hoặc SSH của repo vừa tạo (ví dụ: `https://github.com/username/teacher-ai-ollama.git`).

### Bước 2: Đẩy code từ máy lên GitHub
Chạy lần lượt các lệnh sau trong terminal:

```bash
# 1. Khởi tạo Git (nếu chưa có)
git init

# 2. Thêm tất cả file vào Git (bao gồm WALKTHROUGH.md tôi vừa tạo cho bạn)
git add .

# 3. Lưu thay đổi (Commit)
git commit -m "Migrate to Ollama and free audio services"

# 4. Đổi nhánh chính thành main (nếu cần)
git branch -M main

# 5. Thêm địa chỉ GitHub của bạn (thay URL bằng link repo của bạn)
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# 6. Đẩy code lên
git push -u origin main
```

Sau khi chạy xong, bạn tải lại trang GitHub sẽ thấy toàn bộ code và file hướng dẫn này.

## 5. Những gì đã thay đổi trong Code?
- **LLM**: Chuyển từ OpenAI GPT-4 sang **Ollama (Local Llama 3)**.
- **TTS (Nói)**: Chuyển từ OpenAI TTS sang **Google Translate TTS (gTTS)** (Miễn phí).
- **STT (Nghe)**: Chuyển từ OpenAI Whisper API sang **Google Speech Recognition** (Miễn phí).
- **Cấu hình**: Đã loại bỏ yêu cầu `OPENAI_API_KEY`. Thêm cấu hình `OLLAMA_BASE_URL`.

Chúc bạn học tiếng Anh vui vẻ với trợ lý miễn phí mới! 🚀
