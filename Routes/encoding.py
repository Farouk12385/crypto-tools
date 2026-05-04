from flask import Blueprint, request, jsonify
import base64
import urllib.parse

encoding_bp = Blueprint('encoding', __name__)


# ── ENCODE ──────────────────────────────────────
@encoding_bp.route('/api/encoding/encode', methods=['POST'])
def encode():
    data      = request.json
    text      = data.get('text', '')
    enc_type  = data.get('type', 'Base64')   # Base64 | Hex | URL

    if not text:
        return jsonify({'error': 'Input text is empty'}), 400

    try:
        if enc_type == 'Base64':
            result = base64.b64encode(text.encode('utf-8')).decode('utf-8')

        elif enc_type == 'Hex':
            result = text.encode('utf-8').hex()

        elif enc_type == 'URL':
            result = urllib.parse.quote(text, safe='')

        else:
            return jsonify({'error': 'Unknown encoding type'}), 400

        return jsonify({'result': result})

    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ── DECODE ──────────────────────────────────────
@encoding_bp.route('/api/encoding/decode', methods=['POST'])
def decode():
    data      = request.json
    text      = data.get('text', '')
    enc_type  = data.get('type', 'Base64')   # Base64 | Hex | URL

    if not text:
        return jsonify({'error': 'Input text is empty'}), 400

    try:
        if enc_type == 'Base64':
            decoded_bytes = base64.b64decode(text)
            result        = decoded_bytes.decode('utf-8')

        elif enc_type == 'Hex':
            decoded_bytes = bytes.fromhex(text)
            result        = decoded_bytes.decode('utf-8')

        elif enc_type == 'URL':
            result = urllib.parse.unquote(text)

        else:
            return jsonify({'error': 'Unknown encoding type'}), 400

        return jsonify({'result': result})

    except Exception as e:
        return jsonify({'error': 'Decoding failed — make sure the input matches the selected format'}), 400
