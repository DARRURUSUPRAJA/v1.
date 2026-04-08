@app.route('/view', methods=['GET'])
def view_task():
    return jsonify(tasks)