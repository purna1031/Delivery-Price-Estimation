from flask import Flask, request, jsonify
from graph_workflow import run_graph

flask_app = Flask(__name__)

@flask_app.route('/calculate_price', methods=['POST'])
def calculate_price():
    """API endpoint to calculate delivery price."""
    data = request.get_json()

    if not data:
        return jsonify({"error": "Invalid JSON input"}), 400

    # Basic input validation
    required_fields = ['material_type', 'distance', 'urgency', 'weight', 'location_type']
    if not all(field in data for field in required_fields):
        return jsonify({"error": f"Missing required fields: {required_fields}"}), 400

    try:
        # Run the LangGraph workflow
        final_state = run_graph(data)

        if final_state.get("error_message"):
            response_data = {
                "ticket_id": final_state.get('ticket_id'),
                "status": "Failed",
                "message": "Your delivery request could not be processed and has been escalated.",
                "error": final_state["error_message"]
            }
            return jsonify(response_data), 500
        else:
            response_data = {
                "ticket_id": final_state.get('ticket_id'),
                "status": "Success",
                "total_price": final_state.get('total_price'),
                "calculation_log": final_state.get('action_log')
            }
            return jsonify(response_data), 200

    except Exception as e:
        return jsonify({"error": "An unexpected server error occurred.", "details": str(e)}), 500

if __name__ == '__main__':
    flask_app.run(debug=True)