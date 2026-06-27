const patients = [];
const doctors = [];
const appointments = [];
const sections = document.querySelectorAll(".section");
const navButtons = document.querySelectorAll(".nav-btn");
const searchInput = document.getElementById("searchInput");
navButtons.forEach(btn => {
btn.addEventListener("click", () => {
navButtons.forEach(b => b.classList.remove("active"));
btn.classList.add("active");
sections.forEach(sec => sec.classList.remove("active"));
document.getElementById(btn.dataset.target).classList.add("active");
});
});
document.getElementById("patientForm").addEventListener("submit", e => {
e.preventDefault();
script.js
patients.push({
name: document.getElementById("patientName").value,
age: document.getElementById("patientAge").value,
disease: document.getElementById("patientDisease").value
});
e.target.reset();
renderAll();
});
document.getElementById("doctorForm").addEventListener("submit", e => {
e.preventDefault();
doctors.push({
name: document.getElementById("doctorName").value,
specialty: document.getElementById("doctorSpecialty").value
});
e.target.reset();
renderAll();
});
document.getElementById("appointmentForm").addEventListener("submit", e => {
e.preventDefault();
appointments.push({
patient: document.getElementById("appPatient").value,
doctor: document.getElementById("appDoctor").value,
date: document.getElementById("appDate").value
});
e.target.reset();
renderAll();
});
searchInput.addEventListener("input", renderAll);
function renderAll() {
document.getElementById("patientCount").textContent = patients.length;
document.getElementById("doctorCount").textContent = doctors.length;
document.getElementById("appointmentCount").textContent = appointments.length;
const q = searchInput.value.toLowerCase();
document.getElementById("patientList").innerHTML = patients
.filter(p => `${p.name} ${p.disease}`.toLowerCase().includes(q))
.map(p => `<div class="item"><strong>${p.name}</strong><br>Age: ${p.age}<br>Disea
.join("");
document.getElementById("doctorList").innerHTML = doctors
.filter(d => `${d.name} ${d.specialty}`.toLowerCase().includes(q))
.map(d => `<div class="item"><strong>${d.name}</strong><br>Specialty: ${d.special
.join("");
document.getElementById("appointmentList").innerHTML = appointments
.filter(a => `${a.patient} ${a.doctor}`.toLowerCase().includes(q))
.map(a => `<div class="item"><strong>${a.patient}</strong> → ${a.doctor}<br>Date
.join("");
}
renderAll();