// Sidebar Toggle Functionality
function toggleSidebar() {
    const sidebar = document.querySelector('.sidebar');
    const toggleBtn = document.querySelector('.sidebar-toggle');
    const toggleIcon = document.querySelector('.toggle-icon');
    
    sidebar.classList.toggle('collapsed');
    
    // Update toggle icon
    if (sidebar.classList.contains('collapsed')) {
        toggleIcon.innerHTML = '›';
    } else {
        toggleIcon.innerHTML = '‹';
    }
}

// Add Form Functions
function showAddForm(type) {
    alert(`Opening add form for: ${type.replace('-', ' ')}`);
    // In a real application, this would open a modal or navigate to an add form
}

// File Input Handler
function handleFileSelect(event) {
    const fileInput = event.target;
    const fileName = document.querySelector('.file-name');
    
    if (fileInput.files && fileInput.files[0]) {
        fileName.textContent = fileInput.files[0].name;
        
        // Show file preview for images
        if (fileInput.files[0].type.startsWith('image/')) {
            const reader = new FileReader();
            reader.onload = function(e) {
                // Could add image preview functionality here
                console.log('Image loaded:', e.target.result);
            };
            reader.readAsDataURL(fileInput.files[0]);
        }
    } else {
        fileName.textContent = 'No file chosen';
    }
}

// Saved Notification Functions
function showSavedNotification() {
    const notification = document.getElementById('savedNotification');
    notification.classList.remove('hidden');
    
    // Auto-hide after 3 seconds
    setTimeout(() => {
        closeSavedNotification();
    }, 3000);
}

function closeSavedNotification() {
    const notification = document.getElementById('savedNotification');
    notification.classList.add('hidden');
}

// Form Actions
function saveUser(event) {
    event.preventDefault();
    
    // Get form data
    const formData = new FormData(event.target);
    const userData = {};
    
    for (let [key, value] of formData.entries()) {
        userData[key] = value;
    }
    
    console.log('Saving user data:', userData);
    
    // Show loading state
    const saveBtn = event.target.querySelector('.btn-primary');
    const originalText = saveBtn.textContent;
    saveBtn.textContent = 'Saving...';
    saveBtn.disabled = true;
    
    // Simulate API call
    setTimeout(() => {
        // Reset button
        saveBtn.textContent = originalText;
        saveBtn.disabled = false;
        
        // Show success message
        alert('User data saved successfully!');
        
        // Clear form dirty flag
        window.formDirty = false;
    }, 1000);
}

function saveAndContinue() {
    // Save the form and stay on the same page
    const form = document.querySelector('.admin-form');
    saveUser({ preventDefault: () => {}, target: form });
    
    setTimeout(() => {
        alert('User saved! You can continue editing.');
    }, 1100);
}

function saveAndAddAnother() {
    // Save the form and redirect to add new user
    const form = document.querySelector('.admin-form');
    saveUser({ preventDefault: () => {}, target: form });
    
    setTimeout(() => {
        if (confirm('User saved! Do you want to add another user?')) {
            // Clear the form for new user
            form.reset();
            document.getElementById('email').value = '';
            document.getElementById('first_name').value = '';
            document.getElementById('last_name').value = '';
            document.getElementById('address').value = '';
            document.querySelector('.file-name').textContent = 'No file chosen';
        }
    }, 1100);
}

function deleteUser() {
    if (confirm('Are you sure you want to delete this user? This action cannot be undone.')) {
        alert('User deletion functionality would be implemented here.');
        // In a real application, this would make an API call to delete the user
    }
}

function cancel() {
    if (window.formDirty && !confirm('Are you sure you want to cancel? Any unsaved changes will be lost.')) {
        return;
    }
    
    // In a real application, this would navigate back to the user list
    alert('Cancelling changes...');
    window.history.back();
}

// Other Functions
function showHistory() {
    alert('Opening user history...');
    // In a real application, this would show the user's change history
}

function changePassword() {
    alert('Opening password change form...');
    // In a real application, this would open a password change modal or form
}

function managePersonalInfo() {
    alert('Opening personal info management...');
    // In a real application, this would open additional personal info options
}

