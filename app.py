"""
LIMS OCR 助手 - Flask 后端主程序
基于 Flask + Tabler UI 的 OCR 工具 MVP
"""

from flask import Flask, render_template, request, jsonify
import time
import os
import tempfile
from PIL import Image

# ============================================================
# PaddleOCR 3.x OCR 识别
# ============================================================
from paddleocr import PaddleOCR

app = Flask(__name__)

# 全局初始化 PaddleOCR 模型 (PaddleOCR 3.x API)
# 禁用文档方向分类和弯曲校正以提高速度
print("正在初始化 PaddleOCR 模型...")
ocr_engine = PaddleOCR(
    use_doc_orientation_classify=False,
    use_doc_unwarping=False,
    use_textline_orientation=False
)
print("PaddleOCR 模型初始化完成！")

# ============================================================
# 模拟的 LaTeX 响应数据
# 这是一个复杂的化学实验表格，用于演示 OCR 识别结果
# ============================================================
MOCK_LATEX_RESPONSE = r"""
\documentclass{article}
\usepackage[UTF8]{ctex}
\usepackage{booktabs}
\usepackage{multirow}
\usepackage{array}
\usepackage{siunitx}
\usepackage{chemformula}

\begin{document}

\section*{化学实验数据记录表}

\begin{table}[htbp]
\centering
\caption{酸碱滴定实验数据}
\begin{tabular}{|c|c|c|c|c|}
\hline
\textbf{实验编号} & \textbf{NaOH浓度 (mol/L)} & \textbf{HCl体积 (mL)} & \textbf{终点pH} & \textbf{误差 (\%)} \\
\hline
1 & 0.1023 & 25.00 & 7.02 & +0.15 \\
2 & 0.1018 & 24.95 & 6.98 & -0.08 \\
3 & 0.1025 & 25.02 & 7.01 & +0.22 \\
\hline
\multicolumn{4}{|r|}{\textbf{平均误差}} & +0.10 \\
\hline
\end{tabular}
\end{table}

\vspace{1cm}

\begin{table}[htbp]
\centering
\caption{有机合成反应条件与产率}
\begin{tabular}{|l|c|c|c|c|c|}
\hline
\textbf{反应物} & \textbf{催化剂} & \textbf{温度 ($^\circ$C)} & \textbf{时间 (h)} & \textbf{产物} & \textbf{产率 (\%)} \\
\hline
\ch{C6H5CHO} + \ch{CH3COCH3} & NaOH & 25 & 2.0 & 苯亚甲基丙酮 & 78.5 \\
\ch{C6H5NH2} + \ch{CH3COCl} & 吡啶 & 0-5 & 0.5 & 乙酰苯胺 & 92.3 \\
\ch{C2H5OH} + \ch{CH3COOH} & \ch{H2SO4} & 78 & 4.0 & 乙酸乙酯 & 85.0 \\
\hline
\end{tabular}
\end{table}

\vspace{1cm}

\subsection*{光谱数据汇总}

\begin{table}[htbp]
\centering
\begin{tabular}{|c|l|c|c|}
\hline
\textbf{样品号} & \textbf{化合物名称} & \textbf{$\lambda_{max}$ (nm)} & \textbf{吸光度 A} \\
\hline
S-001 & 苯酚 & 270 & 0.452 \\
S-002 & 对硝基苯酚 & 318 & 0.687 \\
S-003 & 邻硝基苯酚 & 350 & 0.523 \\
S-004 & 苯胺 & 280 & 0.398 \\
\hline
\end{tabular}
\end{table}

\end{document}
"""


@app.route('/')
def index():
    """
    主页路由
    渲染包含上传区域和结果展示的主界面
    """
    return render_template('index.html')


