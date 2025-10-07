
# ## it my code to run on stidio

# import os
# import time
# import pandas as pd
# from flask import Flask, request, jsonify, render_template, send_file
# from werkzeug.utils import secure_filename
# from selenium import webdriver
# from selenium.webdriver.chrome.options import Options
# from selenium.webdriver.common.by import By
# from subprocess import run

# # Config
# UPLOAD_FOLDER = 'uploads'
# ALLOWED_EXTENSIONS = {'csv'}
# FOLDER_BEFORE = 'Screenshot before popup'
# FOLDER_AFTER = 'Screenshot after popup'
# WAIT_TIME = 3
# OUTPUT_EXCEL = 'output.xlsx'

# # App setup
# app = Flask(__name__)
# app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# # Ensure folders exist
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)
# os.makedirs(FOLDER_BEFORE, exist_ok=True)
# os.makedirs(FOLDER_AFTER, exist_ok=True)

# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# def close_common_popups(driver):
#     try:
#         time.sleep(2)
#         close_elements = driver.find_elements(By.XPATH, "//button | //*[@role='button'] | //span")
#         for el in close_elements:
#             try:
#                 text = el.text.strip().lower()
#                 aria_label = (el.get_attribute("aria-label") or "").strip().lower()
#                 if any(keyword in text for keyword in [
#                     '✕', '×', 'close', 'accept', 'agree', 'allow', 'ok', 'got it',
#                     'yes', 'no', 'continue', 'apply', 'join now'
#                 ]) or any(keyword in aria_label for keyword in ['close', 'dismiss', 'popup']):
#                     if el.is_displayed() and el.is_enabled():
#                         el.click()
#                         time.sleep(2)
#                         return True
#             except:
#                 continue
#         fallback_btns = driver.find_elements(By.XPATH, "//button")
#         for btn in fallback_btns:
#             try:
#                 if btn.is_displayed() and btn.is_enabled():
#                     btn.click()
#                     time.sleep(2)
#                     return True
#             except:
#                 continue
#     except Exception as e:
#         print(f"Popup handler error: {e}")
#     return False

# @app.route('/')
# def index():
#     return render_template('upload.html')

# @app.route('/upload', methods=['POST'])
# def upload_file():
#     if 'file' not in request.files:
#         return jsonify({'error': 'No file part'}), 400

#     file = request.files['file']

#     if file.filename == '':
#         return jsonify({'error': 'No selected file'}), 400

#     if file and allowed_file(file.filename):
#         filename = secure_filename(file.filename)
#         filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
#         file.save(filepath)

#         # Step 1: Process the CSV (screenshots)
#         process_csv(filepath)

#         # Step 2: Run script.py to process screenshots
#         try:
#             result = run(["python", "script.py"], capture_output=True, text=True)
#             print(result.stdout)
#             print(result.stderr)
#         except Exception as e:
#             return jsonify({'error': f'Failed to run script.py: {e}'}), 500

#         # Step 3: Return output file
#         if os.path.exists(OUTPUT_EXCEL):
#             return send_file(OUTPUT_EXCEL, as_attachment=True)
#         else:
#             return jsonify({'error': 'Output Excel file not found'}), 500

#     return jsonify({'error': 'Invalid file type'}), 400

# def process_csv(csv_path):
#     df = pd.read_csv(csv_path)

#     options = Options()
#     options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
#     options.headless = True
#     options.add_argument("--window-size=1920,1080")
#     options.add_argument("--disable-popup-blocking")

#     driver = webdriver.Chrome(options=options)

#     for index, row in df.iterrows():
#         url = row['URL']
#         id_ = row['ID']
#         try:
#             print(f"\nOpening {url}")
#             driver.get(url)
#             time.sleep(WAIT_TIME)

#             before_path = os.path.join(FOLDER_BEFORE, f"{id_}.png")
#             driver.save_screenshot(before_path)

#             close_common_popups(driver)

#             after_path = os.path.join(FOLDER_AFTER, f"{id_}.png")
#             driver.save_screenshot(after_path)

