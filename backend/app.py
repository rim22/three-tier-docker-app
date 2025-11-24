import os
from flask import Flask, jsonify, request
import psycopg2
from psycopg2.extras import RealDictCursor

app = Flask(__name__)

DB_HOST = os.getenv('DATABASE_HOST', 'db')
DB_PORT = int(os.getenv('DATABASE_PORT', 5432))
DB_NAME = os.getenv('DATABASE_NAME', 'appdb')
DB_USER = os.getenv('DATABASE_USER', 'appuser')
DB_PASSWORD = os.getenv('DATABASE_PASSWORD', 'apppassword')


def get_conn():
    return psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

@app.route('/items', methods=['GET'])
def list_items():
    conn = get_conn()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute('SELECT id, name, description, created_at FROM items ORDER BY id')
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(rows)

@app.route('/items', methods=['POST'])
def add_item():
    data = request.get_json(force=True)
    name = data.get('name')
    description = data.get('description', '')
    if not name:
        return jsonify({'error': 'name is required'}), 400

    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        'INSERT INTO items (name, description) VALUES (%s, %s) RETURNING id, created_at',
        (name, description)
    )
    new_id, created_at = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({'id': new_id, 'name': name, 'description': description, 'created_at': created_at}), 201

@app.route('/items/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute('DELETE FROM items WHERE id=%s RETURNING id', (item_id,))
    deleted = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    if not deleted:
        return jsonify({'error': 'Item not found'}), 404
    return jsonify({'status': 'deleted'})

@app.route('/items/<int:item_id>', methods=['PUT'])
def update_item(item_id):
    data = request.get_json(force=True)
    name = data.get('name')
    description = data.get('description', '')
    if not name:
        return jsonify({'error': 'name required'}), 400

    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        'UPDATE items SET name=%s, description=%s WHERE id=%s RETURNING id',
        (name, description, item_id)
    )
    updated = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    if not updated:
        return jsonify({'error': 'Item not found'}), 404
    return jsonify({'status': 'updated'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.getenv('FLASK_RUN_PORT', 5000)))
