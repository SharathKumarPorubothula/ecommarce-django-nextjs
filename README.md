# E-commerce Application

A full-stack e-commerce application built with Next.js frontend and Django backend, featuring Redux state management for product filtering and cart functionality.

## 🚀 Features

- **Product Management**: Display products with images, descriptions, and pricing
- **Category Filtering**: Filter products by category using Redux state management
- **Search Functionality**: Search products by category name
- **User Authentication**: Register and login functionality
- **Responsive Design**: Mobile-friendly interface
- **Real-time State Updates**: Redux-powered state management

## 🛠️ Tech Stack

### Frontend
- **Next.js 15.4.2** - React framework
- **React 19.1.0** - UI library
- **Redux Toolkit** - State management
- **React Redux** - Redux bindings for React
- **React Icons** - Icon library

### Backend
- **Django 5.2.4** - Python web framework
- **PostgreSQL** - Database
- **Django CORS Headers** - Cross-origin resource sharing
- **bcrypt** - Password hashing

## 📁 Project Structure

```
E_commerce/
├── frontend/my-app/          # Next.js frontend
│   ├── src/app/
│   │   ├── Lib/             # Redux store and slice
│   │   ├── ProductList/     # Product display component
│   │   ├── navbar/          # Navigation component
│   │   ├── login/           # Login page
│   │   ├── register/        # Registration page
│   │   └── footer/          # Footer component
│   └── package.json
├── backend/server/           # Django backend
│   ├── server/
│   │   ├── models.py        # Database models
│   │   ├── views.py         # API endpoints
│   │   ├── urls.py          # URL routing
│   │   └── settings.py      # Django settings
│   └── manage.py
└── README.md
```

## 🔧 Installation & Setup

### Prerequisites
- Node.js (v18 or higher)
- Python (v3.8 or higher)
- PostgreSQL database

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend/server
   ```

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up database:**
   - Create a PostgreSQL database
   - Update database settings in `server/settings.py`

4. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Add sample products (optional):**
   ```bash
   python add_sample_products.py
   ```

6. **Start Django server:**
   ```bash
   python manage.py runserver
   ```

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend/my-app
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start development server:**
   ```bash
   npm run dev
   ```

### Quick Start (Windows)

Use the provided scripts to start both servers:

```bash
# Using PowerShell
.\start_servers.ps1

# Using Batch file
.\start_servers.bat
```

## 🌐 API Endpoints

### Products
- `GET /products/` - Get all products

### Authentication
- `POST /user/` - Register new user
- `POST /login/` - User login

## 🔄 Redux State Management

### Store Structure
```javascript
{
  product: {
    products: [],           // All products from API
    filteredProducts: [],   // Currently filtered products
    currentFilter: "All"    // Current filter category
  }
}
```

### Actions
- `setData(products)` - Set products from API
- `filterByCategory(category)` - Filter products by category
- `addProduct(product)` - Add new product
- `reset()` - Reset to initial state

### Usage Example
```javascript
import { useSelector, useDispatch } from 'react-redux';
import { setData, filterByCategory } from '../Lib/slice';

// In component
const dispatch = useDispatch();
const { products, filteredProducts, currentFilter } = useSelector(state => state.product);

// Dispatch actions
dispatch(setData(apiData));
dispatch(filterByCategory('Smartphones'));
```

## 🎯 Key Features Implementation

### 1. Product Filtering
- **Redux Integration**: Products are stored in Redux store
- **Real-time Filtering**: Filter updates immediately reflect in UI
- **Category-based**: Filter by predefined categories
- **Search Integration**: Search bar filters by category name

### 2. State Management
- **Centralized Store**: All product data managed in Redux
- **Immutable Updates**: Using Redux Toolkit's Immer integration
- **Debug Logging**: Development mode includes state change logging
- **Performance Optimized**: Components only re-render when relevant state changes

### 3. API Integration
- **CORS Configured**: Backend allows frontend requests
- **Error Handling**: Proper error states and loading indicators
- **Abort Controller**: Prevents memory leaks on component unmount

## 🐛 Debugging

### Development Mode Features
- **Console Logging**: Redux state changes logged to console
- **Debug Display**: Shows current state on main page
- **Store Subscription**: Automatic logging of all state updates

### Common Issues
1. **Products not loading**: Check if Django server is running
2. **Filtering not working**: Verify Redux store is properly connected
3. **CORS errors**: Ensure Django CORS settings are correct

## 📱 Responsive Design

The application is fully responsive with:
- Mobile-first approach
- Flexible grid layouts
- Touch-friendly interactions
- Optimized for all screen sizes

## 🔒 Security Features

- **Password Hashing**: bcrypt for secure password storage
- **CSRF Protection**: Django CSRF middleware
- **Input Validation**: Server-side validation for all inputs
- **CORS Configuration**: Proper cross-origin request handling

## 🚀 Deployment

### Frontend (Vercel/Netlify)
1. Build the project: `npm run build`
2. Deploy to your preferred platform

### Backend (Heroku/DigitalOcean)
1. Configure environment variables
2. Set up PostgreSQL database
3. Deploy Django application

## 📝 License

This project is for educational purposes.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

---

**Note**: This application is designed for learning and development purposes. For production use, additional security measures and optimizations should be implemented. 