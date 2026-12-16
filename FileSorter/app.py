from flask import Flask, request, render_template, redirect, url_for, jsonify
from utils.pathValidator import isValidPath, createDict, sortItemByExtension, sanitizePath, createDir
from utils.directoryLogic import generateItemList
from os import path


app = Flask(__name__)
g_path = None

@app.route('/', methods=['GET', 'POST'])
def home():
    global g_path
    default = render_template('base.html', items=[{"name": "No Item Found!"}], other_btn_disabled=True)

    if request.method == 'POST':
        path = request.form["folderPath"]
        g_path = path
        if generateItemList(path):
            data_list = generateItemList(path)
            return render_template('base.html', items=data_list, other_btn_disabled=False)

        if isValidPath(path):
            path = sanitizePath(path)
            sample_list = createDict(path)
            g_path = path
            return render_template('base.html', items=sample_list, other_btn_disabled=False)
        else:
            print(path, "is not a valid path!")
            return default
    return default

# # For Future Feature
@app.route('/process-file', methods=['POST'])
def process_file():
    global g_path
    data = request.get_json(silent=True) or {}
    selected_item = data.get('item')

    print("Received path:", selected_item)
    if selected_item and path.isdir(selected_item):
        g_path = selected_item

    data_list = generateItemList(g_path)
    serializable_items = [
        {
            **item,
            "path": str(item["path"]),
        }
        for item in (data_list or [])
    ]

    if serializable_items:
        return jsonify({
            "status": "success",
            "received_path": selected_item,
            "items": serializable_items,
            "other_btn_disabled": False
        })

    return jsonify({
        "status": "empty",
        "received_path": selected_item,
        "items": [],
        "other_btn_disabled": True
    })

@app.route('/sort-files', methods=['POST'])
def sort_files():
    # createDir()
    # sortItemByExtension(g_path)

    return redirect(url_for('refresh'))

@app.route('/refresh-1', methods=['GET', 'POST'])
def refresh():
    # print("Refreshing path: " + g_path)
    # sample_list = createDict(g_path)
    data_list = generateItemList(g_path)
    return render_template('base.html', items=data_list, other_btn_disabled=not data_list)

if __name__ == '__main__':
    app.run(debug=True)
