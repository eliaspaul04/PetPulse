function openPopup(id) {
  const popup = document.getElementById(id);
  popup.classList.remove('hidden');
  
  // Target the inner content with animation classes if available
  const popupContent = popup.querySelector('div.transform') || popup.querySelector('div');
  popupContent.classList.add('scale-100');
  popupContent.classList.remove('scale-95', 'opacity-0');
}

function closePopup(id) {
  const popup = document.getElementById(id);
  const popupContent = popup.querySelector('div.transform') || popup.querySelector('div');
  
  popupContent.classList.add('scale-95', 'opacity-0');
  popupContent.classList.remove('scale-100');
  
  setTimeout(() => {
    popup.classList.add('hidden');
  }, 200);
}

// Handle registration form submission
document.getElementById('registerForm').addEventListener('submit', async function (e) {
  e.preventDefault();

  const formData = new FormData(this);
  const res = await fetch('/register', {
    method: 'POST',
    body: formData
  });

  const messageBox = document.getElementById('registerMessage');

  if (res.status === 201) {
    messageBox.textContent = "🎉 Registration successful! Redirecting...";
    messageBox.className = 'text-green-600 mt-4 text-center';
    setTimeout(() => {
      closePopup('registerPopup');
      window.location.href = '/profile';
    }, 1500);
  } else if (res.status === 409) {
    messageBox.textContent = "⚠️ User already exists. Try logging in.";
    messageBox.className = 'text-red-600 mt-4 text-center';
  } else if (res.status === 422) {
    messageBox.textContent = "🔐 Password must be at least 8 characters.";
    messageBox.className = 'text-red-600 mt-4 text-center';
  } else if (res.status === 400) {
    messageBox.textContent = "❗ All fields are required.";
    messageBox.className = 'text-red-600 mt-4 text-center';
  } else {
    messageBox.textContent = "Something went wrong. Please try again.";
    messageBox.className = 'text-red-600 mt-4 text-center';
  }
});

// Handle login form submission with a check for already logged in user
document.getElementById('loginForm').addEventListener('submit', async function (e) {
  if (typeof loggedIn !== 'undefined' && loggedIn) {
    e.preventDefault();
    return;
  }

  e.preventDefault();
  const formData = new FormData(this);
  const res = await fetch('/login', {
    method: 'POST',
    body: formData
  });

  const messageBox = document.getElementById('loginMessage');

  if (res.status === 200) {
    messageBox.textContent = "✅ Login successful! Redirecting...";
    messageBox.className = 'text-green-600 mt-4 text-center';
    setTimeout(() => {
      closePopup('signinPopup');
      window.location.href = '/profile';
    }, 1500);
  } else if (res.status === 404) {
    messageBox.textContent = "❌ Account not found. Please register first.";
    messageBox.className = 'text-red-600 mt-4 text-center';
  } else if (res.status === 401) {
    messageBox.textContent = "🔐 Incorrect password. Please try again.";
    messageBox.className = 'text-red-600 mt-4 text-center';
  } else {
    messageBox.textContent = "⚠️ Something went wrong. Please try again.";
    messageBox.className = 'text-red-600 mt-4 text-center';
  }
});

document.addEventListener('DOMContentLoaded', () => {
  const profileLink = document.getElementById('profileLink');
  const diagnosticLink = document.getElementById('diagnosticLink');
  const loginPrompt = document.getElementById('loginPrompt');
  const symptomForm = document.getElementById('symptomForm');
  const symptomError = document.getElementById('symptomError');

  // Handle Profile link click
  if (profileLink) {
    profileLink.addEventListener('click', (e) => {
      e.preventDefault();
      if (typeof loggedIn !== 'undefined' && loggedIn) {
        window.location.href = '/profile';
      } else {
        loginPrompt.textContent = "❗ Please log in to view your profile.";
        loginPrompt.classList.remove('hidden');
        setTimeout(() => {
          loginPrompt.classList.add('hidden');
        }, 2500);
      }
    });
  }

  // Handle Diagnostic (Symptom Checker) link click
  if (diagnosticLink) {
    diagnosticLink.addEventListener('click', (e) => {
      e.preventDefault();
      if (typeof loggedIn !== 'undefined' && loggedIn) {
        window.location.href = diagnosticLink.href;
      } else {
        loginPrompt.textContent = "❗ Please log in to access the diagnostic tool.";
        loginPrompt.classList.remove('hidden');
        setTimeout(() => {
          loginPrompt.classList.add('hidden');
          // Optionally reset the text back for profile link if needed:
          // loginPrompt.textContent = "❗ Please log in to view your profile.";
        }, 2500);
      }
    });
  }

  if (symptomForm) {
    symptomForm.addEventListener('submit', (e) => {
      let selectedCount = 0;

      // Check dropdown symptoms (Symptom_1 to Symptom_4)
      for (let i = 1; i <= 4; i++) {
        const symptom = document.querySelector(`select[name='Symptom_${i}']`);
        if (symptom && symptom.value && symptom.value !== "No Symptom") {
          selectedCount++;
        }
      }

      // Check binary symptoms
      const binarySymptoms = [
        'Appetite_Loss', 'Vomiting', 'Diarrhea', 'Coughing', 'Labored_Breathing',
        'Lameness', 'Skin_Lesions', 'Nasal_Discharge', 'Eye_Discharge'
      ];

      binarySymptoms.forEach(symptom => {
        const checkbox = document.querySelector(`input[name='${symptom}']:checked`);
        if (checkbox) selectedCount++;
      });

      if (selectedCount < 2) {
        e.preventDefault();
        if (symptomError) {
          symptomError.classList.remove('hidden');
        }
      } else {
        if (symptomError) {
          symptomError.classList.add('hidden');
        }
      }
    });
  }
});

// Close popups with Escape key
document.addEventListener('keydown', function (e) {
  if (e.key === 'Escape') {
    closePopup('signinPopup');
    closePopup('registerPopup');
  }
});

