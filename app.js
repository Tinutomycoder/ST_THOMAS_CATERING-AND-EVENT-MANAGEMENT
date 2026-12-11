const form = document.querySelector("#booking-form");
const guestCount = document.querySelector("#guest-count");
const estimatePrice = document.querySelector("#estimate-price");
const estimatePackage = document.querySelector("#estimate-package");
const estimateGuests = document.querySelector("#estimate-guests");
const eventType = document.querySelector("#event-type");
const occasionMessage = document.querySelector("#occasion-message");
const confirmation = document.querySelector("#confirmation");
const currency = new Intl.NumberFormat("en-US", { style: "currency", currency: "USD", maximumFractionDigits: 0 });

const occasionMessages = {
  Wedding: "Here’s to a beautiful beginning—and a table everyone remembers.",
  Baptism: "A meaningful day deserves a warm welcome for everyone.",
  Birthday: "Let’s make their big day feel every bit as special as they are.",
  "Other celebration": "Whatever the occasion, there’s always room at the table."
};

function updateEstimate() {
  const guests = Math.max(0, Number(guestCount.value) || 0);
  const selectedPackage = form.querySelector('input[name="package"]:checked');
  const packagePrice = Number(selectedPackage?.dataset.price) || 0;
  const extrasPrice = [...form.querySelectorAll('input[name="extras"]:checked')]
    .reduce((sum, item) => sum + Number(item.dataset.price), 0);

  estimatePrice.textContent = currency.format(guests * (packagePrice + extrasPrice));
  estimatePackage.textContent = selectedPackage?.value || "Choose a package";
  estimateGuests.textContent = `${guests} ${guests === 1 ? "guest" : "guests"}`;
}

guestCount.addEventListener("input", updateEstimate);
form.addEventListener("change", (event) => {
  if (event.target.name === "eventType") {
    occasionMessage.textContent = occasionMessages[event.target.value] || "A lovely day starts with a lovely table.";
  }
  updateEstimate();
  confirmation.hidden = true;
});

form.addEventListener("submit", (event) => {
  event.preventDefault();
  if (!form.reportValidity()) return;

  const details = new FormData(form);
  const chosenExtras = details.getAll("extras");
  const menuSummary = chosenExtras.length ? chosenExtras.join(", ") : "No optional additions";
  const date = new Date(`${details.get("date")}T00:00:00`).toLocaleDateString("en-US", {
    year: "numeric",
    month: "long",
    day: "numeric"
  });
  const guests = Number(details.get("guests"));
  const guestLabel = `${guests} ${guests === 1 ? "guest" : "guests"}`;
  const notes = details.get("notes").trim();

  confirmation.replaceChildren();
  const title = document.createElement("strong");
  title.textContent = "Your request preview is ready!";
  const summary = document.createElement("span");
  summary.textContent = `${details.get("eventType")} for ${guestLabel} on ${date}. ${details.get("package")} package with ${menuSummary}. Estimated total: ${estimatePrice.textContent}.`;
  confirmation.append(title, summary);

  if (notes) {
    const note = document.createElement("span");
    note.textContent = ` Your note: ${notes}`;
    confirmation.append(note);
  }

  const contact = document.createElement("span");
  contact.textContent = ` Contact email: ${details.get("email")}. This preview is not sent or stored; contact your catering provider to request availability.`;
  confirmation.append(contact);
  confirmation.hidden = false;
  confirmation.focus();
});

const today = new Date();
document.querySelector("#event-date").min = [
  today.getFullYear(),
  String(today.getMonth() + 1).padStart(2, "0"),
  String(today.getDate()).padStart(2, "0")
].join("-");
document.querySelector("#year").textContent = new Date().getFullYear();
updateEstimate();
