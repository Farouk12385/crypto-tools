from flask import Blueprint, request, jsonify
import hashlib
import base64

hashing_bp = Blueprint('hashing', __name__)

@hashing_bp.route('/api/hash', methods=['POST'])
def generate_hash():
    data = request.json
    text = data.get('text', '')
    algo = data.get('algorithm', 'SHA-256')
    salt = data.get('salt', '')
    output_format = data.get('format', 'hex')

    try:
        combined = (salt + text).encode()

        if algo == 'SHA-256':
            h = hashlib.sha256(combined).digest()
        elif algo == 'SHA-512':
            h = hashlib.sha512(combined).digest()
        elif algo == 'Salted-Hashing':
            h = hashlib.sha256(combined).digest()
        else:
            return jsonify({'error': 'Unknown algorithm'}), 400

        if output_format == 'hex':
            result = h.hex()
        elif output_format == 'base64':
            result = base64.b64encode(h).decode()
        else:
            return jsonify({'error': 'Invalid format'}), 400

        return jsonify({'result': result, 'length': len(h) * 8})

    except Exception as e:
        return jsonify({'error': str(e)}), 500