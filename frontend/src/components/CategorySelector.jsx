import { useState } from "react"
import { motion } from "framer-motion"
import { Button } from "./ui/button"
import {
  Dumbbell,
  Laptop,
  ChefHat,
  TrendingUp,
  Brain,
  Plane,
  Camera,
  DollarSign,
  Baby,
  Sprout
} from "lucide-react"

const categoryIcons = {
  Fitness: Dumbbell,
  Tech: Laptop,
  Cooking: ChefHat,
  Marketing: TrendingUp,
  "Personal Development": Brain,
  Travel: Plane,
  Photography: Camera,
  Finance: DollarSign,
  Parenting: Baby,
  Gardening: Sprout
}

export default function CategorySelector({ categories, onSelect, loading }) {
  const [selectedCategory, setSelectedCategory] = useState(null)

  const handleSelect = (category) => {
    setSelectedCategory(category)
    onSelect(category)
  }

  return (
    <div className="w-full">
      <div className="text-center mb-8">
        <h2 className="text-2xl font-bold text-gray-800 mb-2">
          Choose Your Content Category
        </h2>
        <p className="text-gray-600">
          Select a category to generate your personalized 7-day content calendar
        </p>
      </div>

      <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-4">
        {categories.map((category) => {
          const Icon = categoryIcons[category] || Brain
          const isSelected = selectedCategory === category

          return (
            <motion.div
              key={category}
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.3 }}
            >
              <Button
                variant={isSelected ? "default" : "outline"}
                className={`w-full h-24 flex flex-col items-center justify-center gap-2 transition-all ${
                  isSelected ? "ring-2 ring-primary" : ""
                } ${loading ? "opacity-50 cursor-not-allowed" : ""}`}
                onClick={() => handleSelect(category)}
                disabled={loading}
              >
                <Icon className="h-6 w-6" />
                <span className="text-sm font-medium text-center">{category}</span>
              </Button>
            </motion.div>
          )
        })}
      </div>

      {loading && (
        <div className="mt-8 text-center">
          <div className="inline-flex items-center gap-2 text-gray-600">
            <div className="w-5 h-5 border-2 border-gray-300 border-t-primary rounded-full animate-spin"></div>
            <span>Generating your content calendar...</span>
          </div>
        </div>
      )}
    </div>
  )
}
