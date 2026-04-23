from flask import Blueprint, request, jsonify, current_app


def handle_detection():
    data = request.get_json()

    if not data or "code" not in data:
        return jsonify({
            "success": False,
            "error": "Missing 'code' field"
        }), 400

    user_code = data["code"]

    # safely get service
    service = current_app.config.get("code_ai_service")

    if service is None:
        return jsonify({
            "success": False,
            "error": "Model service not initialized"
        }), 500

    try:
        result = service.detect(user_code)

        return jsonify({
            "success": True,
            "data": result
        }), 200

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500