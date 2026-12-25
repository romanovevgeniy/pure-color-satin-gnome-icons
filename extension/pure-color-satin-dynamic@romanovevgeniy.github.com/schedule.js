// A fixed local-time interval, including schedules that cross midnight.
// Equal boundaries intentionally mean light all day.
export function fixedLight(now, start, end) {
    const minute = now.getHours() * 60 + now.getMinutes();
    if (start === end)
        return true;
    return start < end ? minute >= start && minute < end : minute >= start || minute < end;
}

// Approximate apparent solar altitude, using an astronomical calculation
// from UTC time and geographic coordinates. Standard sunrise/sunset occurs
// at -0.833 degrees (refraction and the apparent solar radius).
const rad = Math.PI / 180;
const wrap = (n, m) => ((n % m) + m) % m;

export function solarAltitude(now, latitude, longitude) {
    const days = now.getTime() / 86400000 - 10957.5;
    const meanLongitude = wrap(280.460 + 0.9856474 * days, 360);
    const anomaly = wrap(357.528 + 0.9856003 * days, 360) * rad;
    const ecliptic = (meanLongitude + 1.915 * Math.sin(anomaly) + 0.020 * Math.sin(2 * anomaly)) * rad;
    const obliquity = (23.439 - 0.0000004 * days) * rad;
    const rightAscension = Math.atan2(Math.cos(obliquity) * Math.sin(ecliptic), Math.cos(ecliptic));
    const declination = Math.asin(Math.sin(obliquity) * Math.sin(ecliptic));
    const sidereal = wrap(280.46061837 + 360.98564736629 * days + longitude, 360) * rad;
    const hourAngle = sidereal - rightAscension;
    const phi = latitude * rad;
    const sine = Math.sin(phi) * Math.sin(declination) +
        Math.cos(phi) * Math.cos(declination) * Math.cos(hourAngle);
    return Math.asin(Math.max(-1, Math.min(1, sine))) / rad;
}

export function solarLight(now, latitude, longitude) {
    return solarAltitude(now, latitude, longitude) >= -0.833;
}

export function desiredScheme(now, config) {
    const light = config.mode === 'solar' && config.locationSet ?
        solarLight(now, config.latitude, config.longitude) :
        fixedLight(now, config.lightMinute, config.darkMinute);
    return light ? 'default' : 'prefer-dark';
}