#         except Exception as e:
#             print(f"Error with {url}: {e}")

#     driver.quit()

# if __name__ == '__main__':
#     app.run(host='0.0.0.0', port=5000, debug=True)
#     # app.run(debug=True)



# go to image in sir folder

# import os
# import time
# import shutil
# import pandas as pd
# from flask import Flask, request, jsonify, render_template
# from werkzeug.utils import secure_filename
# from selenium import webdriver
# from selenium.webdriver.chrome.options import Options
# from selenium.webdriver.common.by import By

# # Config
# UPLOAD_FOLDER = 'uploads'
# ALLOWED_EXTENSIONS = {'csv'}
# FOLDER_BEFORE = 'Screenshot before popup'
# FOLDER_AFTER = 'Screenshot after popup'
# WAIT_TIME = 3
# XAMPP_IMAGE_FOLDER = r'C:\xampp\htdocs\price_extractor_updated_v2\images'

# # App setup
# app = Flask(__name__)
# app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# # Ensure folders exist
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)
# os.makedirs(FOLDER_BEFORE, exist_ok=True)
# os.makedirs(FOLDER_AFTER, exist_ok=True)

# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# def close_common_popups(driver):
#     try:
#         time.sleep(2)
#         close_elements = driver.find_elements(By.XPATH, "//button | //*[@role='button'] | //span")
#         for el in close_elements:
#             try:
#                 text = el.text.strip().lower()
#                 aria_label = (el.get_attribute("aria-label") or "").strip().lower()
#                 if any(keyword in text for keyword in [
#                     '✕', '×', 'close', 'accept', 'agree', 'allow', 'ok', 'got it',
#                     'yes', 'no', 'continue', 'apply', 'join now'
#                 ]) or any(keyword in aria_label for keyword in ['close', 'dismiss', 'popup']):
#                     if el.is_displayed() and el.is_enabled():
#                         el.click()
#                         time.sleep(2)
#                         return True
#             except:
#                 continue
#         fallback_btns = driver.find_elements(By.XPATH, "//button")
#         for btn in fallback_btns:
#             try:
#                 if btn.is_displayed() and btn.is_enabled():
#                     btn.click()
#                     time.sleep(2)
#                     return True
#             except:
#                 continue
#     except Exception as e:
#         print(f"Popup handler error: {e}")
#     return False

# @app.route('/')
# def index():
#     return render_template('upload.html')

# @app.route('/upload', methods=['POST'])
# def upload_file():
#     if 'file' not in request.files:
#         return jsonify({'error': 'No file part'}), 400

#     file = request.files['file']

#     if file.filename == '':
#         return jsonify({'error': 'No selected file'}), 400

#     if file and allowed_file(file.filename):
#         filename = secure_filename(file.filename)
#         filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
#         file.save(filepath)

#         # Step 1: Process the CSV (screenshots)
#         process_csv(filepath)

#         # Step 2: Move screenshots to XAMPP folder
#         move_screenshots_to_xampp()

#         return jsonify({'message': 'Screenshots captured and moved successfully!'}), 200

#     return jsonify({'error': 'Invalid file type'}), 400

# def process_csv(csv_path):
#     df = pd.read_csv(csv_path)

#     options = Options()
#     options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
#     options.headless = True
#     options.add_argument("--window-size=1920,1080")
#     options.add_argument("--disable-popup-blocking")

#     driver = webdriver.Chrome(options=options)

#     for index, row in df.iterrows():
#         url = row.get('URL')
#         id_ = row.get('ID') or f"row{index+1}"
#         try:
#             print(f"\nOpening {url}")
#             driver.get(url)
#             time.sleep(WAIT_TIME)

#             before_path = os.path.join(FOLDER_BEFORE, f"{id_}.png")
#             driver.save_screenshot(before_path)

#             close_common_popups(driver)

#             after_path = os.path.join(FOLDER_AFTER, f"{id_}.png")
#             driver.save_screenshot(after_path)

#         except Exception as e:
#             print(f"Error with {url}: {e}")

#     driver.quit()

