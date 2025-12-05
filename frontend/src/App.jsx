import { useState, useEffect } from 'react'
import axios from 'axios'
import { motion } from 'framer-motion'
import CategorySelector from './components/CategorySelector'
import ContentPlan from './components/ContentPlan'
import { Sparkles, Calendar } from 'lucide-react'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

function App() {
  const [categories, setCategories] = useState([])
  const [selectedCategory, setSelectedCategory] = useState(null)
  const [plan, setPlan] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  // Fetch available categories on mount
  useEffect(() => {
    fetchCategories()
  }, [])

  const fetchCategories = async () => {
    try {
      const response = await axios.get(`${API_URL}/api/categories/`)
      setCategories(response.data.categories)
    } catch (err) {
      console.error('Error fetching categories:', err)
      // Fallback to default categories if API fails
      setCategories([
        'Fitness',
        'Tech',
        'Cooking',
        'Marketing',
        'Personal Development',
        'Travel',
        'Photography',
        'Finance',
        'Parenting',
        'Gardening'
      ])
    }
  }

  const handleCategorySelect = async (category) => {
    setSelectedCategory(category)
    setLoading(true)
    setError(null)

    try {
      const response = await axios.post(`${API_URL}/api/generate/`, {
        category: category
      })

      setPlan(response.data.plan)
    } catch (err) {
      console.error('Error generating plan:', err)
      setError('Failed to generate content plan. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  const handleReset = () => {
    setPlan(null)
    setSelectedCategory(null)
    setError(null)
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-indigo-50 to-purple-50">
      {/* Background Pattern */}
      <div className="absolute inset-0 bg-grid-pattern opacity-5 pointer-events-none"></div>

      <div className="relative z-10">
        {/* Header */}
        <header className="pt-12 pb-8">
          <motion.div
            initial={{ opacity: 0, y: -20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
            className="text-center"
          >
            <div className="inline-flex items-center gap-2 mb-4">
              <Calendar className="h-10 w-10 text-primary" />
              <h1 className="text-5xl font-bold bg-gradient-to-r from-primary to-purple-600 bg-clip-text text-transparent">
                Content Calendar Generator
              </h1>
            </div>
            <p className="text-xl text-gray-600 max-w-2xl mx-auto px-4">
              Beat creator's block with AI-powered content ideas. Generate a week of engaging posts in seconds.
            </p>
          </motion.div>
        </header>

        {/* Main Content */}
        <main className="container max-w-6xl mx-auto px-4 pb-16">
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ duration: 0.8, delay: 0.2 }}
          >
            {error && (
              <div className="mb-6 p-4 bg-red-50 border border-red-200 rounded-lg text-red-700 text-center">
                {error}
              </div>
            )}

            {!plan ? (
              <CategorySelector
                categories={categories}
                onSelect={handleCategorySelect}
                loading={loading}
              />
            ) : (
              <ContentPlan
                plan={plan}
                category={selectedCategory}
                onReset={handleReset}
              />
            )}
          </motion.div>
        </main>

        {/* Footer */}
        <footer className="py-8 text-center text-gray-600">
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ duration: 0.8, delay: 0.4 }}
          >
            <div className="flex items-center justify-center gap-2 mb-2">
              <Sparkles className="h-4 w-4" />
              <span className="text-sm">
                Made with ❤️ for content creators
              </span>
            </div>
            <p className="text-xs text-gray-500">
              Generate unlimited content calendars for free
            </p>
          </motion.div>
        </footer>
      </div>
    </div>
  )
}

export default App
