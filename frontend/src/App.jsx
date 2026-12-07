import { Routes, Route, useLocation } from 'react-router-dom'
import Navbar from './components/Navbar'
import Footer from './components/Footer'
import ProtectedRoute from './components/ProtectedRoute'
import Home from './pages/Home'
import Recommendations from './pages/Recommendations'
import Assistant from './pages/Assistant'
import Login from './pages/Login'
import AdminDashboard from './pages/AdminDashboard'
import ManageCourses from './pages/ManageCourses'
import AddCourse from './pages/AddCourse'
import Analytics from './pages/Analytics'
import NotFound from './pages/NotFound'
import ErrorBoundary from './components/ErrorBoundary'
import AssistantWidget from './components/AssistantWidget'

export default function App() {
  const location = useLocation()
  return (
    <div className="min-h-screen flex flex-col">
      <Navbar />
      <main className="flex-1">
        <ErrorBoundary key={location.pathname}>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/recommend" element={<Recommendations />} />
          <Route path="/assistant" element={<Assistant />} />
          <Route path="/login" element={<Login />} />
          <Route path="/admin" element={<ProtectedRoute><AdminDashboard /></ProtectedRoute>} />
          <Route path="/admin/courses" element={<ProtectedRoute><ManageCourses /></ProtectedRoute>} />
          <Route path="/admin/add-course" element={<ProtectedRoute><AddCourse /></ProtectedRoute>} />
          <Route path="/admin/analytics" element={<ProtectedRoute><Analytics /></ProtectedRoute>} />
          <Route path="*" element={<NotFound />} />
        </Routes>
        </ErrorBoundary>
      </main>
      <Footer />
      <AssistantWidget />
    </div>
  )
}
