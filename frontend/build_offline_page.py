import base64

with open('/tmp/sphere_b64.txt') as f:
    b64_sphere = f.read().strip()

with open('/tmp/logos_b64.txt') as f:
    b64_logos = f.read().strip()

with open('/tmp/arch_b64.txt') as f:
    b64_arch = f.read().strip()

template = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Quantum Port-to-Market Optimizer — Hybrid Quantum-Classical Logistics</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

    *, *::before, *::after {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      background-color: #f6f9f4;
      color: #133f36;
      line-height: 1.5;
      -webkit-font-smoothing: antialiased;
    }

    .font-grotesk {
      font-family: 'Space Grotesk', -apple-system, sans-serif;
    }

    .container {
      max-width: 1440px;
      margin-left: auto;
      margin-right: auto;
      padding-left: clamp(20px, 5vw, 80px);
      padding-right: clamp(20px, 5vw, 80px);
    }

    /* Header & Navigation */
    header {
      background-color: #f6f9f4;
      border-bottom: 1px solid #cfdbcd;
      position: sticky;
      top: 0;
      z-index: 100;
    }
    .nav-inner {
      height: 96px;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }
    .brand-wrap {
      display: flex;
      align-items: center;
      gap: 20px;
    }
    .brand {
      display: flex;
      align-items: flex-start;
      cursor: pointer;
      user-select: none;
      text-decoration: none;
    }
    .brand-title {
      font-family: 'Space Grotesk', sans-serif;
      font-weight: 600;
      font-size: 28px;
      line-height: 1.1;
      color: #133f36;
      letter-spacing: -0.02em;
    }
    .brand-reg {
      font-size: 13px;
      color: #133f36;
      margin-left: 2px;
      margin-top: 2px;
    }
        .nav-links {
      display: flex;
      align-items: center;
      gap: 32px;
    }
    .nav-link {
      background: none;
      border: none;
      font-family: 'Inter', sans-serif;
      font-size: 14px;
      color: #586f65;
      cursor: pointer;
      padding: 8px 0;
      position: relative;
      transition: color 0.2s;
    }
    .nav-link:hover, .nav-link.active {
      color: #133f36;
      font-weight: 500;
    }
    .nav-link.active::after {
      content: '';
      position: absolute;
      bottom: 0;
      left: 0;
      width: 100%;
      height: 2px;
      background-color: #133f36;
    }
    .nav-actions {
      display: flex;
      align-items: center;
      gap: 20px;
    }
    .btn-login {
      background: none;
      border: none;
      font-family: 'Inter', sans-serif;
      font-size: 14px;
      font-weight: 500;
      color: #133f36;
      cursor: pointer;
      transition: opacity 0.2s;
    }
    .btn-login:hover {
      opacity: 0.75;
    }
    .btn-signup {
      background-color: #133f36;
      color: #ffffff;
      border: none;
      height: 50px;
      padding: 0 24px;
      border-radius: 8px;
      font-family: 'Inter', sans-serif;
      font-size: 14px;
      font-weight: 500;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 8px;
      transition: background-color 0.2s;
      text-decoration: none;
    }
    .btn-signup:hover {
      background-color: #0c2822;
    }

    /* Hero Section */
    .hero {
      padding: 44px 0 80px;
      position: relative;
    }
    .hero-grid {
      display: grid;
      grid-template-columns: 1.15fr 0.85fr;
      gap: 48px;
      align-items: center;
    }
    .eyebrow {
      font-size: 11px;
      font-weight: 600;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: #586f65;
      margin-bottom: 16px;
    }
    .hero-heading {
      font-size: clamp(38px, 4.6vw, 64px);
      font-weight: 400;
      line-height: 1.1;
      color: #133f36;
      letter-spacing: -0.03em;
      margin-bottom: 22px;
    }
    .hero-sub {
      font-size: 18px;
      color: #586f65;
      line-height: 1.55;
      max-width: 620px;
      margin-bottom: 36px;
    }
    .hero-cta-group {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 16px;
      margin-bottom: 54px;
    }
    .btn-outline {
      background: transparent;
      border: 1px solid rgba(19, 63, 54, 0.35);
      color: #133f36;
      height: 50px;
      padding: 0 26px;
      border-radius: 8px;
      font-family: 'Inter', sans-serif;
      font-size: 14px;
      font-weight: 500;
      cursor: pointer;
      transition: background-color 0.2s;
    }
    .btn-outline:hover {
      background-color: rgba(231, 239, 223, 0.6);
    }
    .tagline-meta {
      border-top: 1px solid #cfdbcd;
      padding-top: 20px;
      max-width: 580px;
    }
    .tagline-meta-flex {
      display: flex;
      align-items: center;
      gap: 40px;
      font-size: 14px;
      margin-top: 6px;
    }
    .tagline-num {
      font-family: 'Space Grotesk', sans-serif;
      color: #586f65;
      font-weight: 500;
      letter-spacing: 0.05em;
    }
    .tagline-text {
      color: #133f36;
    }

    /* Sphere & Quantum Badge */
    .sphere-container {
      position: relative;
      width: 100%;
      max-width: 520px;
      aspect-ratio: 1 / 1;
      margin: 0 auto;
      display: flex;
      align-items: center;
      justify-content: center;
    }
    .sphere-img {
      width: 100%;
      height: 100%;
      object-fit: contain;
      user-select: none;
      pointer-events: none;
      filter: drop-shadow(0 4px 20px rgba(19,63,54,0.08));
    }
    .superposition-badge {
      position: absolute;
      bottom: 24px;
      right: 12px;
      background-color: #133f36;
      color: #ffffff;
      padding: 14px 22px;
      border-radius: 12px;
      box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.2);
    }
    .superposition-label {
      font-size: 9px;
      font-weight: 600;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: #c3edb0;
      margin-bottom: 2px;
    }
    .superposition-formula {
      font-family: monospace;
      font-size: 16px;
      letter-spacing: 0.05em;
    }
    .sphere-caption {
      text-align: right;
      padding-right: 20px;
      margin-top: 10px;
      font-size: 11px;
      font-weight: 600;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: #586f65;
    }

    /* Approach strip */
    .approach-strip {
      background-color: #e7efdf;
      padding: 32px 0;
      border-top: 1px solid rgba(207, 219, 205, 0.6);
      border-bottom: 1px solid rgba(207, 219, 205, 0.6);
    }
    .strip-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 32px;
    }
    .strip-item {
      cursor: pointer;
      user-select: none;
      transition: transform 0.2s;
    }
    .strip-item:hover {
      transform: translateY(-2px);
    }
    .strip-num {
      font-size: 11px;
      font-weight: 600;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: #586f65;
      margin-bottom: 6px;
    }
    .strip-title {
      font-family: 'Space Grotesk', sans-serif;
      font-size: 20px;
      color: #133f36;
    }

    /* Problem & Core Idea Section */
    .problem-section {
      padding: 88px 0;
      border-bottom: 1px solid #cfdbcd;
    }
    .problem-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 48px;
    }
    .challenge-card {
      background-color: #eef3e9;
      border-radius: 14px;
      padding: 36px;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }
    .challenge-item {
      display: flex;
      align-items: flex-start;
      gap: 12px;
      font-size: 15px;
      color: #3b5046;
    }
    .challenge-icon {
      color: #133f36;
      font-weight: bold;
    }
    .solution-card {
      background-color: #d8edc9;
      border-radius: 14px;
      padding: 36px;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }

    /* 3 Pillars / Methodology Section */
    .approaches-section {
      padding: 96px 0;
    }
    .section-title {
      font-family: 'Space Grotesk', sans-serif;
      font-size: clamp(32px, 3.5vw, 44px);
      font-weight: 400;
      color: #133f36;
      letter-spacing: -0.02em;
      margin-top: 8px;
      margin-bottom: 48px;
    }
    .cards-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 28px;
    }
    .approach-card {
      background-color: #eef3e9;
      border-radius: 14px;
      padding: 32px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      min-height: 360px;
      transition: transform 0.25s, box-shadow 0.25s, border-color 0.25s;
      border: 1px solid transparent;
    }
    .approach-card.highlight {
      background-color: #d8edc9;
    }
    .approach-card:hover {
      transform: translateY(-4px);
      box-shadow: 0 12px 24px -10px rgba(19, 63, 54, 0.15);
      border-color: #bdcfb7;
    }
    .card-top-num {
      font-size: 13px;
      color: #586f65;
      margin-bottom: 18px;
    }
    .card-badge {
      font-size: 10px;
      font-weight: 600;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: #586f65;
      margin-bottom: 8px;
    }
    .card-heading {
      font-family: 'Space Grotesk', sans-serif;
      font-size: 27px;
      font-weight: 400;
      color: #133f36;
      line-height: 1.18;
      margin-bottom: 14px;
    }
    .card-desc {
      font-size: 14px;
      color: #586f65;
      line-height: 1.5;
    }
    .card-bottom {
      border-top: 1px solid #bdcfb7;
      padding-top: 18px;
      margin-top: 24px;
    }
    .card-btn {
      background: none;
      border: none;
      font-family: 'Inter', sans-serif;
      font-size: 14px;
      font-weight: 500;
      color: #133f36;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: space-between;
      width: 100%;
    }

    /* 6-Step Workflow Section (Dark) */
    .workflow-section {
      background-color: #133f36;
      color: #f6f9f4;
      padding: 96px 0;
    }
    .workflow-section .eyebrow {
      color: #c3edb0;
    }
    .workflow-section .section-title {
      color: #f6f9f4;
    }
    .workflow-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 36px;
      row-gap: 48px;
    }
    .workflow-step {
      cursor: pointer;
    }
    .workflow-rule {
      width: 100%;
      height: 1px;
      background-color: #4a7060;
      margin-bottom: 20px;
      transition: background-color 0.2s;
    }
    .workflow-step:hover .workflow-rule {
      background-color: #c3edb0;
    }
    .workflow-step-num {
      font-size: 11px;
      font-weight: 600;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: #c3edb0;
      margin-bottom: 8px;
    }
    .workflow-step-title {
      font-family: 'Space Grotesk', sans-serif;
      font-size: 22px;
      color: #ffffff;
      margin-bottom: 10px;
      line-height: 1.25;
    }
    .workflow-step:hover .workflow-step-title {
      color: #c3edb0;
    }
    .workflow-step-desc {
      font-size: 14px;
      color: #c8d8c8;
      line-height: 1.5;
    }

    /* Architecture Diagram Section */
    .arch-section {
      padding: 96px 0;
      background-color: #ffffff;
      border-bottom: 1px solid #cfdbcd;
    }
    .arch-img-wrap {
      border: 1px solid #cfdbcd;
      border-radius: 16px;
      padding: 24px;
      background-color: #ffffff;
      box-shadow: 0 10px 30px -10px rgba(19, 63, 54, 0.08);
      margin-top: 32px;
    }
    .arch-img {
      width: 100%;
      height: auto;
      border-radius: 8px;
      display: block;
    }

    /* Comparison / Data Tables Section */
    .glance-section {
      padding: 96px 0;
    }
    .table-responsive {
      overflow-x: auto;
      margin-bottom: 48px;
    }
    .comparison-table {
      width: 100%;
      border-collapse: collapse;
      min-width: 650px;
    }
    .comparison-table th, .comparison-table td {
      padding: 18px 16px;
      text-align: left;
      border-bottom: 1px solid #cfdbcd;
    }
    .comparison-table th {
      font-weight: 600;
      font-size: 14px;
      color: #133f36;
      background-color: rgba(231, 239, 223, 0.35);
    }
    .comparison-table td.col-head {
      color: #133f36;
      font-weight: 500;
      font-size: 15px;
    }
    .comparison-table td.col-data {
      color: #586f65;
      font-size: 14px;
    }

    /* Tech Stack Badges */
    .stack-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 20px;
      margin-top: 32px;
    }
    .stack-card {
      background-color: #eef3e9;
      border-radius: 10px;
      padding: 20px;
      border-left: 3px solid #133f36;
    }
    .stack-cat {
      font-size: 11px;
      font-weight: 600;
      color: #586f65;
      text-transform: uppercase;
      letter-spacing: 0.1em;
      margin-bottom: 6px;
    }
    .stack-tech {
      font-family: 'Space Grotesk', sans-serif;
      font-size: 18px;
      color: #133f36;
      font-weight: 500;
    }
    .stack-role {
      font-size: 13px;
      color: #586f65;
      margin-top: 4px;
    }

    /* CTA Section */
    .cta-section {
      padding: 40px 0 80px;
    }
    .cta-box {
      background-color: #d8edc9;
      border-radius: 20px;
      padding: clamp(32px, 5vw, 64px);
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 32px;
    }
    .cta-heading {
      font-family: 'Space Grotesk', sans-serif;
      font-size: clamp(30px, 3.5vw, 44px);
      font-weight: 400;
      line-height: 1.15;
      color: #133f36;
      letter-spacing: -0.02em;
    }
    .cta-actions {
      display: flex;
      flex-direction: column;
      align-items: flex-start;
      gap: 12px;
    }
    .cta-login-link {
      font-size: 13px;
      color: #133f36;
      text-decoration: none;
      cursor: pointer;
    }
    .cta-login-link:hover {
      text-decoration: underline;
    }

    /* Footer */
    footer {
      border-top: 1px solid #cfdbcd;
      padding: 64px 0 80px;
      background-color: #f6f9f4;
    }
    .footer-inner {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      flex-wrap: wrap;
      gap: 40px;
    }
    .footer-brand {
      font-family: 'Space Grotesk', sans-serif;
      font-size: 26px;
      font-weight: 600;
      color: #133f36;
      cursor: pointer;
    }
    .footer-tagline {
      font-size: 14px;
      color: #586f65;
      margin-top: 6px;
      max-width: 360px;
    }
    .footer-right {
      display: flex;
      flex-direction: column;
      align-items: flex-end;
      gap: 16px;
    }
    .footer-links {
      display: flex;
      gap: 28px;
    }
    .footer-link {
      background: none;
      border: none;
      font-size: 13px;
      color: #133f36;
      cursor: pointer;
    }
    .footer-link:hover {
      text-decoration: underline;
    }
    .footer-sub {
      font-size: 12px;
      color: #586f65;
    }

    /* Subpage / Detail View */
    .detail-view {
      display: none;
      padding: 60px 0 100px;
      min-height: calc(100vh - 96px);
    }
    .detail-header {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      flex-wrap: wrap;
      gap: 24px;
      margin-bottom: 40px;
    }
    .detail-heading {
      font-family: 'Space Grotesk', sans-serif;
      font-size: clamp(40px, 4.8vw, 64px);
      font-weight: 400;
      line-height: 1.1;
      color: #133f36;
      letter-spacing: -0.03em;
      white-space: pre-line;
      margin-bottom: 16px;
    }
    .detail-subtitle {
      font-size: 19px;
      color: #586f65;
    }
    .status-badge {
      background-color: #e7efdf;
      color: #133f36;
      font-size: 11px;
      font-weight: 600;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      padding: 10px 20px;
      border-radius: 9999px;
      border: 1px solid rgba(207, 219, 205, 0.8);
    }
    .detail-divider {
      width: 100%;
      height: 1px;
      background-color: #cfdbcd;
      margin: 40px 0;
    }
    .research-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 28px;
      margin-bottom: 64px;
    }
    .research-card {
      background-color: #eef3e9;
      border-radius: 12px;
      padding: 28px;
      min-height: 240px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      border: 1px solid transparent;
      transition: all 0.2s;
    }
    .research-card:hover {
      border-color: #bdcfb7;
      background-color: #e7efdf;
    }
    .research-card-num {
      font-size: 12px;
      color: #586f65;
      margin-bottom: 12px;
    }
    .research-card-title {
      font-family: 'Space Grotesk', sans-serif;
      font-size: 22px;
      color: #133f36;
      margin-bottom: 12px;
    }
    .research-card-desc {
      font-size: 14px;
      color: #586f65;
      line-height: 1.5;
    }
    .research-card-status {
      font-size: 10px;
      font-weight: 600;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: #133f36;
      margin-top: 20px;
    }
    .detail-pagination {
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-top: 1px solid rgba(207, 219, 205, 0.8);
      padding-top: 24px;
    }
    .detail-pagination button {
      background: none;
      border: none;
      font-size: 14px;
      font-weight: 500;
      color: #133f36;
      cursor: pointer;
    }
    .detail-pagination button:hover {
      text-decoration: underline;
    }

    /* Responsive */
    @media (max-width: 1024px) {
      .stack-grid {
        grid-template-columns: repeat(2, 1fr);
      }
    }
    @media (max-width: 900px) {
      .hero-grid, .problem-grid, .cards-grid, .workflow-grid, .strip-grid, .research-grid {
        grid-template-columns: 1fr;
      }
      .nav-links {
        display: none;
      }
      .footer-right {
        align-items: flex-start;
      }
      .footer-links {
        flex-direction: column;
        gap: 12px;
      }
      .brand-wrap {
        gap: 10px;
      }
          }
  
    /* Interactive Modal */
    .modal-backdrop {
      display: none;
      position: fixed;
      inset: 0;
      background: rgba(19, 63, 54, 0.45);
      backdrop-filter: blur(4px);
      z-index: 1000;
      align-items: center;
      justify-content: center;
      padding: 20px;
    }
    .modal-backdrop.active {
      display: flex;
    }
    .modal-card {
      background: #ffffff;
      border-radius: 16px;
      padding: 36px;
      max-width: 440px;
      width: 100%;
      box-shadow: 0 20px 40px -10px rgba(19, 63, 54, 0.25);
      border: 1px solid #cfdbcd;
      position: relative;
    }
    .modal-close {
      position: absolute;
      top: 20px;
      right: 20px;
      background: none;
      border: none;
      font-size: 20px;
      color: #586f65;
      cursor: pointer;
    }
    .modal-title {
      font-family: 'Space Grotesk', sans-serif;
      font-size: 26px;
      color: #133f36;
      margin-bottom: 8px;
    }
    .modal-sub {
      font-size: 14px;
      color: #586f65;
      margin-bottom: 24px;
    }
    .form-group {
      margin-bottom: 18px;
    }
    .form-label {
      display: block;
      font-size: 13px;
      font-weight: 500;
      color: #133f36;
      margin-bottom: 6px;
    }
    .form-input {
      width: 100%;
      height: 46px;
      padding: 0 14px;
      border: 1px solid #cfdbcd;
      border-radius: 8px;
      font-family: 'Inter', sans-serif;
      font-size: 14px;
      color: #133f36;
      outline: none;
      transition: border-color 0.2s;
    }
    .form-input:focus {
      border-color: #133f36;
    }
    .modal-btn {
      width: 100%;
      height: 48px;
      background: #133f36;
      color: #ffffff;
      border: none;
      border-radius: 8px;
      font-size: 15px;
      font-weight: 500;
      cursor: pointer;
      margin-top: 10px;
      transition: background-color 0.2s;
    }
    .modal-btn:hover {
      background: #0c2822;
    }
    .modal-toggle {
      text-align: center;
      margin-top: 16px;
      font-size: 13px;
      color: #586f65;
    }
    .modal-toggle a {
      color: #133f36;
      font-weight: 500;
      cursor: pointer;
      text-decoration: underline;
    }

    /* Pipeline Simulation Banner */
    .sim-panel {
      background: #ffffff;
      border: 1px solid #cfdbcd;
      border-radius: 14px;
      padding: 24px;
      margin-top: 24px;
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 16px;
      text-align: center;
    }
    .sim-stat-val {
      font-family: 'Space Grotesk', sans-serif;
      font-size: 26px;
      font-weight: 600;
      color: #133f36;
    }
    .sim-stat-lbl {
      font-size: 12px;
      color: #586f65;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      margin-top: 4px;
    }
    @media (max-width: 768px) {
      .sim-panel {
        grid-template-columns: repeat(2, 1fr);
      }
    }

  </style>
