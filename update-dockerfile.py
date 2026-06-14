#!/usr/bin/env python3
# TL;DR - Set up Dockerfile for a bare alpine-3.24 image for linux-amd64 with only Aptible/Supercronic

from pathlib import Path

from github import Github

# Pull releases info from githib:/aptible/supercronic
releases = Github().get_repo("aptible/supercronic").get_releases()

# Find the most recent release with an asset whose arch matches and has a valid digest
my_arch: str = "linux-amd64"
asset, release = next(
    (
        (asset, release)
        for release in releases
        for asset in release.assets
        if my_arch in asset.name
        if asset.digest
    ),
    (None, None),
)

# If we have a release and an asset, write out Dockerfile using Dockerfile.in, substituting name, URL, SHA digests
if release and asset:
    Path("Dockerfile").write_text(
        Path("Dockerfile.in")
        .read_text(encoding="utf-8")
        .format(
            sc_url=asset.browser_download_url,
            sc_name=asset.name,
            sc_digest=asset.digest.removeprefix(  # pyright: ignore[reportOptionalMemberAccess]
                "sha256:"
            ),
        )
    )
    # Print version to console for tagging container
    print(release.name)
