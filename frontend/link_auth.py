with open('build_offline_page.py') as f:
    code = f.read()

# Update Nav actions to direct links
old_nav_actions = """      <div class="nav-actions">
        <button class="btn-login" onclick="openAuthModal('login')">Log in</button>
        <button class="btn-signup" onclick="openAuthModal('signup')">
          <span>Sign up</span>
          <span style="font-family: monospace;">↗</span>
        </button>
      </div>"""

new_nav_actions = """      <div class="nav-actions" id="userNavSection">
        <a href="login.html" class="btn-login">Log in</a>
        <a href="signup.html" class="btn-signup">
          <span>Sign up</span>
          <span style="font-family: monospace;">↗</span>
        </a>
      </div>"""

code = code.replace(old_nav_actions, new_nav_actions)

# Update hero & cta buttons
code = code.replace("onclick=\"openAuthModal('signup')\"", "onclick=\"window.location.href='signup.html'\"")
code = code.replace("onclick=\"openAuthModal('login')\"", "onclick=\"window.location.href='login.html'\"")
code = code.replace("onclick=\"alert('Sign up')\"", "onclick=\"window.location.href='signup.html'\"")
code = code.replace("onclick=\"alert('Log in')\"", "onclick=\"window.location.href='login.html'\"")
code = code.replace("onclick=\"alert('Create an account')\"", "onclick=\"window.location.href='signup.html'\"")

# Add persistent login check script right before </body>
login_check_script = """  <script>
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
"""

code = code.replace('</body>', login_check_script + '\n</body>')

with open('build_offline_page.py', 'w') as f:
    f.write(code)

print('Updated build_offline_page.py with direct HTML links')
