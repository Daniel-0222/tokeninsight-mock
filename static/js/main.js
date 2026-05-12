// TokenInsight Mock - Main JS
document.addEventListener('DOMContentLoaded', function() {
    // Render sparklines
    document.querySelectorAll('.sparkline').forEach(function(el) {
        var values = el.getAttribute('data-values');
        var color = el.getAttribute('data-color') || '#22c55e';
        if (!values) return;

        var points = values.split(',').map(Number);
        if (points.length < 2) return;

        var canvas = document.createElement('canvas');
        canvas.width = 100;
        canvas.height = 32;
        el.appendChild(canvas);

        var ctx = canvas.getContext('2d');
        var min = Math.min.apply(null, points);
        var max = Math.max.apply(null, points);
        var range = max - min || 1;

        ctx.beginPath();
        ctx.strokeStyle = color;
        ctx.lineWidth = 1.5;
        ctx.lineJoin = 'round';

        for (var i = 0; i < points.length; i++) {
            var x = (i / (points.length - 1)) * canvas.width;
            var y = canvas.height - ((points[i] - min) / range) * (canvas.height - 4) - 2;
            if (i === 0) ctx.moveTo(x, y);
            else ctx.lineTo(x, y);
        }
        ctx.stroke();
    });

    // Render price chart on coin detail page
    var chartEl = document.getElementById('priceChart');
    if (chartEl) {
        var values = chartEl.getAttribute('data-values');
        var color = chartEl.getAttribute('data-color') || '#22c55e';
        if (values) {
            var points = values.split(',').map(Number);
            // Generate more points for smoother chart
            var extended = [];
            for (var i = 0; i < points.length - 1; i++) {
                var steps = 10;
                for (var j = 0; j < steps; j++) {
                    var t = j / steps;
                    var val = points[i] + (points[i+1] - points[i]) * t;
                    val += (Math.random() - 0.5) * (points[i] * 0.005);
                    extended.push(val);
                }
            }
            extended.push(points[points.length - 1]);

            var canvas = document.createElement('canvas');
            canvas.width = chartEl.offsetWidth || 700;
            canvas.height = 200;
            canvas.style.width = '100%';
            canvas.style.height = '100%';
            chartEl.appendChild(canvas);

            var ctx = canvas.getContext('2d');
            var min = Math.min.apply(null, extended);
            var max = Math.max.apply(null, extended);
            var range = max - min || 1;
            var padding = 10;

            // Draw gradient fill
            ctx.beginPath();
            for (var i = 0; i < extended.length; i++) {
                var x = padding + (i / (extended.length - 1)) * (canvas.width - 2 * padding);
                var y = padding + (1 - (extended[i] - min) / range) * (canvas.height - 2 * padding);
                if (i === 0) ctx.moveTo(x, y);
                else ctx.lineTo(x, y);
            }
            ctx.lineTo(canvas.width - padding, canvas.height - padding);
            ctx.lineTo(padding, canvas.height - padding);
            ctx.closePath();

            var gradient = ctx.createLinearGradient(0, 0, 0, canvas.height);
            gradient.addColorStop(0, color + '33');
            gradient.addColorStop(1, color + '05');
            ctx.fillStyle = gradient;
            ctx.fill();

            // Draw line
            ctx.beginPath();
            ctx.strokeStyle = color;
            ctx.lineWidth = 2;
            ctx.lineJoin = 'round';
            for (var i = 0; i < extended.length; i++) {
                var x = padding + (i / (extended.length - 1)) * (canvas.width - 2 * padding);
                var y = padding + (1 - (extended[i] - min) / range) * (canvas.height - 2 * padding);
                if (i === 0) ctx.moveTo(x, y);
                else ctx.lineTo(x, y);
            }
            ctx.stroke();
        }
    }

    // Timeframe buttons (visual only)
    document.querySelectorAll('.tf-btn').forEach(function(btn) {
        btn.addEventListener('click', function() {
            document.querySelectorAll('.tf-btn').forEach(function(b) { b.classList.remove('active'); });
            this.classList.add('active');
        });
    });
});
