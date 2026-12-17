import { useEffect, useState } from 'react'
import { ArrowRight, Check, CircleAlert, RotateCcw, Sparkles } from 'lucide-react'
import { createRoot } from 'react-dom/client'
import './styles.css'

function QuizApp() {
  const [quizSets, setQuizSets] = useState([])
  const [selectedSetId, setSelectedSetId] = useState('')
  const [questions, setQuestions] = useState([])
  const [currentIndex, setCurrentIndex] = useState(0)
  const [selectedAnswer, setSelectedAnswer] = useState(null)
  const [score, setScore] = useState(0)
  const [status, setStatus] = useState('loading')

  useEffect(() => {
    fetch('/quiz/api/questions/')
      .then((response) => {
        if (!response.ok) throw new Error('Unable to load questions')
        return response.json()
      })
      .then((data) => {
        setQuizSets(data.sets)
        setSelectedSetId(data.sets[0].id)
        setQuestions(data.sets[0].questions)
        setStatus('ready')
      })
      .catch(() => setStatus('error'))
  }, [])

  const question = questions[currentIndex]
  const activeSet = quizSets.find((quizSet) => quizSet.id === selectedSetId)
  const isFinished = status === 'ready' && currentIndex >= questions.length
  const progress = questions.length ? Math.round((currentIndex / questions.length) * 100) : 0

  function chooseAnswer(answer) {
    if (selectedAnswer) return
    setSelectedAnswer(answer)
    if (answer === question.answer) setScore((currentScore) => currentScore + 1)
  }

  function nextQuestion() {
    setSelectedAnswer(null)
    setCurrentIndex((index) => index + 1)
  }

  function restartQuiz() {
    setCurrentIndex(0)
    setSelectedAnswer(null)
    setScore(0)
  }

  function changeQuizSet(event) {
    const nextSet = quizSets.find((quizSet) => quizSet.id === event.target.value)
    setSelectedSetId(nextSet.id)
    setQuestions(nextSet.questions)
    setCurrentIndex(0)
    setSelectedAnswer(null)
    setScore(0)
  }

  if (status === 'loading') return <main className="shell"><LoadingState /></main>
  if (status === 'error') {
    return <main className="shell"><StateMessage title="We lost the signal" body="The quiz questions could not be loaded. Refresh and try again." /></main>
  }
  if (isFinished) {
    return <main className="shell"><Results score={score} total={questions.length} onRestart={restartQuiz} /></main>
  }

  return (
    <main className="shell">
      <header className="topbar">
        <div className="brand"><span className="brand-mark"><Sparkles size={19} /></span><span>QuizHub</span></div>
      </header>
      <section className="quiz-layout">
        <aside className="intro-panel">
          <p className="eyebrow">Learn. Play. Repeat.</p>
          <h1>QuizHub</h1>
          <p className="intro-copy">A lively mix of trivia, culture, science, and tech. Discover something new, enjoy the challenge, and leave with a better story to tell.</p>
          <blockquote className="quote">
            <p>"Knowledge makes you great!"</p>
            <cite>~ Dr. A.P.J. Abdul Kalam</cite>
          </blockquote>
          <label className="set-picker">
            <span>Pick your vibe</span>
            <select value={selectedSetId} onChange={changeQuizSet}>
              {quizSets.map((quizSet) => <option value={quizSet.id} key={quizSet.id}>{quizSet.title}</option>)}
            </select>
            <small>{activeSet?.description}</small>
          </label>
          <div className="mini-stat"><strong>{String(questions.length).padStart(2, '0')}</strong><span>questions<br />in this round</span></div>
        </aside>
        <section className="quiz-card" aria-live="polite">
          <div className="card-meta"><span>Question {String(currentIndex + 1).padStart(2, '0')} / {String(questions.length).padStart(2, '0')}</span><span>{progress}% complete</span></div>
          <div className="progress-track"><span style={{ width: `${progress}%` }} /></div>
          <div className="question-block">
            <p className="question-kicker">Your next little discovery</p>
            <h2>{question.question}</h2>
            <div className="answers">
              {question.options.map((option, index) => {
                const isSelected = selectedAnswer === option
                const isCorrect = selectedAnswer && option === question.answer
                const className = `answer ${isSelected ? 'selected' : ''} ${isCorrect ? 'correct' : ''}`
                return (
                  <button className={className} key={option} onClick={() => chooseAnswer(option)}>
                    <span className="answer-index">{String.fromCharCode(65 + index)}</span>
                    <span>{option}</span>
                    {isCorrect && <Check className="answer-icon" size={18} />}
                    {isSelected && !isCorrect && <CircleAlert className="answer-icon" size={18} />}
                  </button>
                )
              })}
            </div>
          </div>
          <div className="card-footer">
            <span className="score-label">Current score <strong>{score}</strong></span>
            <button className="next-button" disabled={!selectedAnswer} onClick={nextQuestion}>{currentIndex === questions.length - 1 ? 'See result' : 'Next question'} <ArrowRight size={17} /></button>
          </div>
        </section>
      </section>
    </main>
  )
}

function LoadingState() {
  return <div className="state-card"><span className="loader" /><p>Preparing your questions...</p></div>
}

function StateMessage({ title, body }) {
  return <div className="state-card"><CircleAlert size={30} /><h1>{title}</h1><p>{body}</p></div>
}

function Results({ score, total, onRestart }) {
  const percentage = Math.round((score / total) * 100)
  const performance = percentage === 100 ? 'Excellent' : percentage >= 80 ? 'Distinction' : percentage >= 60 ? 'Good' : percentage >= 40 ? 'Average' : 'Keep practising'
  return <div className="results-card"><p className="eyebrow">Round complete</p><h1>Your curiosity<br /><em>paid off.</em></h1><div className="result-number">{score}<span>/{total}</span></div><div className="performance-badge">{performance}</div><p className="result-copy">You answered {percentage}% of the questions correctly. Keep the momentum going.</p><button className="restart-button" onClick={onRestart}><RotateCcw size={17} /> Try another round</button></div>
}

createRoot(document.getElementById('quiz-root')).render(<QuizApp />)
