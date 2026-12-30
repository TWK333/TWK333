<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./art/still.png">
  <img width="100%" src="./art/line-333.gif" alt="Tang Wai Kit, full-stack developer in Malaysia. A Line 333 train crosses Kuala Lumpur at dusk.">
</picture>

I'm **Tang Wai Kit**, a full-stack developer from Malaysia. I like building things you can move around on a screen. Give me a draggable shirt and I'll spend the afternoon figuring out what should happen when you let go halfway off the canvas.

[Visit my portfolio](https://tangwaikit.vercel.app/) · [Connect on LinkedIn](https://www.linkedin.com/in/wai-kit-tang-6873b4315/)

### My tech stack

<picture>
  <source media="(max-width: 640px) and (prefers-reduced-motion: reduce)" srcset="./art/skills-mobile.png">
  <source media="(prefers-reduced-motion: reduce)" srcset="./art/skills.png">
  <source media="(max-width: 640px)" srcset="./art/skills-mobile.gif">
  <img width="100%" src="./art/skills.gif" alt="Four pixel-art trains carry my tools. Languages: TypeScript, JavaScript, Go, Python and Java. Web and mobile: React, Vue, Next.js, React Native and Expo. Backend: Node.js, NestJS, Gin, FastAPI and Docker. Data: PostgreSQL, MySQL, Redis, MongoDB and Prisma.">
</picture>

### The last seat on Line 333

Two passengers tap **Book** at the same time. Both screens say seat 7A is free.

I love this kind of bug. You can test the button a hundred times on your own and never see it.

<details>
<summary><strong>How would I keep them from getting the same seat?</strong></summary>

I’d let the database decide. For a single journey, I’d give each seat one row and try to claim it in a single update.

```sql
UPDATE seats
SET passenger_id = $1
WHERE journey_id = $2 AND seat = '7A' AND passenger_id IS NULL
RETURNING seat;
```

In PostgreSQL, the second update waits for the first. If the first booking commits, the second gets no row back. That’s my cue to refresh the seat map and offer another spot.

My favourite part is writing the test. Send both requests together, then check that exactly one passenger gets a ticket.

</details>

[Browse all my repositories →](https://github.com/TWK333?tab=repositories)
