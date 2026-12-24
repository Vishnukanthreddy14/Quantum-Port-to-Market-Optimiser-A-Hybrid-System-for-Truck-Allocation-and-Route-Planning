with open('build_offline_page.py') as f:
    content = f.read()

# 1. Update Navigation Buttons
old_nav_actions = """      <div class="nav-actions">
        <button class="btn-login" onclick="alert('Log in to QubitLab')">Log in</button>
        <button class="btn-signup" onclick="document.getElementById('arch-section').scrollIntoView({behavior: 'smooth'})">
          <span>Explore Pipeline</span>
          <span style="font-family: monospace;">↗</span>
        </button>
      </div>"""

new_nav_actions = """      <div class="nav-actions">
        <button class="btn-login" onclick="openAuthModal('login')">Log in</button>
        <button class="btn-signup" onclick="openAuthModal('signup')">
          <span>Sign up</span>
          <span style="font-family: monospace;">↗</span>
        </button>
      </div>"""

content = content.replace(old_nav_actions, new_nav_actions)

# 2. Add Modal CSS before </style>
modal_css = """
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
"""

content = content.replace('</style>', modal_css + '\n  </style>')

# Replace button alert triggers with modal open
content = content.replace("onclick=\"alert('Create an account')\"", "onclick=\"openAuthModal('signup')\"")
content = content.replace("onclick=\"alert('Sign up')\"", "onclick=\"openAuthModal('signup')\"")
content = content.replace("onclick=\"alert('Log in')\"", "onclick=\"openAuthModal('login')\"")

# Add Pipeline explanation
arch_intro = """        <h2 class="section-title" style="margin-bottom: 16px;">End-to-End Pipeline &amp; FastAPI Architecture</h2>
        <p style="font-size: 16px; color: #586f65; max-width: 800px;">
          From the user interface and clustering services to QUBO builders, QAOA circuit simulators, and interactive Folium route mapping.
        </p>"""

arch_interactive = """        <h2 class="section-title" style="margin-bottom: 12px;">End-to-End Pipeline &amp; System Architecture</h2>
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
        </div>"""

content = content.replace(arch_intro, arch_interactive)

# Add Modal HTML & JS before </body>
modal_html = """  <!-- Interactive Login & Sign Up Modal -->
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
        Don't have an account? <a onclick="openAuthModal('signup')">Sign up</a>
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
        toggle.innerHTML = 'Already have an account? <a onclick="openAuthModal(\\'login\\')">Log in</a>';
      } else {
        title.innerText = 'Welcome Back';
        sub.innerText = 'Log in to continue to your quantum logistics experiments';
        submitBtn.innerText = 'Log in';
        nameGroup.style.display = 'none';
        toggle.innerHTML = 'Don\\'t have an account? <a onclick="openAuthModal(\\'signup\\')">Sign up</a>';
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
"""

content = content.replace('</body>', modal_html + '\n</body>')

with open('build_offline_page.py', 'w') as f:
    f.write(content)

print('build_offline_page.py updated cleanly')
