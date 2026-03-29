document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('prediction-form');
    const submitBtn = form.querySelector('.primary-btn');
    const btnText = submitBtn.querySelector('span');
    const btnLoader = document.getElementById('btn-loader');
    const resultContainer = document.getElementById('result-container');
    const predictedAmount = document.getElementById('predicted-amount');
    const errorContainer = document.getElementById('error-container');
    const errorMessage = document.getElementById('error-message');
    const themeToggle = document.getElementById('theme-toggle');
    const downloadBtn = document.getElementById('download-btn');
    
    const insightsSection = document.getElementById('insights-section');
    const insightsList = document.getElementById('insights-list');
    const recommendationsList = document.getElementById('recommendations-list');

    // Theme toggle
    themeToggle.addEventListener('click', () => {
        document.body.classList.toggle('light-mode');
        themeToggle.textContent = document.body.classList.contains('light-mode') ? '🌙' : '☀️';
    });

    // Download Report
    downloadBtn.addEventListener('click', () => {
        window.print();
    });

    const formatCurrency = (number) => {
        return new Intl.NumberFormat('en-US', {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2
        }).format(number);
    };

    const animateValue = (obj, start, end, duration) => {
        let startTimestamp = null;
        let startVal = parseFloat(obj.innerHTML.replace(/[^\d.-]/g, '')) || 0;
        if(startVal === end) return; // do not reanimate if same
        
        const step = (timestamp) => {
            if (!startTimestamp) startTimestamp = timestamp;
            const progress = Math.min((timestamp - startTimestamp) / duration, 1);
            const easeProgress = 1 - Math.pow(1 - progress, 3);
            const currentVal = startVal + (easeProgress * (end - startVal));
            obj.innerHTML = formatCurrency(currentVal);
            if (progress < 1) {
                window.requestAnimationFrame(step);
            } else {
                obj.innerHTML = formatCurrency(end); 
            }
        };
        window.requestAnimationFrame(step);
    };

    const runPrediction = async () => {
        const formData = new FormData(form);
        const data = {
            age: parseFloat(formData.get('age')),
            gender: formData.get('gender'),
            bmi: parseFloat(formData.get('bmi')),
            bloodpressure: parseFloat(formData.get('bloodpressure')),
            diabetic: formData.get('diabetic'),
            children: parseInt(formData.get('children')),
            smoker: formData.get('smoker'),
            region: formData.get('region')
        };
        
        for (const [key, value] of Object.entries(data)) {
            if (value === '' || Number.isNaN(value) && typeof value !== 'string') return;
        }

        errorContainer.classList.add('hidden');
        submitBtn.disabled = true;
        btnText.style.display = 'none';
        btnLoader.style.display = 'block';

        try {
            const response = await fetch('http://localhost:5000/predict', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });

            const result = await response.json();

            if (response.ok) {
                resultContainer.classList.remove('hidden');
                
                insightsList.innerHTML = '';
                recommendationsList.innerHTML = '';
                
                if ((result.insights && result.insights.length > 0) || (result.recommendations && result.recommendations.length > 0)) {
                    insightsSection.style.display = 'block';
                    result.insights.forEach(insight => {
                        const li = document.createElement('li');
                        li.textContent = insight;
                        insightsList.appendChild(li);
                    });
                    result.recommendations.forEach(rec => {
                        const li = document.createElement('li');
                        li.textContent = rec;
                        recommendationsList.appendChild(li);
                    });
                } else {
                    insightsSection.style.display = 'none';
                }

                // If element carries 0.00, start from 0, otherwise start from current displayed 
                animateValue(predictedAmount, 0, result.prediction, 1200);
            } else {
                throw new Error(result.error || 'Failed to get prediction');
            }
        } catch (error) {
            console.error('Error:', error);
            errorMessage.textContent = error.message || 'Unable to connect to service.';
            errorContainer.classList.remove('hidden');
        } finally {
            submitBtn.disabled = false;
            btnText.style.display = 'block';
            btnLoader.style.display = 'none';
        }
    };

    form.addEventListener('submit', (e) => {
        e.preventDefault();
        runPrediction();
    });

    const inputs = document.querySelectorAll('input, select');
    inputs.forEach(input => {
        input.addEventListener('focus', () => {
            input.parentElement.style.transform = 'translateY(-2px)';
            input.parentElement.style.transition = 'transform 0.3s ease';
        });
        input.addEventListener('blur', () => {
            input.parentElement.style.transform = 'translateY(0)';
        });
        
        input.addEventListener('change', () => {
            if(form.checkValidity()) {
                runPrediction();
            }
        });
    });
});
