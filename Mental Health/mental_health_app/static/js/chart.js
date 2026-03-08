/**
 * Mental Health Assessment Application
 * Chart.js Integration
 */

// Chart.js global defaults
Chart.defaults.font.family = "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif";
Chart.defaults.color = '#858796';

// Initialize Chart when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    console.log('Mental Health Assessment App Loaded');
});

// Export data for external use
window.MentalHealthApp = {
    /**
     * Create a line chart for progress tracking
     * @param {string} canvasId - The canvas element ID
     * @param {Array} labels - Array of date labels
     * @param {Array} data - Array of score values
     * @param {Object} options - Optional chart configuration
     */
    createProgressChart: function(canvasId, labels, data, options = {}) {
        const ctx = document.getElementById(canvasId);
        if (!ctx) return null;

        const defaultOptions = {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    backgroundColor: '#4e73df',
                    titleColor: '#ffffff',
                    bodyColor: '#ffffff',
                    padding: 12,
                    cornerRadius: 8
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    max: 27,
                    grid: {
                        color: 'rgba(0, 0, 0, 0.05)'
                    },
                    ticks: {
                        stepSize: 5
                    }
                },
                x: {
                    grid: {
                        display: false
                    }
                }
            }
        };

        const mergedOptions = Object.assign({}, defaultOptions, options);

        return new Chart(ctx, {
            type: 'line',
            data: {
                labels: labels,
                datasets: [{
                    label: 'PHQ-9 Score',
                    data: data,
                    borderColor: '#4e73df',
                    backgroundColor: 'rgba(78, 115, 223, 0.1)',
                    borderWidth: 3,
                    tension: 0.4,
                    fill: true,
                    pointBackgroundColor: '#4e73df',
                    pointBorderColor: '#ffffff',
                    pointBorderWidth: 2,
                    pointRadius: 4,
                    pointHoverRadius: 6
                }]
            },
            options: mergedOptions
        });
    },

    /**
     * Create a doughnut/pie chart for severity distribution
     * @param {string} canvasId - The canvas element ID
     * @param {Object} severityData - Object with severity labels and counts
     */
    createSeverityChart: function(canvasId, severityData) {
        const ctx = document.getElementById(canvasId);
        if (!ctx) return null;

        const labels = Object.keys(severityData);
        const data = Object.values(severityData);

        const colors = {
            'Minimal': '#28a745',
            'Mild': '#17a2b8',
            'Moderate': '#ffc107',
            'Moderately Severe': '#fd7e14',
            'Severe': '#dc3545'
        };

        const backgroundColor = labels.map(label => colors[label] || '#858796');

        return new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: labels,
                datasets: [{
                    data: data,
                    backgroundColor: backgroundColor,
                    borderWidth: 0,
                    hoverOffset: 4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: {
                            padding: 20,
                            usePointStyle: true,
                            pointStyle: 'circle'
                        }
                    },
                    tooltip: {
                        backgroundColor: '#2d3748',
                        padding: 12,
                        cornerRadius: 8
                    }
                },
                cutout: '60%'
            }
        });
    },

    /**
     * Create a bar chart for score distribution
     * @param {string} canvasId - The canvas element ID
     * @param {Array} labels - Array of category labels
     * @param {Array} data - Array of values
     */
    createBarChart: function(canvasId, labels, data) {
        const ctx = document.getElementById(canvasId);
        if (!ctx) return null;

        return new Chart(ctx, {
            type: 'bar',
            data: {
                labels: labels,
                datasets: [{
                    label: 'Count',
                    data: data,
                    backgroundColor: [
                        '#28a745',
                        '#17a2b8',
                        '#ffc107',
                        '#fd7e14',
                        '#dc3545'
                    ],
                    borderWidth: 0,
                    borderRadius: 4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        display: false
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        grid: {
                            color: 'rgba(0, 0, 0, 0.05)'
                        }
                    },
                    x: {
                        grid: {
                            display: false
                        }
                    }
                }
            }
        });
    },

    /**
     * Get color for severity level
     * @param {string} severity - Severity level string
     * @returns {string} Color hex code
     */
    getSeverityColor: function(severity) {
        const colors = {
            'Minimal': '#28a745',
            'Mild': '#17a2b8',
            'Moderate': '#ffc107',
            'Moderately Severe': '#fd7e14',
            'Severe': '#dc3545'
        };
        return colors[severity] || '#858796';
    },

    /**
     * Calculate average from array
     * @param {Array} arr - Array of numbers
     * @returns {number} Average value
     */
    calculateAverage: function(arr) {
        if (!arr || arr.length === 0) return 0;
        return arr.reduce((a, b) => a + b, 0) / arr.length;
    },

    /**
     * Format date for display
     * @param {Date|string} date - Date object or string
     * @returns {string} Formatted date string
     */
    formatDate: function(date) {
        const d = new Date(date);
        return d.toLocaleDateString('en-US', {
            year: 'numeric',
            month: 'short',
            day: 'numeric'
        });
    }
};

// Export for use in other scripts
if (typeof module !== 'undefined' && module.exports) {
    module.exports = window.MentalHealthApp;
}
