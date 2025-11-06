<script>
    {% if weather and weather.forecast %}
        const forecastData = {{ weather.forecast | tojson | safe }};
    {% else %}
        const forecastData = [];
    {% endif %}

    if (forecastData.length > 0) {
        const labels = forecastData.map(item => item.dt_txt);
        const temps = forecastData.map(item => item.temp);

        const ctx = document.getElementById("forecastChart").getContext("2d");
        new Chart(ctx, {
            type: "line",
            data: {
                labels: labels,
                datasets: [{
                    label: "Temperature (°C)",
                    data: temps,
                    borderWidth: 2,
                    borderColor: "blue",
                    fill: false
                }]
            }
        });
    }
</script>
