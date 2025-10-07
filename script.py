# import os
# import base64
# import requests
# import openpyxl

# # Constants
# API_URL = "http://localhost:1234/v1/chat/completions"
# MODEL_ID = "google/gemma-3-4b"
# FOLDERS = ["Screenshot before popup", "Screenshot after popup"]
# OUTPUT_EXCEL = "output.xlsx"

# # Create Excel workbook
# wb = openpyxl.Workbook()
# ws = wb.active
# ws.append(["Folder", "Image Name", "Product Name", "Price", "Color", "Full Response"])

# def process_folder(folder_name):
#     if not os.path.exists(folder_name):
#         print(f"❌ Folder not found: {folder_name}")
#         return

#     for filename in os.listdir(folder_name):
#         if filename.lower().endswith((".png", ".jpg", ".jpeg")):
#             image_path = os.path.join(folder_name, filename)
#             with open(image_path, "rb") as img_file:
#                 image_base64 = base64.b64encode(img_file.read()).decode("utf-8")

#             # Prepare API payload
#             payload = {
#                 "model": MODEL_ID,
#                 "messages": [
#                     {
#                         "role": "user",
#                         "content": [
#                             {"type": "text", "text": "Fetch product name, price, color from this image."},
#                             {
#                                 "type": "image_url",
#                                 "image_url": {
#                                     "url": f"data:image/jpeg;base64,{image_base64}"
#                                 }
#                             }
#                         ]
#                     }
#                 ]
#             }

#             try:
#                 response = requests.post(API_URL, json=payload)
#                 data = response.json()

#                 # Extract the message text
#                 result_text = data['choices'][0]['message']['content']

#                 # Try to extract fields
#                 product = price = color = "Not Found"
#                 lines = result_text.lower().splitlines()
#                 for line in lines:
#                     if "product" in line: product = line.split(":")[-1].strip()
#                     if "price" in line: price = line.split(":")[-1].strip()
#                     if "color" in line: color = line.split(":")[-1].strip()

#                 # Write to Excel
#                 ws.append([folder_name, filename, product, price, color, result_text])
#                 print(f"✅ Processed {folder_name}/{filename}: Product={product}, Price={price}, Color={color}")

#             except Exception as e:
#                 ws.append([folder_name, filename, "ERROR", "ERROR", "ERROR", str(e)])
#                 print(f"❌ Failed on {folder_name}/{filename}: {e}")

# # Process both folders
# for folder in FOLDERS:
#     process_folder(folder)

# # Save the results
# wb.save(OUTPUT_EXCEL)
# print(f"✅ All data saved to {OUTPUT_EXCEL}")

import os
import base64
import requests
import openpyxl

# Constants
API_URL = "http://localhost:1234/v1/chat/completions"
MODEL_ID = "google/gemma-3-4b"
FOLDERS = ["Screenshot before popup", "Screenshot after popup"]
OUTPUT_EXCEL = "output.xlsx"

# Status symbols
OK = "[OK]"
ERR = "[ERROR]"

# Create Excel workbook
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Product Info"
ws.append([
    "Folder Name",
    "Image Name",
    "Product Name",
    "Price",
    "Color",
    "Full Response"
])

def extract_fields(response_text):
    """
    Try to extract product, price, and color from AI response text.
    """
    product = price = color = "Not Found"
    lines = response_text.lower().splitlines()
    for line in lines:
        if "product" in line and ":" in line:
            product = line.split(":")[-1].strip()
        elif "price" in line and ":" in line:
            price = line.split(":")[-1].strip()
        elif "color" in line and ":" in line:
            color = line.split(":")[-1].strip()
    return product, price, color

def process_image(folder_name, filename):
    image_path = os.path.join(folder_name, filename)

    # Read and encode image to base64
    with open(image_path, "rb") as img_file:
        image_base64 = base64.b64encode(img_file.read()).decode("utf-8")

    # Prepare payload for LM Studio API
    payload = {
        "model": MODEL_ID,
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": "Fetch product name, price, color from this image."},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image_base64}"
                        }
                    }
                ]
            }
        ]
    }

    try:
        response = requests.post(API_URL, json=payload)
        data = response.json()
        result_text = data['choices'][0]['message']['content']

        product, price, color = extract_fields(result_text)

        # Save row to Excel
        ws.append([folder_name, filename, product, price, color, result_text])
        print(f"{OK} {folder_name}/{filename} -> Product={product}, Price={price}, Color={color}")

    except Exception as e:
        ws.append([folder_name, filename, "ERROR", "ERROR", "ERROR", str(e)])
        print(f"{ERR} {folder_name}/{filename} -> {e}")

def process_folder(folder_name):
    if not os.path.exists(folder_name):
        print(f"{ERR} Folder not found: {folder_name}")
        return

    for filename in os.listdir(folder_name):
        if filename.lower().endswith((".png", ".jpg", ".jpeg")):
            process_image(folder_name, filename)

# Process all folders
for folder in FOLDERS:
    process_folder(folder)

# Save final Excel output
wb.save(OUTPUT_EXCEL)
print(f"{OK} All data saved to {OUTPUT_EXCEL}")