@app.route('/api/upload', methods=['POST'])
def upload_and_ocr():
    """
    模拟 OCR 识别接口
    
    请求：接收上传的图片文件（multipart/form-data）
    响应：返回模拟的 LaTeX 识别结果
    
    注意：这是一个 Mock 接口，实际项目中需要接入真实的 OCR 模型
    """
    # 检查是否有文件上传
    if 'file' not in request.files:
        return jsonify({
            'success': False,
            'error': '未检测到上传文件'
        }), 400
    
    file = request.files['file']
    
    # 检查文件名是否为空
    if file.filename == '':
        return jsonify({
            'success': False,
            'error': '文件名为空'
        }), 400
    
    # 检查文件类型
    allowed_extensions = {'png', 'jpg', 'jpeg', 'pdf'}
    file_ext = file.filename.rsplit('.', 1)[-1].lower() if '.' in file.filename else ''
    
    if file_ext not in allowed_extensions:
        return jsonify({
            'success': False,
            'error': f'不支持的文件类型: {file_ext}。请上传 JPG/PNG/PDF 格式的文件。'
        }), 400
    
    # 模拟 OCR 处理延迟（1.5秒）
    time.sleep(1.5)
    
    # 返回模拟的 LaTeX 结果
    return jsonify({
        'success': True,
        'latex': MOCK_LATEX_RESPONSE,
        'message': f'成功识别文件: {file.filename}',
        'file_info': {
            'name': file.filename,
            'type': file_ext
        }
    })


@app.route('/api/export/latex', methods=['POST'])
def export_latex():
    """
    导出 LaTeX 源码接口
    接收 LaTeX 内容并返回可下载的 .tex 文件
    """
    data = request.get_json()
    latex_content = data.get('latex', '')
    
    if not latex_content:
        return jsonify({
            'success': False,
            'error': 'LaTeX 内容为空'
        }), 400
    
    # 这里可以进一步处理，如保存到文件系统
    # 目前仅返回成功状态
    return jsonify({
        'success': True,
        'message': 'LaTeX 导出成功'
    })


@app.route('/api/export/pdf', methods=['POST'])
def export_pdf():
    """
    导出 PDF 接口（占位）
    实际项目中需要集成 LaTeX 编译器（如 pdflatex）
    """
    return jsonify({
        'success': False,
        'error': 'PDF 导出功能尚未实现，需要集成 LaTeX 编译器'
    }), 501


