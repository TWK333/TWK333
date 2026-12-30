<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./art/still.png">
  <img width="100%" src="./art/line-333.gif" alt="Tang Wai Kit, full-stack developer in Malaysia. A Line 333 train crosses Kuala Lumpur at dusk.">
</picture>

I'm **Tang Wai Kit**, a full-stack developer from Malaysia. I like building things you can move around on a screen. Give me a draggable shirt and I'll spend the afternoon figuring out what should happen when you let go halfway off the canvas.

[Visit my portfolio](https://tangwaikit.vercel.app/) · [Connect on LinkedIn](https://www.linkedin.com/in/wai-kit-tang-6873b4315/)

<img width="100%" src="./art/stops.png" alt="Line 333 stops at Wat2Wear, IBetter and Portfolio OS.">

**Pick a stop** to see how I solved a problem in the code.

<details>
<summary><strong>01 &nbsp; Where does the shirt land?</strong> &nbsp; · &nbsp; React Native, Expo, Reanimated</summary>

In **Wat2Wear**, you can drag, rotate and resize clothes to plan an outfit. A shirt that fit a second ago can end up outside the canvas after a rotation.

I let the gesture finish, then calculate the shirt’s new bounds and slide it back just far enough to keep it in view. Behind the editor, a Python service removes photo backgrounds and a NestJS API stores garment details in PostgreSQL.

[Explore the mobile app](https://github.com/TWK333/Wat2Wear_Mobile) · [Follow a photo through the API](https://github.com/TWK333/Wat2Wear_Backend)

</details>

<details>
<summary><strong>02 &nbsp; Where did that one sen go?</strong> &nbsp; · &nbsp; TypeScript, Next.js, Prisma</summary>

**IBetter** turns a photo or a message into an editable invoice. The part I care about most is the tiny number at the bottom. A one-sen difference between the preview and the saved invoice is enough to lose someone’s trust.

I use decimal arithmetic for discounts and Malaysian sales and service tax, round each line to the nearest sen, then recalculate on the server when the invoice is saved.

[Explore IBetter](https://github.com/TWK333/IBetter)

</details>

<details>
<summary><strong>03 &nbsp; Can I redesign my site without rewriting it?</strong> &nbsp; · &nbsp; Next.js, Three.js, MongoDB</summary>

I wanted to try wildly different layouts without maintaining three copies of every project. **Portfolio OS** gives all three designs the same content from MongoDB.

I can switch designs, preview the result at phone and desktop widths, and publish from my own editor without a redeploy. That leaves more time to play with the skyline.

[Visit the site](https://tangwaikit.vercel.app/) · [Explore the source](https://github.com/TWK333/portfolio)

</details>

### Beyond the three stops

I also build **React** and **Vue 3** dashboards with **ECharts**. I like making a filtered view shareable down to the last dropdown, so the next person can open a link and see exactly what I saw.

On the other side of the request, I write **Go** services with **Gin**, query **MySQL** and **BigQuery**, and use **Redis** for coordination. One of my favourite backend problems is deciding what happens when two people try to edit the same order at once.
