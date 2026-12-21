# Homelab Platform

![CI](https://github.com/murthyharitej-cmd/homelab-platform/actions/workflows/ci.yml/badge.svg)

Self-hosted infrastructure on a repurposed Lenovo laptop (Intel i3-4030U, 8 GB RAM, 1 TB HDD), built to learn Linux, networking, security and DevOps.

## Architecture

Windows and Ubuntu Server dual-boot on one disk. The server runs headless and is managed over SSH through a Tailscale private network. Services run as Docker containers defined in Compose files.

## What's running

- Ubuntu Server 26.04 LTS (dual-boot with Windows, UEFI/GPT)
- Docker Engine + Docker Compose
- Tailscale for private remote access, with no open router ports
- Uptime Kuma for monitoring
- Habit tracker API (FastAPI + PostgreSQL) with unit tests and CI

## Security

- SSH key-only login (ed25519), password authentication disabled
- UFW firewall: deny incoming by default, allow SSH and Tailscale only
- Fail2ban protecting sshd
- Docker ports bound to the Tailscale IP, because Docker bypasses UFW
- GitHub deploy key limited to this one repository

## Roadmap

- [x] Dual-boot install, SSH, Tailscale, Docker
- [x] Firewall, Fail2ban, key-only SSH
- [x] Uptime Kuma
- [x] Habit tracker app (API, database, tests)
- [X] CI/CD with GitHub Actions
- [ ] Reverse proxy with HTTPS
- [ ] Jellyfin and Immich
- [ ] Prometheus and Grafana
- [ ] Backups with restic
- [ ] Ansible playbook to rebuild the server

## Lessons learned

See [docs/lab-journal.md](docs/lab-journal.md).