</head>
<body>

  <!-- Navigation -->
  <header>
    <div class="container nav-inner">
      <div class="brand" onclick="navigate('home')">
        <span class="brand-title">qubitlab</span>
        <span class="brand-reg">®</span>
      </div>

      <nav class="nav-links">
        <button class="nav-link" id="nav-existing" onclick="navigate('existing')">Existing Approach</button>
        <button class="nav-link" id="nav-quantum" onclick="navigate('quantum')">Proposed Quantum</button>
        <button class="nav-link" id="nav-hybrid" onclick="navigate('hybrid')">Hybrid System</button>
      </nav>

      <div class="nav-actions" id="userNavSection">
        <a href="login.html" class="btn-login">Log in</a>
        <a href="signup.html" class="btn-signup">
          <span>Sign up</span>
          <span style="font-family: monospace;">↗</span>
        </a>
      </div>
    </div>
  </header>

  <!-- HOME VIEW -->
  <div id="view-home">
    <!-- Hero Section -->
    <section class="hero">
      <div class="container hero-grid">
        <div>
          <p class="eyebrow">Quantum Computing Mini-Project • Logistics Optimization</p>
          <h1 class="font-grotesk hero-heading">Quantum Port-to-Market Optimizer.</h1>
          <p class="hero-sub">
            A hybrid quantum–classical system for truck allocation and route planning. Optimizing delivery from seaport warehouses to urban markets by combining K-Means clustering, QAOA quantum circuits, and Google OR-Tools.
          </p>
          
          <div class="hero-cta-group">
            <button class="btn-signup" onclick="document.getElementById('problem-section').scrollIntoView({behavior: 'smooth'})">
              <span>Read Abstract &amp; Solution</span>
              <span style="font-family: monospace;">↗</span>
            </button>
            <button class="btn-outline" onclick="document.getElementById('arch-section').scrollIntoView({behavior: 'smooth'})">
              View Architecture
            </button>
          </div>

          <div class="tagline-meta">
            <p class="eyebrow" style="margin-bottom: 4px;">Classical Foundations. Quantum Possibilities.</p>
            <div class="tagline-meta-flex">
              <span class="tagline-num">01 — 03</span>
              <span class="tagline-text">Chennai Port to City Markets • Scalable N! Routing</span>
            </div>
          </div>
        </div>

        <div>
          <div class="sphere-container">
            <img class="sphere-img" src="data:image/png;base64,__B64_SPHERE__" alt="Quantum computational sphere">
            <div class="superposition-badge">
              <p class="superposition-label">QUBO to Hamiltonian</p>
              <p class="superposition-formula">|ψ⟩ = QAOA(γ, β)|+⟩</p>
            </div>
          </div>
          <p class="sphere-caption">Qiskit Aer • Google OR-Tools Benchmark</p>
        </div>
      </div>
    </section>

    <!-- Quick Approach Strip -->
    <section class="approach-strip">
      <div class="container strip-grid">
        <div class="strip-item" onclick="navigate('existing')">
          <p class="strip-num">01 / EXISTING APPROACH</p>
          <h3 class="strip-title">Google OR-Tools &amp; Classical Limits</h3>
        </div>
        <div class="strip-item" onclick="navigate('quantum')">
          <p class="strip-num">02 / PROPOSED QUANTUM</p>
          <h3 class="strip-title">QAOA Circuit on Qiskit Aer</h3>
        </div>
        <div class="strip-item" onclick="navigate('hybrid')">
          <p class="strip-num">03 / HYBRID SYSTEM</p>
          <h3 class="strip-title">Clustering + Quantum + Repair</h3>
        </div>
      </div>
    </section>

    <!-- Problem Statement & Core Idea -->
    <section class="problem-section" id="problem-section">
      <div class="container">
        <p class="eyebrow">The Logistics Challenge</p>
        <h2 class="section-title" style="margin-bottom: 32px;">Why routing bottlenecks standard computers.</h2>

        <div class="problem-grid">
          <div class="challenge-card">
            <h3 class="font-grotesk" style="font-size: 24px; color: #133f36;">The Problem Statement</h3>
            <p style="font-size: 15px; color: #586f65;">Transporting goods from a main port or warehouse to multiple city markets is a challenging daily logistics problem:</p>
            <div class="challenge-item">
              <span class="challenge-icon">•</span>
              <span><strong>Capacity Constraints:</strong> Trucks have maximum weight limits (kg/tonnes).</span>
            </div>
            <div class="challenge-item">
              <span class="challenge-icon">•</span>
              <span><strong>Variable Market Demands:</strong> Each destination requires distinct payload volumes.</span>
            </div>
            <div class="challenge-item">
              <span class="challenge-icon">•</span>
              <span><strong>Combinatorial Explosion (N!):</strong> As delivery points increase, route options balloon into billions of permutations.</span>
            </div>
            <div class="challenge-item">
              <span class="challenge-icon">•</span>
              <span><strong>Hardware Boundaries:</strong> Classical solvers slow down on large fleets; pure quantum devices are constrained by qubit limits and noise.</span>
            </div>
          </div>

          <div class="solution-card">
            <h3 class="font-grotesk" style="font-size: 24px; color: #133f36;">Our Core Idea: The Hybrid Balance</h3>
            <p style="font-size: 15px; color: #3b5046;">Rather than forcing a massive Vehicle Routing Problem (VRP) solely into a NISQ quantum machine, we divide and conquer:</p>
            <div class="challenge-item">
              <span class="challenge-icon" style="color: #133f36;">1.</span>
              <span><strong>Classical Bundling:</strong> K-Means clusters delivery locations into realistic, capacity-compliant bundles (3 to 6 stops per vehicle).</span>
            </div>
            <div class="challenge-item">
              <span class="challenge-icon" style="color: #133f36;">2.</span>
              <span><strong>Quantum Ordering:</strong> QAOA maps binary QUBO matrices to quantum states to discover minimal travel permutations.</span>
            </div>
            <div class="challenge-item">
              <span class="challenge-icon" style="color: #133f36;">3.</span>
              <span><strong>Feasibility Verification:</strong> A repair heuristic guarantees no missed or duplicated stops, verified head-to-head with Google OR-Tools.</span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Three Approaches Section -->
    <section class="approaches-section" id="landscape-section">
      <div class="container">
        <p class="eyebrow">The Computing Landscape</p>
        <h2 class="section-title">Three approaches. One integrated solution.</h2>

        <div class="cards-grid">
          <div class="approach-card">
            <div>
              <p class="card-top-num">01</p>
              <p class="card-badge">EXISTING APPROACH</p>
              <h3 class="card-heading">Classical Routing</h3>
              <p class="card-desc">Employs Google OR-Tools (Vehicle Routing Solver) and standard heuristics. Provides a 100% accurate, industry-standard baseline for comparison.</p>
            </div>
            <div class="card-bottom">
              <button class="card-btn" onclick="navigate('existing')">
                <span>Explore existing approach</span>
                <span style="font-family: monospace;">↗</span>
              </button>
            </div>
          </div>

          <div class="approach-card highlight">
            <div>
              <p class="card-top-num">02</p>
              <p class="card-badge">PROPOSED SYSTEM</p>
              <h3 class="card-heading">Quantum QAOA</h3>
              <p class="card-desc">Formulates routing as a Quadratic Unconstrained Binary Optimization (QUBO) problem. Solves delivery sequence via QAOA circuits on Qiskit Aer.</p>
            </div>
            <div class="card-bottom">
              <button class="card-btn" onclick="navigate('quantum')">
                <span>Explore quantum system</span>
                <span style="font-family: monospace;">↗</span>
              </button>
            </div>
          </div>

          <div class="approach-card">
            <div>
              <p class="card-top-num">03</p>
              <p class="card-badge">THE BEST OF BOTH</p>
              <h3 class="card-heading">Hybrid Architecture</h3>
              <p class="card-desc">Combines classical K-Means clustering and distance matrix generation with quantum optimization and automated post-measurement route repair.</p>
            </div>
            <div class="card-bottom">
              <button class="card-btn" onclick="navigate('hybrid')">
                <span>Explore hybrid system</span>
                <span style="font-family: monospace;">↗</span>
              </button>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 6-Step Solution Methodology (Dark Section) -->
    <section class="workflow-section">
      <div class="container">
        <p class="eyebrow">Step-by-Step Methodology</p>
        <h2 class="section-title">The 6-Step Operational Workflow</h2>

        <div class="workflow-grid">
          <div class="workflow-step" onclick="navigate('existing')">
            <div class="workflow-rule"></div>
            <p class="workflow-step-num">01 / INPUT &amp; VALIDATION</p>
            <h3 class="workflow-step-title">Payload &amp; Coordinates</h3>
            <p class="workflow-step-desc">Input port GPS (e.g. Chennai Port), truck fleet capacities, and market demands. Validates aggregate volume vs total vehicle capacity.</p>
          </div>

          <div class="workflow-step" onclick="navigate('existing')">
            <div class="workflow-rule"></div>
            <p class="workflow-step-num">02 / DISTANCE MATRIX</p>
            <h3 class="workflow-step-title">Road Distance Calculation</h3>
            <p class="workflow-step-desc">Computes all-to-all road distances in kilometers using Haversine formula and OpenStreetMap spatial coordinates.</p>
          </div>

          <div class="workflow-step" onclick="navigate('hybrid')">
            <div class="workflow-rule"></div>
            <p class="workflow-step-num">03 / CLUSTERING</p>
            <h3 class="workflow-step-title">Workload Division</h3>
            <p class="workflow-step-desc">Classical K-Means clusters nearby delivery points into realistic 3 to 6 stop bundles tailored to individual truck limits.</p>
          </div>

          <div class="workflow-step" onclick="navigate('existing')">
            <div class="workflow-rule"></div>
            <p class="workflow-step-num">04 / CLASSICAL BASELINE</p>
            <h3 class="workflow-step-title">Google OR-Tools Solver</h3>
            <p class="workflow-step-desc">Solves the multi-vehicle routing problem with industrial classical tools to generate a benchmark baseline.</p>
          </div>

          <div class="workflow-step" onclick="navigate('quantum')">
            <div class="workflow-rule"></div>
            <p class="workflow-step-num">05 / QUANTUM SIMULATION</p>
            <h3 class="workflow-step-title">QUBO &amp; QAOA Circuits</h3>
            <p class="workflow-step-desc">Converts TSP stops into Ising Hamiltonian; executes parameterized QAOA circuits on Qiskit Aer to sample optimal paths.</p>
          </div>

          <div class="workflow-step" onclick="navigate('hybrid')">
            <div class="workflow-rule"></div>
            <p class="workflow-step-num">06 / CHECK &amp; BENCHMARK</p>
            <h3 class="workflow-step-title">Repair &amp; Side-by-Side Review</h3>
            <p class="workflow-step-desc">Restores any dropped markets, enforces closed loops (Port → Markets → Port), and visualizes comparative fuel and time metrics.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Architecture Section -->
    <section class="arch-section" id="arch-section">
      <div class="container">
        <p class="eyebrow">System Architecture</p>
        <h2 class="section-title" style="margin-bottom: 12px;">End-to-End Pipeline &amp; System Architecture</h2>
        <p style="font-size: 16px; color: #586f65; max-width: 820px; line-height: 1.6;">
          <strong>What is the Pipeline?</strong> The computational pipeline defines the complete journey of a delivery order: it ingests customer market GPS coordinates and truck limits, clusters deliveries via classical K-Means, compiles them into a quantum mathematical QUBO model, runs QAOA circuits on Qiskit Aer to find the shortest driving sequences, and compares the result side-by-side with Google OR-Tools.
        </p>

        <div class="sim-panel">
          <div>
            <div class="sim-stat-val">4 to 20</div>
            <div class="sim-stat-lbl">Market Stops</div>
          </div>
          <div>
            <div class="sim-stat-val">2.4x</div>
            <div class="sim-stat-lbl">Search Space Reduction</div>
          </div>
          <div>
            <div class="sim-stat-val">100%</div>
            <div class="sim-stat-lbl">Route Feasibility</div>
          </div>
          <div>
            <div class="sim-stat-val">&lt; 1.2s</div>
            <div class="sim-stat-lbl">Circuit Simulation</div>
          </div>
        </div>

        <div class="arch-img-wrap">
          <img class="arch-img" src="data:image/png;base64,__B64_ARCH__" alt="Proposed System Architecture and Workflow">
        </div>
      </div>
    </section>

    <!-- Data Requirements & Roles Section -->
    <section class="glance-section">
      <div class="container">
        <p class="eyebrow">Division of Technology</p>
        <h2 class="section-title">Classical vs. Quantum Involvement</h2>

        <div class="table-responsive">
          <table class="comparison-table">
            <thead>
              <tr>
                <th>Project Task</th>
                <th>Classical Role</th>
                <th>Quantum Role</th>
                <th>Outcome Metric</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td class="col-head">Data &amp; Coordinates</td>
                <td class="col-data">Cleans inputs &amp; computes Haversine distances</td>
                <td class="col-data">None</td>
                <td class="col-data">Valid distance matrix (km)</td>
              </tr>
              <tr>
                <td class="col-head">Workload Division</td>
                <td class="col-data">K-Means clustering into truck bundles</td>
                <td class="col-data">None</td>
                <td class="col-data">Balanced 3–6 stop sub-graphs</td>
              </tr>
              <tr>
                <td class="col-head">Problem Translation</td>
                <td class="col-data">Formulates VRP constraints into binary math (QUBO)</td>
                <td class="col-data">Maps math into Hamiltonian energy levels</td>
                <td class="col-data">Cost &amp; mixer Hamiltonians</td>
              </tr>
              <tr>
                <td class="col-head">Route Optimization</td>
                <td class="col-data">Finds baseline path via Google OR-Tools</td>
                <td class="col-data">Executes QAOA circuit on Qiskit Aer</td>
                <td class="col-data">Shortest delivery sequences</td>
              </tr>
              <tr>
                <td class="col-head">Feasibility Repair</td>
                <td class="col-data">Guarantees no skipped or duplicated markets</td>
                <td class="col-data">None</td>
                <td class="col-data">100% valid delivery fulfillment</td>
              </tr>
              <tr>
                <td class="col-head">Dashboard Display</td>
                <td class="col-data">Folium map rendering &amp; fuel cost comparison</td>
                <td class="col-data">Circuit depth &amp; gate count analytics</td>
                <td class="col-data">Actionable operations dashboard</td>
              </tr>
            </tbody>
          </table>
        </div>

        <!-- Tech Stack Cards -->
        <p class="eyebrow" style="margin-top: 48px;">Technical Implementation</p>
        <h3 class="font-grotesk" style="font-size: 28px; color: #133f36; margin-bottom: 24px;">The Proposed Technology Stack</h3>

        <div class="stack-grid">
          <div class="stack-card">
            <p class="stack-cat">User Interface</p>
            <p class="stack-tech">Streamlit &amp; Folium</p>
            <p class="stack-role">Interactive maps, sliders &amp; dual-engine dashboard</p>
          </div>
          <div class="stack-card">
            <p class="stack-cat">Backend &amp; Math</p>
            <p class="stack-tech">Python 3.11 &amp; Pandas</p>
            <p class="stack-role">NumPy, SciPy, and automated data validation</p>
          </div>
          <div class="stack-card">
            <p class="stack-cat">Classical Solver</p>
            <p class="stack-tech">Google OR-Tools</p>
            <p class="stack-role">Scikit-Learn K-Means &amp; benchmark VRP solver</p>
          </div>
          <div class="stack-card">
            <p class="stack-cat">Quantum Stack</p>
            <p class="stack-tech">Qiskit &amp; AerSimulator</p>
            <p class="stack-role">QUBO conversion, QAOA circuit synthesis &amp; simulation</p>
          </div>
        </div>

      </div>
    </section>

    <!-- CTA Box -->
    <section class="cta-section">
      <div class="container">
        <div class="cta-box">
          <div>
            <p class="eyebrow" style="margin-bottom: 12px;">Expected Application Features</p>
            <h2 class="cta-heading">Ready for fleet testing &amp;<br>operational deployment.</h2>
          </div>
          <div class="cta-actions">
            <button class="btn-signup" onclick="alert('Sample test cases with 4 to 20 stops are configured!')">
              <span>Run Benchmark Test</span>
              <span style="font-family: monospace;">↗</span>
            </button>
            <a class="cta-login-link" onclick="navigate('hybrid')">Explore the Hybrid Methodology →</a>
          </div>
        </div>
      </div>
    </section>
  </div>

  <!-- DETAIL VIEW -->
  <div id="view-detail" class="detail-view">
    <div class="container">
      <p class="eyebrow" id="detail-breadcrumb">HOME / EXISTING APPROACH</p>

      <div class="detail-header">
        <div>
          <h1 class="detail-heading" id="detail-title">Classical Baseline<br>Google OR-Tools.</h1>
          <p class="detail-subtitle" id="detail-subtitle">Vehicle Routing Problem (VRP) • The Industry Benchmark</p>
        </div>
        <div>
          <span class="status-badge" id="detail-status">BENCHMARK ACTIVE</span>
        </div>
      </div>

      <div class="detail-divider"></div>

      <div style="margin-bottom: 40px;">
        <h2 class="font-grotesk" style="font-size: 34px; font-weight: 400; color: #133f36; margin-bottom: 8px;" id="detail-sec-title">Key System Capabilities</h2>
        <p style="font-size: 16px; color: #586f65;" id="detail-sec-desc">Detailed functional attributes based on the project abstract.</p>
      </div>

      <div class="research-grid" id="detail-cards">
        <!-- Injected via JavaScript -->
      </div>

      <div class="detail-pagination">
        <button onclick="navigate('home')">← Back to home</button>
        <button id="detail-next-btn" onclick="navigate('quantum')">Next: Proposed quantum →</button>
      </div>
    </div>
  </div>

  <!-- Footer -->
  <footer>
    <div class="container footer-inner">
      <div>
        <div class="footer-brand" onclick="navigate('home')">qubitlab • Quantum Port-to-Market Optimizer</div>
        <p class="footer-tagline">
          A Hybrid Quantum–Classical System for Truck Allocation and Route Planning.
        </p>
      </div>

      <div class="footer-right">
        <div class="footer-links">
          <button class="footer-link" onclick="navigate('existing')">Existing Approach</button>
          <button class="footer-link" onclick="navigate('quantum')">Proposed Quantum</button>
          <button class="footer-link" onclick="navigate('hybrid')">Hybrid System</button>
        </div>
        <p class="footer-sub">Solving combinatorial logistics through hybrid quantum-classical algorithms.</p>
      </div>
    </div>
  </footer>

  <!-- Single-Page Logic -->
  <script>
    const subpages = {
      existing: {
        breadcrumb: 'HOME  /  EXISTING APPROACH',
        title: 'Classical Baseline\\nGoogle OR-Tools.',
        subtitle: 'Vehicle Routing Problem (VRP) • The Industry Benchmark',
        status: 'BENCHMARK READY',
        secTitle: 'Classical Optimization Modules',
        secDesc: 'Provides exact, verified vehicle routing solutions to measure quantum precision.',
        nextText: 'Next: Proposed Quantum  →',
        nextTarget: 'quantum',
        cards: [
          {
            num: '01',
            title: 'Exact Solver Formulation',
            desc: 'Utilizes Google OR-Tools routing engine with capacity constraints and time matrices for instantaneous, verified baseline solutions.',
            status: '100% ACCURATE'
          },
          {
            num: '02',
            title: 'Haversine Road Distance Matrix',
            desc: 'Pre-calculates distances between all stops, depots, and customer markets using GPS latitude and longitude coordinates.',
            status: 'PRE-PROCESSED'
          },
          {
            num: '03',
            title: 'Scalability Limitations',
            desc: 'As fleet sizes expand and customer destinations climb past dozens of stops, combinatorial explosion (N!) challenges compute resources.',
            status: 'THE BOTTLENECK'
          }
        ]
      },
      quantum: {
        breadcrumb: 'HOME  /  PROPOSED QUANTUM',
        title: 'A Quantum\\nPerspective (QAOA).',
        subtitle: 'Quantum Approximate Optimization Algorithm • Qiskit Aer',
        status: 'SIMULATOR ACTIVE',
        secTitle: 'Quantum Computing Stack',
        secDesc: 'Translating combinatorial constraints into quantum Hamiltonian energy minima.',
        nextText: 'Next: Hybrid System  →',
        nextTarget: 'hybrid',
        cards: [
          {
            num: '01',
            title: 'QUBO Mathematical Modeling',
            desc: 'Converts delivery sequence constraints into a Quadratic Unconstrained Binary Optimization (QUBO) matrix with penalty terms.',
            status: 'MATHEMATICAL MODEL'
          },
          {
            num: '02',
            title: 'QAOA Circuit Synthesis',
            desc: 'Constructs parameterized quantum circuits alternating between problem Hamiltonian and transverse mixer Hamiltonians.',
            status: 'QISKIT AER / RUNTIME'
          },
          {
            num: '03',
            title: 'Circuit Telemetry & Profiling',
            desc: 'Gathers deep diagnostic metrics including quantum circuit depth, two-qubit gate counts, and simulation speed statistics.',
            status: 'CIRCUIT TELEMETRY'
          }
        ]
      },
      hybrid: {
        breadcrumb: 'HOME  /  HYBRID SYSTEM',
        title: 'Two Paradigms.\\nOne Balanced System.',
        subtitle: 'K-Means Clustering + QAOA Optimization + Feasibility Repair',
        status: 'CORE INNOVATION',
        secTitle: 'The Hybrid Operational Pipeline',
        secDesc: 'Bridging NISQ-era quantum hardware boundaries with industrial classical heuristics.',
        nextText: 'Explore Existing Approach  →',
        nextTarget: 'existing',
        cards: [
          {
            num: '01',
            title: 'Classical Workload Clustering',
            desc: 'K-Means partitions destination markets into 3-to-6 stop clusters to conform to truck weight limits and qubit constraints.',
            status: 'CAPACITY BALANCED'
          },
          {
            num: '02',
            title: 'Autonomous Route Repair',
            desc: 'A feasibility decoder checks measurement bitstrings, automatically restoring missed markets or duplicate stops into valid tours.',
            status: '100% FEASIBILITY'
          },
          {
            num: '03',
            title: 'Head-to-Head Benchmarking',
            desc: 'Calculates total distance (km), fuel costs ($/km), travel time, and circuit depth on interactive Folium map displays.',
            status: 'SIDE-BY-SIDE METRICS'
          }
        ]
      }
    };

    function navigate(viewName) {
      const homeView = document.getElementById('view-home');
      const detailView = document.getElementById('view-detail');
      
      document.querySelectorAll('.nav-link').forEach(btn => btn.classList.remove('active'));

      if (viewName === 'home') {
        homeView.style.display = 'block';
        detailView.style.display = 'none';
      } else if (subpages[viewName]) {
        const data = subpages[viewName];
        homeView.style.display = 'none';
        detailView.style.display = 'block';

        document.getElementById('detail-breadcrumb').innerText = data.breadcrumb;
        document.getElementById('detail-title').innerHTML = data.title.replace('\\\\n', '<br>');
        document.getElementById('detail-subtitle').innerText = data.subtitle;
        document.getElementById('detail-status').innerText = data.status;
        document.getElementById('detail-sec-title').innerText = data.secTitle;
        document.getElementById('detail-sec-desc').innerText = data.secDesc;
        
        // Cards render
        const cardsContainer = document.getElementById('detail-cards');
        cardsContainer.innerHTML = data.cards.map(c => `
          <div class="research-card">
            <div>
              <p class="research-card-num">${c.num}</p>
              <h3 class="research-card-title">${c.title}</h3>
              <p class="research-card-desc">${c.desc}</p>
            </div>
            <p class="research-card-status">${c.status}</p>
          </div>
        `).join('');

        const nextBtn = document.getElementById('detail-next-btn');
        nextBtn.innerText = data.nextText;
        nextBtn.onclick = () => navigate(data.nextTarget);

        const activeNavBtn = document.getElementById('nav-' + viewName);
        if (activeNavBtn) activeNavBtn.classList.add('active');
      }

      window.scrollTo({ top: 0, behavior: 'smooth' });
    }
  </script>
  <!-- Interactive Login & Sign Up Modal -->
  <div id="authModal" class="modal-backdrop" onclick="if(event.target === this) closeAuthModal()">
    <div class="modal-card">
      <button class="modal-close" onclick="closeAuthModal()">&times;</button>
      <h3 class="modal-title" id="modalTitle">Welcome to QubitLab</h3>
      <p class="modal-sub" id="modalSubtitle">Log in to manage quantum routing runs</p>

      <form onsubmit="handleAuthSubmit(event)">
        <div class="form-group" id="nameGroup" style="display: none;">
          <label class="form-label">Full Name</label>
          <input type="text" class="form-input" id="fullName" placeholder="Dr. Sarah Chen">
        </div>
        <div class="form-group">
          <label class="form-label">Work / Research Email</label>
          <input type="email" class="form-input" id="authEmail" placeholder="researcher@logistics.edu" required>
        </div>
        <div class="form-group">
          <label class="form-label">Password</label>
          <input type="password" class="form-input" id="authPassword" placeholder="••••••••••••" required>
        </div>
        <button type="submit" class="modal-btn" id="modalSubmitBtn">Log in</button>
      </form>

      <div class="modal-toggle" id="modalToggleText">
        Don't have an account? <a onclick="window.location.href='signup.html'">Sign up</a>
      </div>
    </div>
  </div>

  <script>
    let currentAuthMode = 'login';
    function openAuthModal(mode) {
      currentAuthMode = mode;
      const modal = document.getElementById('authModal');
      const title = document.getElementById('modalTitle');
      const sub = document.getElementById('modalSubtitle');
      const submitBtn = document.getElementById('modalSubmitBtn');
      const toggle = document.getElementById('modalToggleText');
      const nameGroup = document.getElementById('nameGroup');

      if (mode === 'signup') {
        title.innerText = 'Create an Account';
        sub.innerText = 'Access the Quantum Port-to-Market Optimizer workspace';
        submitBtn.innerText = 'Create Account';
        nameGroup.style.display = 'block';
        toggle.innerHTML = 'Already have an account? <a onclick="openAuthModal(\'login\')">Log in</a>';
      } else {
        title.innerText = 'Welcome Back';
        sub.innerText = 'Log in to continue to your quantum logistics experiments';
        submitBtn.innerText = 'Log in';
        nameGroup.style.display = 'none';
        toggle.innerHTML = 'Don\'t have an account? <a onclick="openAuthModal(\'signup\')">Sign up</a>';
      }

      modal.classList.add('active');
    }

    function closeAuthModal() {
      document.getElementById('authModal').classList.remove('active');
    }

    function handleAuthSubmit(e) {
      e.preventDefault();
      const email = document.getElementById('authEmail').value;
      const action = currentAuthMode === 'signup' ? 'Account created' : 'Logged in';
      
      closeAuthModal();

      // Update navbar with user state
      const navActions = document.querySelector('.nav-actions');
      navActions.innerHTML = `
        <span style="font-size: 13px; color: #133f36; font-weight: 500;">✓ ${email.split('@')[0]}</span>
        <button class="btn-signup" onclick="alert('Opening Simulation Workspace...')" style="height: 42px; padding: 0 18px;">
          <span>Workspace Active</span>
          <span style="font-family: monospace;">↗</span>
        </button>
      `;
      alert(`${action} successfully! Welcome to the Quantum Port-to-Market Optimizer.`);
    }
  </script>

  <script>
    document.addEventListener('DOMContentLoaded', () => {
      const loggedUser = localStorage.getItem('qubitlab_user');
      if (loggedUser) {
        const userNav = document.getElementById('userNavSection');
        if (userNav) {
          userNav.innerHTML = `
            <span style="font-size: 13px; color: #133f36; font-weight: 500;">✓ ${loggedUser}</span>
            <button onclick="localStorage.removeItem('qubitlab_user'); location.reload();" class="btn-login" style="font-size: 12px; color: #889988;">Log out</button>
            <button class="btn-signup" onclick="alert('Simulation Workspace Ready: K-Means & QAOA simulator configured.')" style="height: 42px; padding: 0 18px;">
              <span>Workspace</span>
              <span style="font-family: monospace;">↗</span>
            </button>
          `;
        }
      }
    });
  </script>

</body>
</html>
"""

final_html = template.replace('__B64_SPHERE__', b64_sphere).replace('__B64_LOGOS__', b64_logos).replace('__B64_ARCH__', b64_arch)

with open('index.html', 'w') as f:
    f.write(final_html)

print('Updated index.html written successfully! File size:', len(final_html))
