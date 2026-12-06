import { useState } from 'react'

const sampleAnswers = [
  {
    question: 'Summarize this repository',
    match: /summari[sz]e|overview|what does/i,
    answer: 'The sample repository contains a web app and a CI workflow that builds the app and runs its tests.',
  },
  {
    question: 'Show open pull requests',
    match: /pull requests?|\bprs?\b/i,
    answer: 'The sample repository has one open pull request, #12, “Add repository selector”. It is awaiting review.',
  },
  {
    question: 'Check the latest workflow run',
    match: /workflow|actions|\bci\b/i,
    answer: 'The latest sample CI run passed on main. Both the build and test jobs completed successfully.',
  },
]

export default function App() {
  const [question, setQuestion] = useState('')
  const [messages, setMessages] = useState([])

  function ask(value) {
    const prompt = value.trim()
    if (!prompt) return

    const sample = sampleAnswers.find(({ match }) => match.test(prompt))
    const answer = sample?.answer ?? 'Try one of the sample questions to preview a repository response.'
    setMessages((previous) => [...previous, { prompt, answer }])
    setQuestion('')
  }

  return (
    <main>
      <header className="page-header">
        <span className="product-name">RepoPilot</span>
        <span className="status">Demo mode</span>
      </header>

      <section className="workspace" aria-labelledby="workspace-heading">
        <div className="intro">
          <p className="repository">Repository / demo/web-app</p>
          <h1 id="workspace-heading">Ask about your repository</h1>
          <p>Explore a sample GitHub repository, its pull requests, and its workflow runs.</p>
        </div>

        <ul className="suggestions" aria-label="Suggested questions">
          {sampleAnswers.map(({ question: suggestion }) => (
            <li key={suggestion}>
              <button type="button" onClick={() => ask(suggestion)}>{suggestion}</button>
            </li>
          ))}
        </ul>

        <div className="conversation" role="log" aria-label="Conversation" aria-relevant="additions">
          {messages.map(({ prompt, answer }, index) => (
            <article className="exchange" key={index}>
              <p className="prompt"><strong>You</strong>{prompt}</p>
              <p className="answer"><strong>RepoPilot</strong>{answer}</p>
            </article>
          ))}
        </div>

        <form onSubmit={(event) => { event.preventDefault(); ask(question) }}>
          <label htmlFor="question">Your question</label>
          <div className="composer">
            <input
              id="question"
              value={question}
              onChange={(event) => setQuestion(event.target.value)}
              placeholder="Ask about the sample repository"
            />
            <button type="submit" disabled={!question.trim()}>Send</button>
          </div>
        </form>
      </section>
    </main>
  )
}
