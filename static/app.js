
const sampleText = `Strong writing is easier to understand when sentences stay focused and direct. Clear structure helps readers scan information quickly, especially on websites, landing pages, and product pages. When copy becomes too dense or overly technical, people often leave before they understand the value. A readability check can help teams simplify wording, shorten long sentences, and make content more useful for a wider audience.`;

const textArea = document.getElementById("text");
const sampleBtn = document.getElementById("sampleBtn");
const clearBtn = document.getElementById("clearBtn");

if (sampleBtn && textArea) {
  sampleBtn.addEventListener("click", () => {
    textArea.value = sampleText;
    textArea.focus();
  });
}

if (clearBtn && textArea) {
  clearBtn.addEventListener("click", () => {
    textArea.value = "";
    textArea.focus();
  });
}

document.querySelectorAll("[data-copy-target]").forEach((button) => {
  button.addEventListener("click", async () => {
    const targetId = button.getAttribute("data-copy-target");
    const target = document.getElementById(targetId);
    if (!target) return;

    const value = target.innerText || target.textContent || "";
    try {
      await navigator.clipboard.writeText(value.trim());
      const original = button.textContent;
      button.textContent = "Copied";
      setTimeout(() => {
        button.textContent = original;
      }, 1200);
    } catch (error) {
      console.error("Copy failed", error);
    }
  });
});
