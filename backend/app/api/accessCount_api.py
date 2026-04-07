# accessCount_api.py

from flask import Blueprint, jsonify
import json
import os

access_count_bp = Blueprint('access_count', __name__)

COUNTER_FILE = 'visit_count.json'

# 初始化访问量文件
if not os.path.exists(COUNTER_FILE):
    with open(COUNTER_FILE, 'w') as f:
        json.dump({'count': 0}, f)

def read_count():
    with open(COUNTER_FILE, 'r') as f:
        return json.load(f)['count']

def write_count(count):
    with open(COUNTER_FILE, 'w') as f:
        json.dump({'count': count}, f)

@access_count_bp.route('/api/visit-count', methods=['GET'])
def get_count():
    count = read_count()
    return jsonify({'count': count})

@access_count_bp.route('/api/visit-count', methods=['POST'])
def increment_count():
    count = read_count() + 1
    write_count(count)
    return jsonify({'count': count})
