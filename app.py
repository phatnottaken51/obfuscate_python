# app.py
from flask import Flask, render_template, request, send_file
import io
import core

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'file' not in request.files:
            return "No file part"
        
        file = request.files['file']
        if file.filename == '':
            return "No selected file"

        if file:
            # Lấy các tùy chọn từ Form
            mode = int(request.form.get('mode', 2))
            more_obf = 'more_obf' in request.form
            anti_debug = 'anti_debug' in request.form
            compile_method = 'compile' in request.form

            # Đọc nội dung file upload
            input_code = file.read().decode('utf-8')

            try:
                # Gọi hàm xử lý từ core.py
                obfuscated_code = core.run_obfuscation(
                    input_code, 
                    mode, 
                    more_obf, 
                    anti_debug, 
                    compile_method
                )

                # Tạo file output trong bộ nhớ (không lưu vào ổ cứng server)
                mem = io.BytesIO()
                mem.write(obfuscated_code.encode('utf-8'))
                mem.seek(0)

                output_filename = f"enjuly-{file.filename}"
                
                return send_file(
                    mem, 
                    as_attachment=True, 
                    download_name=output_filename,
                    mimetype='text/x-python'
                )

            except Exception as e:
                return f"Error occurred: {str(e)}"

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)