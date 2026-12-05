# Loader này dành cho tập dữ liệu TinyStories, logic tải nằm trong README.md
import os
import json
import tiktoken
import torch
from torch.utils.data import Dataset, DataLoader

class TinyStoriesLoader(Dataset):
    def __init__(self, tiny_stories_dir, full_story=False):
        self.data_dir = tiny_stories_dir
        self.input = []
        self.output = []
        self.full_story = full_story
        
        for i, file_name in enumerate(os.listdir(self.data_dir)):
            if file_name.endswith(".json"):
                print(f"Loading file {i+1}: {file_name}")
                file_path = os.path.join(self.data_dir, file_name)
                with open(file_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.input.append(data[0]["instruction"]['prompt:'])
                    if self.full_story:
                        self.output.append(data[0]["story"])
                    else:
                        self.output.append(data[0]["summary"])
                        
    def __len__(self):
        return len(self.input)

    def __getitem__(self, idx):
        return self.input[idx], self.output[idx]
        

def create_dataloader(tiny_stories_dir, batch_size=32, shuffle=True, drop_last=True, num_workers=0, full_story=False):
    '''Drop last để tránh batch cuối cùng có kích thước nhỏ hơn batch_size, điều này có thể gây ra lỗi khi huấn luyện mô hình.'''
    dataset = TinyStoriesLoader(tiny_stories_dir, full_story=full_story)
    dataloader = DataLoader(dataset, batch_size=batch_size, shuffle=shuffle, drop_last=drop_last, num_workers=num_workers)
    return dataloader

def create_dataloader_from_args(path, full_story=False):
    dataloader = create_dataloader(path, full_story)
    print("Number of batches:", len(dataloader) )
    for i, (input_data, output_data) in enumerate(dataloader):
        print(f"Batch {i+1}:")
        print("Input:", input_data)
        print("Output:", output_data)
        if i >= 2:  # Chỉ in ra 3 batch đầu tiên để tránh quá nhiều dữ liệu
            break
