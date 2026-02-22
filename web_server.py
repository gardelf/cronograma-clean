#!/usr/bin/env python3
"""
Simple web server for cronograma with drag & drop
"""
from flask import Flask, send_file, jsonify, request
import os

app = Flask(__name__)

@app.route('/')
def index():
    """Serve the cronograma HTML"""
    return send_file('cronograma_v7_5_dragdrop.html')

@app.route('/save-order', methods=['POST'])
def save_order():
    """Save the new order of tasks"""
    data = request.json
    order = data.get('order', [])
    print(f"📋 Nuevo orden de tareas con horarios recalculados:")
    for task in order:
        print(f"  - {task['task_id']}: {task['start_time']}-{task['end_time']}")
    return jsonify({'success': True, 'message': 'Orden guardado'})

@app.route('/complete-task', methods=['POST'])
def complete_task():
    """Mark a task as completed"""
    data = request.json
    task_id = data.get('task_id')
    print(f"✅ Tarea completada: {task_id}")
    return jsonify({'success': True, 'message': 'Tarea completada'})

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port, debug=False)
