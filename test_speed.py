import time
import sys

print("=" * 50)
print("PaddleOCR 推理速度测试")
print("=" * 50)
sys.stdout.flush()

start = time.time()
print(f"[{time.time()-start:.1f}s] 导入 PaddleOCR...")
sys.stdout.flush()
from paddleocr import PaddleOCR

print(f"[{time.time()-start:.1f}s] 初始化模型...")
sys.stdout.flush()
ocr = PaddleOCR(
    use_doc_orientation_classify=False,
    use_doc_unwarping=False,
    use_textline_orientation=False
)

print(f"[{time.time()-start:.1f}s] 开始推理...")
sys.stdout.flush()
# 使用测试图片
result = ocr.predict(input='C:/Users/Lenovo/.gemini/antigravity/brain/3e922d18-7370-4632-8629-2a00c0044bdd/uploaded_image_1768461395012.jpg')

print(f"[{time.time()-start:.1f}s] 处理结果...")
sys.stdout.flush()
count = 0
texts = []
for res in result:
    if hasattr(res, 'json') and 'res' in res.json:
        res_data = res.json['res']
        count = len(res_data.get('rec_boxes', []))
        texts = res_data.get('rec_texts', [])[:5]  # 取前5个
    break

print(f"[{time.time()-start:.1f}s] 完成！")
print(f"识别出 {count} 个区域")
print(f"前5个文本: {texts}")
print("=" * 50)
