from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import os
from dotenv import load_dotenv
import requests

# 加载环境变量
load_dotenv()

app = Flask(__name__)
CORS(app)

# 配置APIMart API
API_BASE_URL = os.getenv('APIMART_API_BASE', 'https://api.apimart.ai/v1')
API_TOKEN = os.getenv('APIMART_API_TOKEN', '').strip().strip('"').strip("'")
API_MODEL = os.getenv('APIMART_MODEL', 'gpt-4o')

@app.route('/')
def index():
    """主页面"""
    return render_template('index.html')

@app.route('/api/summarize', methods=['POST'])
def summarize_book():
    """AI读书接口：根据书籍名称生成重点内容"""
    try:
        data = request.get_json()
        book_name = data.get('book_name', '').strip()
        
        if not book_name:
            return jsonify({
                'success': False,
                'error': '书籍名称不能为空'
            }), 400
        
        # 构建提示词
        prompt = f"""请为我总结《{book_name}》这本书的主要重点内容。请包括：
1. 书籍的核心主题和主要观点
2. 关键章节和重要概念
3. 作者想要传达的主要信息
4. 书中值得深入思考的观点

请用清晰、结构化的方式呈现，使用中文回答。"""
        
        # 调用APIMart API
        try:
            if not API_TOKEN:
                return jsonify({
                    'success': False,
                    'error': 'APIMart API Token未配置，请在.env文件中设置APIMART_API_TOKEN'
                }), 500
            
            # 检查Token是否是示例值
            if API_TOKEN in ['your_apimart_token_here', '']:
                return jsonify({
                    'success': False,
                    'error': '请配置有效的APIMart API Token。请在.env文件中将APIMART_API_TOKEN设置为你的真实Token'
                }), 500
            
            # 构建请求
            url = f"{API_BASE_URL}/chat/completions"
            headers = {
                'Authorization': f'Bearer {API_TOKEN}',
                'Content-Type': 'application/json'
            }
            payload = {
                "model": API_MODEL,
                "messages": [
                    {"role": "system", "content": "你是一位专业的图书分析师，擅长总结和提炼书籍的核心内容。"},
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.7,
                "max_tokens": 2000
            }
            
            # 发送请求
            response = requests.post(url, headers=headers, json=payload, timeout=60)
            
            # 处理401未授权错误
            if response.status_code == 401:
                try:
                    error_data = response.json()
                    error_msg = error_data.get('message', '未授权')
                except:
                    error_msg = '未授权'
                
                return jsonify({
                    'success': False,
                    'error': f'API认证失败 (401): {error_msg}。请检查：1) Token是否正确 2) Token是否有效 3) Token是否已过期'
                }), 401
            
            # 处理其他HTTP错误
            if response.status_code != 200:
                try:
                    error_data = response.json()
                    error_msg = error_data.get('message', f'HTTP {response.status_code} 错误')
                except:
                    error_msg = f'HTTP {response.status_code} 错误: {response.text[:200]}'
                
                return jsonify({
                    'success': False,
                    'error': f'API请求失败 ({response.status_code}): {error_msg}'
                }), response.status_code
            
            # 解析APIMart响应格式
            try:
                result = response.json()
            except Exception as e:
                return jsonify({
                    'success': False,
                    'error': f'API响应解析失败: {str(e)}'
                }), 500
            
            # APIMart可能返回两种格式：
            # 1. 包装格式: {"code": 200, "data": {...}}
            # 2. 直接格式: {"id": "...", "choices": [...]} (OpenAI格式)
            
            # 检查是否是包装格式
            if 'code' in result:
                if result.get('code') != 200:
                    error_msg = result.get('message', '未知错误')
                    # 尝试从data中获取错误信息
                    if 'data' in result and isinstance(result['data'], dict):
                        if 'message' in result['data']:
                            error_msg = result['data']['message']
                        elif 'error' in result['data']:
                            error_msg = result['data']['error']
                    
                    return jsonify({
                        'success': False,
                        'error': f'APIMart API返回错误 (code: {result.get("code")}): {error_msg}'
                    }), 500
                # 包装格式，提取data
                data = result.get('data', {})
            else:
                # 直接格式（OpenAI格式）
                data = result
            
            choices = data.get('choices', [])
            
            if not choices or len(choices) == 0:
                return jsonify({
                    'success': False,
                    'error': 'APIMart API返回空结果'
                }), 500
            
            summary = choices[0].get('message', {}).get('content', '')
            
            if not summary:
                return jsonify({
                    'success': False,
                    'error': '未能获取到书籍重点内容'
                }), 500
            
            return jsonify({
                'success': True,
                'book_name': book_name,
                'summary': summary
            })
            
        except requests.exceptions.RequestException as e:
            return jsonify({
                'success': False,
                'error': f'API请求失败: {str(e)}'
            }), 500
        except Exception as e:
            return jsonify({
                'success': False,
                'error': f'AI接口调用失败: {str(e)}'
            }), 500
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'服务器错误: {str(e)}'
        }), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

