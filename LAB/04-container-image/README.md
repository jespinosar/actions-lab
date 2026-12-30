# Lab 04: Container image

Covers building an image, testing it and publishing it to GHCR.

- **Image:** a packaged app with everything it needs to run. The `Dockerfile` is
  its recipe.
- **GHCR:** GitHub Container Registry, where GitHub stores images. A new package
  starts out private.
- **Tag and digest:** a tag such as `latest` can move to another image. A digest
  (`sha256:...`) always means the same one, so the base image is pinned by digest.
- **Job permissions:** only the `publish` job gets `packages: write`, through the
  temporary `GITHUB_TOKEN`. There is no password to store.

Pull requests build and test the image. Pushes to `main` that change this lab also
publish it, as does a manual run on `main`.

The dev container has no Docker. On a machine that does, run this from the
repository root:

```bash
docker build --tag lab-04 LAB/04-container-image
docker run --rm lab-04
```

## Exercise

1. After the first publish, open the package from your profile's Packages tab.
   Find its visibility and its two tags.
2. On a branch, change the greeting in `app.py` and open a pull request. See the
   test fail, then update the test in the workflow.
3. Check that `publish` was skipped on the pull request, then merge and see it run.
4. Compare the package's tags. Which one moved, and which would you deploy?
5. Remove `USER 10001` on a branch. Which check catches it?

Question: why does the `publish` job download the image instead of building it again?
