from flask import jsonify

from data_service import (
    load_prices,
    load_events,
    load_change_point
)


def register_routes(app):

    @app.route("/")
    def home():

        return jsonify({
            "message": "Brent Oil Change Point API"
        })


    @app.route("/api/prices")
    def prices():

        try:

            return jsonify(load_prices())

        except Exception as e:

            return jsonify({
                "error": str(e)
            }), 500


    @app.route("/api/events")
    def events():

        try:

            return jsonify(load_events())

        except Exception as e:

            return jsonify({
                "error": str(e)
            }), 500


    @app.route("/api/change-point")
    def change_point():

        try:

            return jsonify(load_change_point())

        except Exception as e:

            return jsonify({
                "error": str(e)
            }), 500