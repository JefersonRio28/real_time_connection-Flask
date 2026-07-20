implement Pix payment API with real-time updates

- Create routes for generating, retrieving, and confirming Pix payments.
- Integrate with SQLite database using SQLAlchemy.
- Implement WebSockets (Flask-SocketIO) to notify the front-end upon payment confirmation.
- Handle static page rendering and QR code image serving.

* Core Tech Stack: Built with Flask, integrated with SQLAlchemy for SQLite database persistence, and Flask-SocketIO to enable real-time, bi-directional WebSocket communication.
* Payment Creation (POST): Receives the transaction value, calculates a 30-minute expiration, generates Pix/QR code data via an external helper class, and saves the pending record to the database.
* QR Code Serving (GET): Dynamically serves the generated QR code PNG images directly from the project's static directory.
* Confirmation Webhook (POST): Simulates a bank callback, validates the payment ID and amount, updates the status to paid, and instantly fires a WebSocket event (payment-confirmed) to update the user's screen in real time.
* Payment Interface (GET): Dynamically renders the appropriate HTML page based on the transaction status (showing the QR code if pending, or a success page if already completed).
* Connection Management: Monitors and logs client connection and disconnection events via WebSockets directly to the server console. 
