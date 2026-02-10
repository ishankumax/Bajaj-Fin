from flask import Flask, request, jsonify
from flask_cors import CORS
import math
import os

app = Flask(__name__)
CORS(app)

OFFICIAL_EMAIL = "ishan0526.be23@chitkara.edu.in"
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

def is_prime(n):
    if n <= 1: return False
    if n <= 3: return True
    if n % 2 == 0 or n % 3 == 0: return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def calculate_hcf(arr):
    if not arr: return None
    result = arr[0]
    for i in range(1, len(arr)):
        result = math.gcd(result, arr[i])
    return result

def calculate_lcm(arr):
    if not arr: return None
    if 0 in arr: return 0
    result = arr[0]
    for i in range(1, len(arr)):
        if arr[i] == 0: return 0
        gcd_val = math.gcd(result, arr[i])
        result = abs(result * arr[i]) // gcd_val
    return result

def generate_fibonacci(n):
    if n < 0: return []
    if n == 0: return []
    if n == 1: return [0]
    fib_series = [0, 1]
    while len(fib_series) < n:
        fib_series.append(fib_series[-1] + fib_series[-2])
    return fib_series

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({
        "is_success": True,
        "official_email": OFFICIAL_EMAIL
    }), 200

@app.route('/bfhl', methods=['GET', 'POST'])
def bfhl():
    if request.method == 'GET':
        return jsonify({
            "is_success": True,
            "official_email": OFFICIAL_EMAIL,
            "data": None
        }), 200
        
    elif request.method == 'POST':
        try:
            if not request.is_json:
                return jsonify({"is_success": False, "official_email": OFFICIAL_EMAIL, "data": "Invalid JSON format"}), 400
            
            data = request.json
            if not isinstance(data, dict):
                 return jsonify({"is_success": False, "official_email": OFFICIAL_EMAIL, "data": "Invalid JSON format"}), 400
            
            possible_keys = ["fibonacci", "prime", "lcm", "hcf", "AI"]
            valid_keys = [k for k in data.keys() if k in possible_keys]
            
            if len(valid_keys) != 1:
                return jsonify({"is_success": False, "official_email": OFFICIAL_EMAIL, "data": "Exactly one valid key required"}), 400
                
            key = valid_keys[0]
            value = data[key]
            result_data = None

            if key == "fibonacci":
                if not isinstance(value, int) or value < 0:
                     return jsonify({"is_success": False, "official_email": OFFICIAL_EMAIL, "data": "Invalid input"}), 400
                result_data = generate_fibonacci(value)
                
            elif key == "prime":
                if not isinstance(value, list) or not all(isinstance(x, int) for x in value):
                     return jsonify({"is_success": False, "official_email": OFFICIAL_EMAIL, "data": "Invalid input"}), 400
                result_data = [x for x in value if is_prime(x)]
                
            elif key == "lcm":
                if not isinstance(value, list) or not all(isinstance(x, int) for x in value):
                     return jsonify({"is_success": False, "official_email": OFFICIAL_EMAIL, "data": "Invalid input"}), 400
                result_data = calculate_lcm(value)
                
            elif key == "hcf":
                if not isinstance(value, list) or not all(isinstance(x, int) for x in value):
                     return jsonify({"is_success": False, "official_email": OFFICIAL_EMAIL, "data": "Invalid input"}), 400
                result_data = calculate_hcf(value)
                
            elif key == "AI":
                if not isinstance(value, str):
                     return jsonify({"is_success": False, "official_email": OFFICIAL_EMAIL, "data": "Invalid input"}), 400
                
                if GEMINI_API_KEY:
                    try:
                        import google.generativeai as genai
                        genai.configure(api_key=GEMINI_API_KEY)
                        model = genai.GenerativeModel('gemini-pro')
                        response = model.generate_content(value)
                        
                        if response and response.text:
                             result_data = response.text.split()[0]
                        else:
                             result_data = "NoResponse"
                    except Exception:
                         return jsonify({"is_success": False, "official_email": OFFICIAL_EMAIL, "data": "AI Service Error"}), 500
                else:
                     return jsonify({"is_success": False, "official_email": OFFICIAL_EMAIL, "data": "AI Service Not Configured"}), 500

            return jsonify({
                "is_success": True,
                "official_email": OFFICIAL_EMAIL,
                "data": result_data
            }), 200

        except Exception:
            return jsonify({"is_success": False, "official_email": OFFICIAL_EMAIL, "data": "Server Error"}), 500

if __name__ == '__main__':
    app.run(debug=True)
