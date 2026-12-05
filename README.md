# Seu Market Landing

puxe na integra esse projeto do website seumarket.br https://github.com/seumarketbr/seu-market-landing

This project was built with [Lovable](https://lovable.dev).

## Build with Lovable

Continue developing this project in the [Lovable editor](https://lovable.dev/projects/ce886439-8e6e-439a-8c5b-9d591b776685).

- **Ship faster**: describe what you want to build and Lovable handles the code.
- **Stay in sync**: every change made in Lovable is committed straight to this repository.
- **Full ownership**: this code is yours. Push to `main` on GitHub and your changes sync back into Lovable, ready for your next prompt.

## Development

Prefer working locally? You need Node.js and npm — [install with nvm](https://github.com/nvm-sh/nvm#installing-and-updating).

```sh
git clone <this-repository-url>
cd <repository-name>
npm i
npm run dev
```

## Blog cover images

The post generator and the manual `Atualizar Imagens dos Posts` workflow use the Pexels API. Add a repository Actions secret named `PEXELS_API_KEY` before running either workflow. The manual workflow fills only posts that do not already have a cover; new posts stop before publication if Pexels cannot provide an image.
