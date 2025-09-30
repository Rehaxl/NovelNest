# NovelNest 📚❤️

**Swipe, Swap, and Connect with Fellow Book Lovers!**

## 📖 Description

NovelNest is a Tinder-style web application designed for book, novel, manga, and comic enthusiasts. It allows users to discover other readers through swipe-based profiles, exchange or swap books, engage in real-time chat with emoji and media sharing, and connect within a vibrant reading community. Currently focused on a Pune demo with map integration, the platform is built to be scalable for global use.

## ✨ Features

- **Swipe-Based Discovery**: Tinder-like interface to browse and match with other book lovers
- **Comprehensive Profiles**: Include profile pictures, book collections, favorite authors, reading lists, and swap-ready books
- **Real-Time Chat**: Communicate with matches using text, emojis, file, and video sharing
- **Map Integration**: Pune-focused demo using OpenStreetMap and Leaflet.js for location-based features
- **Secure Authentication**: JWT-based login and registration system
- **Book Management**: Add, organize, and mark books as available for swapping

## 📸 Screenshots

| Login/Signup | Discover | My Collection |
|--------------|----------|---------------|
| ![Login/Signup](./screenshots/Login_signup.png) | ![Discover](./screenshots/Discover.png) | ![My Collection](./screenshots/My_Collection.png) |

| Profile | Requests | Chats 1 |
|---------|----------|---------|
| ![Profile](./screenshots/profile.png) | ![Requests](./screenshots/Requests.png) | ![Chats 1](./screenshots/chats_1.png) |

| Chat 2 |  |  |
|--------|--|--|
| ![Chat 2](./screenshots/Chat_2.png) |  |  |

## 🛠️ Tech Stack

### Frontend
- **React** - UI library
- **TailwindCSS** - Utility-first CSS framework

### Backend
- **Django** / **Node.js** - Web framework
- **PostgreSQL** - Database
- **Redis** - Caching layer
- **Socket.IO** - Real-time communication

### Other Tools
- **JWT** - Authentication
- **OpenStreetMap/Leaflet.js** - Map integration

## 🚀 Getting Started

Follow these instructions to get NovelNest running on your local machine for development and testing.

### Prerequisites

- Node.js (v16 or higher)
- Python (v3.8 or higher) for Django backend
- PostgreSQL database
- Redis server

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/novelnest.git
   cd novelnest
   ```

2. **Set up the backend (Django)**
   ```bash
   # Install Python dependencies
   pip install -r requirements.txt

   # Set up PostgreSQL database
   # Create a database named 'novelnest' and update settings.py with your credentials

   # Run migrations
   python manage.py makemigrations
   python manage.py migrate

   # Create superuser (optional)
   python manage.py createsuperuser
   ```

3. **Set up the frontend (React)**
   ```bash
   cd frontend
   npm install
   ```

4. **Configure environment variables**
   - Copy `.env.example` to `.env` and fill in your API keys, database credentials, etc.

5. **Start the development servers**
   ```bash
   # Backend (in root directory)
   python manage.py runserver

   # Frontend (in another terminal, from frontend directory)
   npm start
   ```

6. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for detailed contribution guidelines.

## 💡 Inspiration

NovelNest was born from the desire to combine the excitement of social discovery apps like Tinder with the passion of book communities. In a world where physical bookstores are declining, we wanted to create a platform that not only helps readers find new books but also fosters meaningful connections through shared literary interests. The swipe mechanism makes book discovery fun and engaging, while the swapping feature promotes sustainable reading habits and community building.

---

**Happy Reading! 📚✨**