# def move_screenshots_to_xampp():
#     os.makedirs(XAMPP_IMAGE_FOLDER, exist_ok=True)

#     for filename in os.listdir(FOLDER_BEFORE):
#         src = os.path.join(FOLDER_BEFORE, filename)
#         dst = os.path.join(XAMPP_IMAGE_FOLDER, filename)
#         try:
#             shutil.copy2(src, dst)
#             print(f"Moved: {filename}")
#         except Exception as e:
#             print(f"Failed to move {filename}: {e}")

# if __name__ == '__main__':
#     app.run(host='0.0.0.0', port=5000, debug=True)





## new 


import os
import time
import pandas as pd
from flask import Flask, request, jsonify, render_template, send_file
from werkzeug.utils import secure_filename
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from subprocess import run

# Config
UPLOAD_FOLDER = 'uploads'
DOWNLOAD_FOLDER = 'downloads'
FOLDER_BEFORE = 'Screenshot before popup'
FOLDER_AFTER = 'Screenshot after popup'
ALLOWED_EXTENSIONS = {'csv'}
WAIT_TIME = 3
OUTPUT_EXCEL = os.path.join(DOWNLOAD_FOLDER, 'output.xlsx')

# App setup
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure all required folders exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)
os.makedirs(FOLDER_BEFORE, exist_ok=True)
os.makedirs(FOLDER_AFTER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def close_common_popups(driver):
    try:
        time.sleep(2)
        close_elements = driver.find_elements(By.XPATH, "//button | //*[@role='button'] | //span")
        for el in close_elements:
            try:
                text = el.text.strip().lower()
                aria_label = (el.get_attribute("aria-label") or "").strip().lower()
                if any(keyword in text for keyword in [
                    '✕', '×', 'close', 'accept', 'agree', 'allow', 'ok', 'got it',
                    'yes', 'no', 'continue', 'apply', 'join now'
                ]) or any(keyword in aria_label for keyword in ['close', 'dismiss', 'popup']):
                    if el.is_displayed() and el.is_enabled():
                        el.click()
                        time.sleep(2)
                        return True
            except:
                continue
        fallback_btns = driver.find_elements(By.XPATH, "//button")
        for btn in fallback_btns:
            try:
                if btn.is_displayed() and btn.is_enabled():
                    btn.click()
                    time.sleep(2)
                    return True
            except:
                continue
    except Exception as e:
        print(f"Popup handler error: {e}")
    return False

@app.route('/')
def index():
    return render_template('upload.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        process_csv(filepath)

        try:
            result = run(["python", "script.py"], capture_output=True, text=True)
            print(result.stdout)
            print(result.stderr)
        except Exception as e:
            return jsonify({'error': f'Failed to run script.py: {e}'}), 500

        if os.path.exists(OUTPUT_EXCEL):
            df_output = pd.read_excel(OUTPUT_EXCEL)
            return jsonify({'data': df_output.to_dict(orient='records')})
        else:
            return jsonify({'error': 'Output Excel file not found'}), 500

    return jsonify({'error': 'Invalid file type'}), 400

@app.route('/download')
def download_file():
    if os.path.exists(OUTPUT_EXCEL):
        return send_file(OUTPUT_EXCEL, as_attachment=True)
    return "Output file not found", 404

def process_csv(csv_path):
    df = pd.read_csv(csv_path)

    options = Options()
    options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
    options.headless = True
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-popup-blocking")

    driver = webdriver.Chrome(options=options)

    for index, row in df.iterrows():
        url = row['URL']
        id_ = row['ID']
        try:
            print(f"\nOpening {url}")
            driver.get(url)
            time.sleep(WAIT_TIME)

            before_path = os.path.join(FOLDER_BEFORE, f"{id_}.png")
            driver.save_screenshot(before_path)

            close_common_popups(driver)

            after_path = os.path.join(FOLDER_AFTER, f"{id_}.png")
            driver.save_screenshot(after_path)

        except Exception as e:
            print(f"Error with {url}: {e}")

    driver.quit()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
