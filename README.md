# AI Shopping Chatbot

A conversational shopping assistant built with React frontend and Django backend, powered by Google's Gemini AI.

## Features

- **Product Browsing**: List and search through available products
- **AI-Powered Chat**: Natural language interaction using Gemini API
- **Cart Management**: Add products to cart through conversation
- **Order Processing**: Complete checkout flow via chat
- **Real-time Updates**: Live cart total and item count

## Tech Stack

- **Frontend**: React with TypeScript
- **Backend**: Django REST Framework
- **AI**: Google Gemini API
- **Database**: SQLite (development)

## Setup Instructions

### Prerequisites

- Python 3.8+
- Node.js 16+
- Google Gemini API Key

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create environment file:
```bash
copy .env.example .env
```

5. Add your Gemini API key to `.env`:
```
GEMINI_API_KEY=your_actual_api_key_here
```

6. Run migrations and populate data:
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py populate_products
```

7. Start Django server:
```bash
python manage.py runserver
```

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start React development server:
```bash
npm start
```

The application will be available at `http://localhost:3000`

## Usage Examples

### Basic Interactions

- **"Show products"** - Lists all available products
- **"What's the price of the backpack?"** - Get specific product pricing
- **"Do you have anything under ₹3000?"** - Filter products by price
- **"Add backpack to cart"** - Add items to shopping cart
- **"Checkout"** - Complete the order

### Sample Products

1. Laptop Backpack - ₹2,500
2. Wireless Headphones - ₹4,500
3. Smartphone Case - ₹800
4. Bluetooth Speaker - ₹3,200
5. USB Cable - ₹500

## API Endpoints

### Products
- `GET /api/products/` - List all products
- `POST /api/products/order/` - Create new order

### Chat
- `POST /api/chat/message/` - Send message to AI assistant

## Project Structure

```
shopping-chatbot/
├── backend/
│   ├── chatbot_backend/
│   ├── products/
│   ├── chat/
│   └── requirements.txt
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
└── README.md
```

## Deployment

### Backend (Railway/Heroku)
1. Add `Procfile`: `web: gunicorn chatbot_backend.wsgi`
2. Add `runtime.txt`: `python-3.11.0`
3. Update `ALLOWED_HOSTS` in settings
4. Set environment variables

### Frontend (Vercel/Netlify)
1. Update API base URL for production
2. Build: `npm run build`
3. Deploy build folder

## Environment Variables

- `GEMINI_API_KEY` - Your Google Gemini API key
- `DEBUG` - Set to False in production
- `ALLOWED_HOSTS` - Add your domain in production

## License

MIT License