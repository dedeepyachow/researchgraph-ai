# Git Workflow

## Branches

Use this workflow:

```text
main      = stable resume-ready code
develop   = integrated development branch
feature/* = small feature branches
```

## Daily workflow

```bash
git checkout develop
git pull origin develop
git checkout -b feature/hybrid-retrieval
```

After coding:

```bash
pytest backend/tests -v
git status
git add .
git commit -m "feat(retrieval): add hybrid dense and BM25 retrieval"
git push -u origin feature/hybrid-retrieval
```

Open a pull request into `develop`.

When `develop` is stable:

```bash
git checkout main
git pull origin main
git merge develop
git push origin main
```

Create a release tag:

```bash
git tag -a v0.1.0 -m "Initial backend release"
git push origin v0.1.0
```

## Commit message examples

```text
feat(ingestion): add arxiv ingestion endpoint
feat(parser): extract text, images, tables, and equations
feat(retrieval): implement hybrid dense and BM25 search
feat(reranking): add cross-encoder reranker
fix(api): handle empty index in query endpoint
test(chunking): add section chunker tests
docs: add local setup guide
chore: add Dockerfile and environment templates
```
