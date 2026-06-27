// પેજ લોડ થાય ત્યારે રન થતો કોડ
document.addEventListener("DOMContentLoaded", function () {
    console.log("CarePlus HMS JavaScript Loaded Successfully! 🚀");

    // બધી સ્ટેટસ બેજીસ (Status Badges) સિલેક્ટ કરવી
    const statusBadges = document.querySelectorAll("table span");

    statusBadges.forEach(badge => {
        badge.addEventListener("click", function () {
            // સાદું કન્ફર્મેશન બોક્સ
            let changeStatus = confirm("શું તમે આ એપોઇન્ટમેન્ટનું સ્ટેટસ બદલવા માંગો છો?");
            if (changeStatus) {
                alert("સ્ટેટસ અપડેટ થઈ ગયું છે! (આગળ આને ડેટાબેઝ સાથે કનેક્ટ કરીશું)");
                // અહીં ભવિષ્યમાં આપણે AJAX/Fetch API નો કોડ લખી શકીએ
            }
        });
    });
});