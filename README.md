# justin-GPT

##  🙌🏻 Quick Inference Start

### Khởi tạo môi trường ảo với `uv`: 
```bash
uv init
uv python pin 3.12
```

### Cài đặt các gói cần thiết:
```bash
uv add -r requirements.txt
uv sync
```

### Chạy ứng dụng:
```bash
uv run main.py
```

## 🧮 Training 

### Tải và giải nén dữ liệu huấn luyện ( Tập dữ liệu TinyStories ):
```bash
mkdir -p data

curl -L -o data/TinyStories_all_data.tar.gz \
  https://huggingface.co/datasets/roneneldan/TinyStories/resolve/main/TinyStories_all_data.tar.gz

tar -xzf data/TinyStories_all_data.tar.gz -C data/ \
  && rm data/TinyStories_all_data.tar.gz
```    
