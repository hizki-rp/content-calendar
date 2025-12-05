"""
Content ideas database for different categories.
Each category has a 7-day content plan with themed daily ideas.
"""

IDEAS = {
    "Fitness": [
        "Myth-Busting Monday: Debunk a common fitness myth (e.g., 'Cardio is the only way to lose fat')",
        "Transformation Tuesday: Share a client success story or before/after transformation",
        "Workout Wednesday: Quick 10-15 minute routine for busy people",
        "Secret Tool Thursday: Underrated gym equipment or fitness tool under $20",
        "Fuel Friday: Healthy meal prep idea or high-protein recipe",
        "Struggle Saturday: Overcoming common workout barriers (boredom, motivation, time)",
        "Wins & Recap Sunday: Weekly progress reflection and goal setting for next week"
    ],
    "Tech": [
        "Myth-Busting Monday: Debunk a tech myth (e.g., 'Macs don't get viruses')",
        "Tool Tuesday: Free AI tool or software you didn't know about",
        "Workflow Wednesday: Keyboard shortcuts or productivity hacks that save hours",
        "Secret Feature Thursday: Hidden browser trick or lesser-known feature",
        "Future Friday: What's coming in AI/tech next year? Predictions and trends",
        "Fail Saturday: Tech project that went wrong and lessons learned",
        "Learn Sunday: One new tech concept to study this week"
    ],
    "Cooking": [
        "Myth-Busting Monday: Debunk a cooking myth (e.g., 'You must rinse pasta')",
        "Recipe Tuesday: Quick 15-minute dinner recipe for two",
        "Hack Wednesday: Kitchen hack (e.g., how to revive stale bread)",
        "Secret Ingredient Thursday: Umami booster or ingredient under $5",
        "Leftover Friday: Transform last night's dinner into a new meal",
        "Fail Saturday: Cooking fail story (e.g., cake that collapsed and how to fix it)",
        "Plan Sunday: Weekly meal prep guide and grocery list"
    ],
    "Marketing": [
        "Myth-Busting Monday: Marketing myth debunked (e.g., 'You need a huge budget')",
        "Tactic Tuesday: One marketing tactic that's working right now",
        "Workflow Wednesday: Automation tool or template that saves time",
        "Secret Strategy Thursday: Underrated platform or channel to explore",
        "Funnel Friday: Break down a successful customer journey",
        "Struggle Saturday: Common marketing challenge and how to overcome it",
        "Stats Sunday: Share your metrics, wins, and lessons from the week"
    ],
    "Personal Development": [
        "Myth-Busting Monday: Self-help myth debunked (e.g., 'Wake up at 5am to be successful')",
        "Transformation Tuesday: Personal growth story or mindset shift",
        "Wisdom Wednesday: Book summary or key lesson from a mentor",
        "Secret Tool Thursday: App or habit tracker that changed your life",
        "Reflection Friday: Weekly journaling prompt or self-assessment",
        "Struggle Saturday: Overcoming procrastination, fear, or self-doubt",
        "Success Sunday: Celebrate small wins and set intentions for the week"
    ],
    "Travel": [
        "Myth-Busting Monday: Travel myth debunked (e.g., 'Travel is too expensive')",
        "Destination Tuesday: Hidden gem or off-the-beaten-path location",
        "Hack Wednesday: Travel tip that saves money or time",
        "Secret Thursday: Local experience tourists miss",
        "Foodie Friday: Must-try local dish or food market",
        "Struggle Saturday: Travel fail story and how you handled it",
        "Planning Sunday: Itinerary tip or packing checklist"
    ],
    "Photography": [
        "Myth-Busting Monday: Photography myth debunked (e.g., 'You need expensive gear')",
        "Technique Tuesday: One composition rule or camera setting explained",
        "Workflow Wednesday: Editing tip or Lightroom preset",
        "Secret Spot Thursday: Best location for golden hour or unique shots",
        "Feedback Friday: Share a photo and ask for critique from your audience",
        "Struggle Saturday: Common photography challenge (lighting, focus, etc.)",
        "Showcase Sunday: Best photo of the week with the story behind it"
    ],
    "Finance": [
        "Myth-Busting Monday: Money myth debunked (e.g., 'You need to be rich to invest')",
        "Tip Tuesday: One actionable money-saving or investing tip",
        "Workflow Wednesday: Budgeting app or spreadsheet template",
        "Secret Thursday: Tax deduction or financial benefit people overlook",
        "Freedom Friday: Passive income idea or side hustle spotlight",
        "Struggle Saturday: Common financial mistake and how to avoid it",
        "Stats Sunday: Share your savings progress or financial wins"
    ],
    "Parenting": [
        "Myth-Busting Monday: Parenting myth debunked (e.g., 'Screen time is always bad')",
        "Transformation Tuesday: Parenting win or breakthrough moment",
        "Wisdom Wednesday: Book or expert advice that helped you",
        "Secret Tool Thursday: Product or app that makes parenting easier",
        "Fun Friday: Activity or game to do with kids on the weekend",
        "Struggle Saturday: Common parenting challenge and how you cope",
        "Reflection Sunday: Gratitude or lesson learned from your kids this week"
    ],
    "Gardening": [
        "Myth-Busting Monday: Gardening myth debunked (e.g., 'You need a big yard')",
        "Plant Tuesday: Spotlight on one plant variety and care tips",
        "Hack Wednesday: DIY gardening trick or upcycled tool",
        "Secret Thursday: Pest control or soil amendment that works wonders",
        "Harvest Friday: Recipe using homegrown produce",
        "Struggle Saturday: Common gardening problem and solution",
        "Planning Sunday: What to plant or prepare for next week/season"
    ]
}


def generate_plan(category):
    """
    Generate a 7-day content plan for the given category.
    Returns default (Fitness) if category not found.
    """
    return IDEAS.get(category, IDEAS["Fitness"])


def get_all_categories():
    """
    Return a list of all available categories.
    """
    return list(IDEAS.keys())