@app.route('/analyze', methods=['POST'])
def analyze_layout():
    """
    版面分析接口
    
    接收上传的图片，使用 PPStructure 进行版面分析
    返回识别出的区域信息（类型、边界框、置信度）
    """
    # 检查是否有文件上传
    if 'file' not in request.files:
        return jsonify({
            'status': 'error',
            'error': '未检测到上传文件'
        }), 400
    
    file = request.files['file']
    
    # 检查文件名是否为空
    if file.filename == '':
        return jsonify({
            'status': 'error',
            'error': '文件名为空'
        }), 400
    
    # 检查文件类型
    allowed_extensions = {'png', 'jpg', 'jpeg'}
    file_ext = file.filename.rsplit('.', 1)[-1].lower() if '.' in file.filename else ''
    
    if file_ext not in allowed_extensions:
        return jsonify({
            'status': 'error',
            'error': f'不支持的文件类型: {file_ext}。版面分析仅支持 JPG/PNG 格式。'
        }), 400
    
    try:
        # 保存上传的图片到临时文件
        with tempfile.NamedTemporaryFile(delete=False, suffix=f'.{file_ext}') as tmp_file:
            file.save(tmp_file.name)
            tmp_path = tmp_file.name
        
        # 获取图片尺寸
        with Image.open(tmp_path) as img:
            img_width, img_height = img.size
        
        # 调用 PaddleOCR 3.x 进行识别
        # predict() 返回一个 Result 对象的生成器
        result = ocr_engine.predict(input=tmp_path)
        
        # 解析结果，提取文本区域信息
        layout_data = []
        
        # PaddleOCR 3.x 返回 Result 对象的生成器
        for res in result:
            # Result 对象有多个属性，尝试获取检测框和识别结果
            # 根据官方文档，Result 对象可以通过属性访问
            try:
                # 尝试获取 JSON 格式的结果
                if hasattr(res, 'json'):
                    json_data = res.json
                    if isinstance(json_data, dict):
                        # 从 JSON 中提取数据
                        dt_polys = json_data.get('dt_polys', [])
                        rec_texts = json_data.get('rec_texts', [])
                        rec_scores = json_data.get('rec_scores', [])
                        
                        for i, poly in enumerate(dt_polys):
                            if poly and len(poly) >= 4:
                                xs = [p[0] for p in poly]
                                ys = [p[1] for p in poly]
                                x1, y1 = min(xs), min(ys)
                                x2, y2 = max(xs), max(ys)
                                
                                text = rec_texts[i] if i < len(rec_texts) else ''
                                score = rec_scores[i] if i < len(rec_scores) else 0.95
                                
                                layout_data.append({
                                    'type': 'text',
                                    'bbox': [float(x1), float(y1), float(x2), float(y2)],
                                    'score': round(float(score), 4),
                                    'text': str(text)
                                })
                
                # 如果没有 json 属性，尝试直接访问属性
                elif hasattr(res, 'dt_polys') and hasattr(res, 'rec_texts'):
                    dt_polys = res.dt_polys if hasattr(res, 'dt_polys') else []
                    rec_texts = res.rec_texts if hasattr(res, 'rec_texts') else []
                    rec_scores = res.rec_scores if hasattr(res, 'rec_scores') else []
                    
                    for i, poly in enumerate(dt_polys):
                        if poly is not None and len(poly) >= 4:
                            xs = [p[0] for p in poly]
                            ys = [p[1] for p in poly]
                            x1, y1 = min(xs), min(ys)
                            x2, y2 = max(xs), max(ys)
                            
                            text = rec_texts[i] if i < len(rec_texts) else ''
                            score = rec_scores[i] if i < len(rec_scores) else 0.95
                            
                            layout_data.append({
                                'type': 'text',
                                'bbox': [float(x1), float(y1), float(x2), float(y2)],
                                'score': round(float(score), 4),
                                'text': str(text)
                            })
                
                # 如果 res 是字典类型
                elif isinstance(res, dict):
                    dt_polys = res.get('dt_polys', res.get('boxes', []))
                    rec_texts = res.get('rec_texts', res.get('texts', []))
                    rec_scores = res.get('rec_scores', res.get('scores', []))
                    
                    for i, poly in enumerate(dt_polys):
                        if poly and len(poly) >= 4:
                            xs = [p[0] for p in poly]
                            ys = [p[1] for p in poly]
                            x1, y1 = min(xs), min(ys)
                            x2, y2 = max(xs), max(ys)
                            
                            text = rec_texts[i] if i < len(rec_texts) else ''
                            score = rec_scores[i] if i < len(rec_scores) else 0.95
                            
                            layout_data.append({
                                'type': 'text',
                                'bbox': [float(x1), float(y1), float(x2), float(y2)],
                                'score': round(float(score), 4),
                                'text': str(text)
                            })
                            
            except Exception as parse_error:
                print(f"解析结果时出错: {parse_error}")
                continue
        
        # 清理临时文件
        os.unlink(tmp_path)
        
        return jsonify({
            'status': 'success',
            'img_width': img_width,
            'img_height': img_height,
            'layout': layout_data,
            'region_count': len(layout_data)
        })
        
    except Exception as e:
        # 清理临时文件（如果存在）
        if 'tmp_path' in locals() and os.path.exists(tmp_path):
            os.unlink(tmp_path)
        
        return jsonify({
            'status': 'error',
            'error': f'版面分析失败: {str(e)}'
        }), 500


if __name__ == '__main__':
    # 开发模式启动，开启调试和自动重载
    app.run(debug=True, host='0.0.0.0', port=5555)
