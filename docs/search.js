const search = document.querySelector('input[type="search"]')
const posts = [...document.querySelectorAll('.posts li')]
const empty = document.querySelector('[role="status"]')

function filterPosts() {
  const query = search.value.trim().toLowerCase()
  for (const post of posts) {
    post.hidden = !post.textContent.toLowerCase().includes(query)
  }
  empty.hidden = posts.some(post => !post.hidden)
}

if (posts.length) {
  search.hidden = false
  search.addEventListener('input', filterPosts)
  window.addEventListener('pageshow', filterPosts)
}
