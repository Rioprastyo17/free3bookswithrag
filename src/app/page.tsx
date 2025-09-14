import styles from './home.module.css'

export default function HomePage() {
  return (
    <div className={styles.container}>
      <h1 className={styles.title}>Free3Books</h1>
      <h1 className={styles.motto}>"Free And Low Cost"</h1>
      <p className={styles.description}>
      Free3Books is a digital library application that provides + 500 ebooks (continuously improved) with local AI agent features by ebook and is equipped with a chat history download feature.
      </p>
      <button className={styles.button}>Get Started</button>
      <div className={styles.footer}>
        © 2025 Free3Book@lib. All rights reserved.
      </div>
    </div>
  )
}