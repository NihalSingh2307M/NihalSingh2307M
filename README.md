<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:203a43,100:2c5364&height=200&section=header&text=Nihal%20Singh&fontSize=60&fontColor=ffffff&animation=fadeIn&fontAlignY=38" width="100%" alt="Nihal Singh" />

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=22&duration=3000&pause=900&color=61DAFB&center=true&vCenter=true&width=620&lines=Full-Stack+Developer%2C+Frontend-Oriented;Building+with+React%2C+GSAP+and+Three.js;Exploring+Verifiable+Credentials+with+MOSIP+Inji;Turning+ideas+into+interactive+products+%F0%9F%9A%80" alt="What I do" />

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/nihal-singh-77b67a3a1/)
[![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/nihal2309m)
[![Email](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:rexcode907@gmail.com)

<p>
<a href="#-about-me">About</a> •
<a href="#-featured-work">Projects</a> •
<a href="#-digital-identity--open-source">Open Source</a> •
<a href="#-tech-stack">Stack</a> •
<a href="#-github-activity">Activity</a> •
<a href="#-lets-connect">Connect</a>
</p>

</div>

## 👨‍💻 About Me

```js
const nihal = {
  role: "Full-Stack Developer @ Technocrat Blues",
  focus: ["Interactive UIs", "Scalable APIs", "Digital Identity"],
  currently: "Working across the MOSIP Inji ecosystem",
  sharpening: "Data Structures & Algorithms",
};
```

| 🔭 Building | 🤝 Contributing | 🌱 Practising |
|:---:|:---:|:---:|
| Animated, product-grade web interfaces | Verifiable credential tooling | Data structures and algorithms |

## 🚀 Featured Work

### 🛍️ [Forever — Fashion E-Commerce](https://github.com/NihalSingh2307M/E-Commerce)

A full-stack fashion store where shoppers can search by meaning, not just keywords, and ask a chatbot for help.

[![Live Demo](https://img.shields.io/badge/Live_Demo-000000?style=flat-square&logo=vercel)](https://forever-frontend.vercel.app)

- 🔍 **Semantic search** using local text embeddings and a vector database
- 🤖 **Shopping assistant** powered by an LLM through Groq
- 💳 **Payments** through Stripe, with JWT-based authentication
- ✨ **Motion design** with GSAP scroll effects

<details>
<summary><b>🏗️ View architecture</b></summary>

```mermaid
flowchart LR
  UI[React + Vite] --> API[Express API]
  API --> DB[(MongoDB)]
  API --> VDB[(Endee Vector DB)]
  API --> LLM[Groq LLM]
  API --> PAY[Stripe]
  API --> CDN[Cloudinary]
```

</details>

### 🌐 [Technocrat Blues Website](https://github.com/technocratblues/technocratblues)

A company website revamp built around smooth, scroll-driven storytelling.

[![Pull Request](https://img.shields.io/badge/Merged_PR-%239-8957e5?style=flat-square&logo=github)](https://github.com/technocratblues/technocratblues/pull/9)

- 🧭 **Single-page navigation** with hash-based scrolling
- 🎞️ **GSAP animations** on capability cards and an animated stats strip
- 🎨 **Design system** built CSS-first with Tailwind v4
- 🪟 **Glassmorphism navbar** that hides and reveals on scroll

## 🔐 Digital Identity & Open Source

Working with standards-based credentials (OpenID4VCI, W3C VC) across the Inji stack.

```mermaid
flowchart LR
  I[Inji Certify<br/>issues] --> W[Inji Web + Mimoto<br/>holds]
  I --> Q[PixelPass<br/>QR encoding]
  W --> V[Inji Verify<br/>verifies]
  Q --> V
```

| Repository | What it does | Stack |
|---|---|---|
| [**inji-certify**](https://github.com/NihalSingh2307M/inji-certify) | Signs and issues verifiable credentials | Java, Spring Boot |
| [**mimoto**](https://github.com/NihalSingh2307M/mimoto) | Backend service for Inji Mobile and Inji Web | Java, PostgreSQL |
| [**inji-web**](https://github.com/NihalSingh2307M/inji-web) | Web wallet to download, manage and share credentials | React |
| [**pixelpass**](https://github.com/NihalSingh2307M/pixelpass) | Encodes credentials into QR codes and decodes them | JavaScript, Kotlin |

<details>
<summary><b>🔬 What I've been digging into</b></summary>

<br>

- Claim 169 QR specification support in PixelPass, including compression detection and Jest tests
- End-to-end credential issuance and QR verification with Docker Compose

</details>

## 🧩 How I Build

- **Reusable over repeated:** animation logic lives in hooks, and components stay presentational.
- **Configuration over hardcoding:** values that change between environments stay out of the code.
- **Clean structure:** SOLID principles, so features can grow without rewrites.

## 🧠 Problem Solving

[**DSA**](https://github.com/NihalSingh2307M/DSA): my running collection of solved data structure and algorithm problems.

## 💻 Tech Stack

**Frontend**<br>
![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![Vite](https://img.shields.io/badge/Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white)
![TailwindCSS](https://img.shields.io/badge/Tailwind-38B2AC?style=for-the-badge&logo=tailwindcss&logoColor=white)
![GSAP](https://img.shields.io/badge/GSAP-88CE02?style=for-the-badge&logo=greensock&logoColor=white)
![Three.js](https://img.shields.io/badge/Three.js-000000?style=for-the-badge&logo=three.js&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)

**Backend & Data**<br>
![NodeJS](https://img.shields.io/badge/Node.js-6DA55F?style=for-the-badge&logo=nodedotjs&logoColor=white)
![Express](https://img.shields.io/badge/Express-404D59?style=for-the-badge&logo=express&logoColor=white)
![Spring Boot](https://img.shields.io/badge/Spring_Boot-6DB33F?style=for-the-badge&logo=springboot&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-4EA94B?style=for-the-badge&logo=mongodb&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)

**Languages & Tools**<br>
![JavaScript](https://img.shields.io/badge/JavaScript-323330?style=for-the-badge&logo=javascript&logoColor=F7DF1E)
![C++](https://img.shields.io/badge/C++-00599C?style=for-the-badge&logo=cplusplus&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white)

## 📊 GitHub Activity

<!-- Public stats services are shared and rate limited, so cards may
     occasionally fail to load. Self-host them if that happens often. -->
<div align="center">

<img height="170" src="https://github-readme-stats.vercel.app/api?username=NihalSingh2307M&theme=tokyonight&hide_border=true&show_icons=true" alt="GitHub stats" />
<img height="170" src="https://github-readme-stats.vercel.app/api/top-langs/?username=NihalSingh2307M&theme=tokyonight&hide_border=true&layout=compact" alt="Top languages" />

<img src="https://streak-stats.demolab.com/?user=NihalSingh2307M&theme=tokyonight&hide_border=true" alt="Contribution streak" />

<!-- The snake images live on the output branch, which only exists after
     the snake workflow has run successfully at least once. -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/NihalSingh2307M/NihalSingh2307M/output/snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/NihalSingh2307M/NihalSingh2307M/output/snake.svg" width="100%" alt="Contribution snake" />
</picture>

</div>

## 🤝 Let's Connect

<div align="center">

**Open to collaborating on interactive web experiences and open-source identity tooling.**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/nihal-singh-77b67a3a1/)
[![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/nihal2309m)
[![Email](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:rexcode907@gmail.com)

![Visitors](https://komarev.com/ghpvc/?username=NihalSingh2307M&style=flat-square&color=2c5364&label=Profile+views)

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:2c5364,50:203a43,100:0f2027&height=100&section=footer" width="100%" alt="" />

</div>