// Form Validation
function validateForm() {
    const email = document.getElementById('email').value;
    const firstName = document.getElementById('first_name').value;
    const lastName = document.getElementById('last_name').value;
    
    if (!email || !firstName || !lastName) {
        alert('Please fill in all required fields.');
        return false;
    }
    
    // Email validation
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(email)) {
        alert('Please enter a valid email address.');
        return false;
    }
    
    return true;
}

// Auto-save functionality
let autoSaveInterval;

function startAutoSave() {
    autoSaveInterval = setInterval(() => {
        const formData = new FormData(document.querySelector('.admin-form'));
        const userData = {};
        
        for (let [key, value] of formData.entries()) {
            userData[key] = value;
        }
        
        // Save to localStorage as backup
        localStorage.setItem('userFormData', JSON.stringify(userData));
        console.log('Auto-saved form data');
    }, 30000); // Auto-save every 30 seconds
}

function stopAutoSave() {
    if (autoSaveInterval) {
        clearInterval(autoSaveInterval);
    }
}

// Load saved data on page load
function loadSavedData() {
    const savedData = localStorage.getItem('userFormData');
    if (savedData) {
        try {
            const userData = JSON.parse(savedData);
            
            // Populate form fields with saved data
            for (let [key, value] of Object.entries(userData)) {
                const field = document.getElementById(key);
                if (field && field.type !== 'file') {
                    field.value = value;
                }
            }
            
            console.log('Loaded saved form data');
        } catch (error) {
            console.error('Error loading saved data:', error);
        }
    }
}

// Keyboard shortcuts
function handleKeyboardShortcuts(event) {
    // Ctrl+S to save
    if (event.ctrlKey && event.key === 's') {
        event.preventDefault();
        document.querySelector('.admin-form').dispatchEvent(new Event('submit'));
    }
    
    // Ctrl+Z to undo (basic implementation)
    if (event.ctrlKey && event.key === 'z') {
        event.preventDefault();
        loadSavedData();
    }
    
    // Escape to cancel
    if (event.key === 'Escape') {
        cancel();
    }
}

// Initialize page
document.addEventListener('DOMContentLoaded', function() {
    // Load any saved form data
    loadSavedData();
    
    // Start auto-save
    startAutoSave();
    
    // Add event listeners
    document.addEventListener('keydown', handleKeyboardShortcuts);
    
    // Add form change listeners for unsaved changes warning
    const formInputs = document.querySelectorAll('.admin-form input, .admin-form select, .admin-form textarea');
    formInputs.forEach(input => {
        input.addEventListener('change', () => {
            // Mark form as dirty
            window.formDirty = true;
        });
    });
    
    // Warn before leaving with unsaved changes
    window.addEventListener('beforeunload', (event) => {
        if (window.formDirty) {
            event.preventDefault();
            event.returnValue = '';
        }
    });
    
    // Initially hide the saved notification
    document.getElementById('savedNotification').classList.add('hidden');
    
    console.log('Django Admin Interface initialized');
});

// Cleanup on page unload
window.addEventListener('beforeunload', () => {
    stopAutoSave();
});

// Responsive sidebar handling
function handleResize() {
    const sidebar = document.querySelector('.sidebar');
    const toggleBtn = document.querySelector('.sidebar-toggle');
    
    if (window.innerWidth <= 768) {
        // Mobile view - hide toggle button
        toggleBtn.style.display = 'none';
        sidebar.classList.remove('collapsed');
    } else {
        // Desktop view - show toggle button
        toggleBtn.style.display = 'block';
    }
}

window.addEventListener('resize', handleResize);
window.addEventListener('load', handleResize);

// Utility function for API calls (mock implementation)
async function apiCall(endpoint, method = 'GET', data = null) {
    try {
        const config = {
            method: method,
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCsrfToken() // Add CSRF token for Django
            }
        };
        
        if (data) {
            config.body = JSON.stringify(data);
        }
        
        const response = await fetch(endpoint, config);
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        return await response.json();
    } catch (error) {
        console.error('API call failed:', error);
        throw error;
    }
}

// Get CSRF token for Django (if available)
function getCsrfToken() {
    const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]');
    return csrfToken ? csrfToken.value : '';
}