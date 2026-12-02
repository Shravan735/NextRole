// Main JavaScript file for Career Guidance Platform

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
    
    // Branch selection in freshers page
    const branchSelect = document.getElementById('branch-select');
    if (branchSelect) {
        branchSelect.addEventListener('change', function() {
            if (this.value) {
                window.location.href = `/freshers/branch/${this.value}`;
            }
        });
    }
    
    // Skill cards animation
    const skillCards = document.querySelectorAll('.skill-card');
    skillCards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.classList.add('shadow');
        });
        card.addEventListener('mouseleave', function() {
            this.classList.remove('shadow');
        });
    });
    
    // Role cards animation
    const roleCards = document.querySelectorAll('.role-card');
    roleCards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.classList.add('shadow');
        });
        card.addEventListener('mouseleave', function() {
            this.classList.remove('shadow');
        });
    });
    
    // Smooth scrolling for anchors
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            
            const targetId = this.getAttribute('href');
            if (targetId === '#') return;
            
            const targetElement = document.querySelector(targetId);
            if (targetElement) {
                targetElement.scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });
    
    // Initialize importance meters
    const importanceMeters = document.querySelectorAll('.importance-meter');
    importanceMeters.forEach(meter => {
        const importance = parseInt(meter.dataset.importance || 0, 10);
        const fill = meter.querySelector('.importance-fill');
        if (fill) {
            fill.style.width = `${importance * 10}%`;
        }
    });
});

// Function to filter job roles by search input
function filterJobRoles() {
    const searchInput = document.getElementById('job-search');
    if (!searchInput) return;
    
    const filter = searchInput.value.toLowerCase();
    const roleCards = document.querySelectorAll('.role-card-container');
    
    roleCards.forEach(card => {
        const roleTitle = card.querySelector('.card-title').textContent.toLowerCase();
        const roleDesc = card.querySelector('.card-text').textContent.toLowerCase();
        
        if (roleTitle.includes(filter) || roleDesc.includes(filter)) {
            card.style.display = '';
        } else {
            card.style.display = 'none';
        }
    });
}

// Function to filter skills by search input
function filterSkills() {
    const searchInput = document.getElementById('skill-search');
    if (!searchInput) return;
    
    const filter = searchInput.value.toLowerCase();
    const skillCards = document.querySelectorAll('.skill-card-container');
    
    skillCards.forEach(card => {
        const skillTitle = card.querySelector('.card-title').textContent.toLowerCase();
        const skillDesc = card.querySelector('.card-text').textContent.toLowerCase();
        
        if (skillTitle.includes(filter) || skillDesc.includes(filter)) {
            card.style.display = '';
        } else {
            card.style.display = 'none';
        }
    });
}
