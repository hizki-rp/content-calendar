import { motion } from "framer-motion"
import { Button } from "./ui/button"
import { Download, FileText, RefreshCw, CheckCircle2 } from "lucide-react"

const dayLabels = [
  "Monday",
  "Tuesday",
  "Wednesday",
  "Thursday",
  "Friday",
  "Saturday",
  "Sunday"
]

export default function ContentPlan({ plan, category, onDownloadPDF, onDownloadCSV, onReset }) {
  const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

  const handleDownloadPDF = () => {
    window.open(`${API_URL}/api/download/pdf/?category=${encodeURIComponent(category)}`, '_blank')
  }

  const handleDownloadCSV = () => {
    window.open(`${API_URL}/api/download/csv/?category=${encodeURIComponent(category)}`, '_blank')
  }

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
      className="w-full"
    >
      {/* Header */}
      <div className="text-center mb-8">
        <div className="inline-flex items-center gap-2 mb-2">
          <CheckCircle2 className="h-6 w-6 text-green-600" />
          <h2 className="text-3xl font-bold text-gray-800">
            Your {category} Content Calendar
          </h2>
        </div>
        <p className="text-gray-600">
          7 days of content ideas to keep your audience engaged
        </p>
      </div>

      {/* Content Plan Grid */}
      <div className="bg-white rounded-xl shadow-lg border border-gray-200 overflow-hidden mb-6">
        <div className="divide-y divide-gray-100">
          {plan.map((idea, index) => (
            <motion.div
              key={index}
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ duration: 0.3, delay: index * 0.1 }}
              className="p-6 hover:bg-gray-50 transition-colors"
            >
              <div className="flex items-start gap-4">
                <div className="flex-shrink-0">
                  <div className="w-12 h-12 rounded-full bg-primary/10 flex items-center justify-center">
                    <span className="text-primary font-bold text-lg">{index + 1}</span>
                  </div>
                </div>
                <div className="flex-1 min-w-0">
                  <h3 className="text-sm font-semibold text-primary mb-1">
                    {dayLabels[index]}
                  </h3>
                  <p className="text-gray-800 leading-relaxed">{idea}</p>
                </div>
              </div>
            </motion.div>
          ))}
        </div>
      </div>

      {/* Tips Box */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, delay: 0.8 }}
        className="bg-gradient-to-r from-blue-50 to-indigo-50 border border-blue-200 rounded-xl p-6 mb-6"
      >
        <h3 className="font-bold text-gray-800 mb-3 flex items-center gap-2">
          <span className="text-xl">💡</span>
          Pro Tips for Maximum Impact
        </h3>
        <ul className="space-y-2 text-sm text-gray-700">
          <li className="flex items-start gap-2">
            <span className="text-blue-600 mt-0.5">•</span>
            <span>Adapt each idea to match your unique voice and brand personality</span>
          </li>
          <li className="flex items-start gap-2">
            <span className="text-blue-600 mt-0.5">•</span>
            <span>Use scheduling tools to plan your week in advance</span>
          </li>
          <li className="flex items-start gap-2">
            <span className="text-blue-600 mt-0.5">•</span>
            <span>Track which themes get the most engagement and double down</span>
          </li>
          <li className="flex items-start gap-2">
            <span className="text-blue-600 mt-0.5">•</span>
            <span>Mix content formats: videos, carousels, stories, and text posts</span>
          </li>
        </ul>
      </motion.div>

      {/* Action Buttons */}
      <div className="flex flex-col sm:flex-row gap-4 justify-center items-center">
        <Button
          onClick={handleDownloadPDF}
          size="lg"
          className="w-full sm:w-auto gap-2"
        >
          <Download className="h-4 w-4" />
          Download PDF
        </Button>

        <Button
          onClick={handleDownloadCSV}
          variant="outline"
          size="lg"
          className="w-full sm:w-auto gap-2"
        >
          <FileText className="h-4 w-4" />
          Download CSV
        </Button>

        <Button
          onClick={onReset}
          variant="ghost"
          size="lg"
          className="w-full sm:w-auto gap-2"
        >
          <RefreshCw className="h-4 w-4" />
          Try Another Category
        </Button>
      </div>

      {/* Footer Note */}
      <p className="text-center text-sm text-gray-500 mt-6">
        Downloads are free! Use these ideas to power your content strategy.
      </p>
    </motion.div>
  )
}
