@app.route('/update/<int:id>', methods=['PUT'])
def update_task(id):
    tasks[id]["status"] = "Completed"
    return jsonify(tasks)