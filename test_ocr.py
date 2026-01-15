from paddleocr import PaddleOCR

ocr = PaddleOCR(use_doc_orientation_classify=False, use_doc_unwarping=False, use_textline_orientation=False)
result = ocr.predict(input='C:/Users/Lenovo/.gemini/antigravity/brain/3e922d18-7370-4632-8629-2a00c0044bdd/uploaded_image_1768461395012.jpg')

with open('debug_output.txt', 'w', encoding='utf-8') as f:
    for res in result:
        j = res.json
        f.write(f'JSON type: {type(j)}\n')
        f.write(f'JSON keys: {j.keys() if isinstance(j, dict) else "Not dict"}\n')
        if 'res' in j:
            f.write(f'res type: {type(j["res"])}\n')
            res_data = j['res']
            if isinstance(res_data, dict):
                f.write(f'res keys: {res_data.keys()}\n')
                for k, v in res_data.items():
                    vlen = len(v) if hasattr(v, '__len__') else 'N/A'
                    f.write(f'  key={k}, type={type(v).__name__}, len={vlen}\n')
                    if k == 'rec_boxes' and len(v) > 0:
                        f.write(f'    First 3 boxes: {v[:3]}\n')
                    if k == 'rec_texts' and len(v) > 0:
                        f.write(f'    First 3 texts: {v[:3]}\n')
                    if k == 'rec_scores' and len(v) > 0:
                        f.write(f'    First 3 scores: {v[:3]}\n')
        break

print('Done! Check debug_output.txt')
