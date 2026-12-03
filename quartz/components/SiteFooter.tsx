import { QuartzComponentConstructor, QuartzComponentProps } from "./types"

const SiteFooter = ({ displayClass }: QuartzComponentProps) => (
  <footer class={displayClass ?? ""}>
    <p>© 2026 Derry Ngamal_DG</p>
    <ul>
      <li>
        <a
          href="https://www.facebook.com/derryngamal.kulas"
          target="_blank"
          rel="noopener noreferrer"
        >
          Facebook
        </a>
      </li>
      <li>
        <a href="https://instagram.com" target="_blank" rel="noopener noreferrer">
          Instagram
        </a>
      </li>
      <li>
        <a href="mailto:derryngamal@gmail.com">Email</a>
      </li>
    </ul>
  </footer>
)

SiteFooter.css = `
footer {
  text-align: left;
  margin-bottom: 4rem;
  opacity: 0.85;
}

footer ul {
  list-style: none;
  margin: 0;
  padding: 0;
  display: flex;
  flex-direction: row;
  gap: 1rem;
}
`

export default (() => SiteFooter) satisfies QuartzComponentConstructor
