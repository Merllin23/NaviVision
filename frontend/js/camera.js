
/* ==============================
   ELEMENTOS DE LA INTERFAZ
============================== */

const camera = document.getElementById("camera");
const cameraContainer = document.querySelector(".camera-container");
const canvas = document.getElementById("canvas");

const capturedImage = document.getElementById("capturedImage");
const capturedPreview = document.querySelector(".captured-preview");
const emptyPreview = document.querySelector(".empty-preview");

const startCameraButton = document.getElementById("startCameraButton");
const captureButton = document.getElementById("captureButton");
const retryButton = document.getElementById("retryButton");

const status = document.getElementById("status");
const statusText = status.querySelector(".status-text");

const resultContainer = document.getElementById("resultContainer");
const resultText = document.getElementById("resultText");
const speakResultButton = document.getElementById("speakResultButton");


/* ==============================
   ELEMENTOS DE NAVEGACIÓN
============================== */

/* ==============================
   SELECTORES PERSONALIZADOS
============================== */

const originPicker = document.getElementById("originPicker");
const destinationPicker = document.getElementById("destinationPicker");

const originSelectButton =
    document.getElementById("originSelectButton");

const destinationSelectButton =
    document.getElementById("destinationSelectButton");

const originSelectValue =
    document.getElementById("originSelectValue");

const destinationSelectValue =
    document.getElementById("destinationSelectValue");

const originOptions =
    document.getElementById("originOptions");

const destinationOptions =
    document.getElementById("destinationOptions");

let selectedOriginId = "";
let selectedDestinationId = "";

const generateRouteButton =
    document.getElementById("generateRouteButton");

const routeProgress = document.getElementById("routeProgress");
const routeStepValue = document.getElementById("routeStepValue");
const routeInstructionText =
    document.getElementById("routeInstructionText");

const nextInstructionButton =
    document.getElementById("nextInstructionButton");

const routeStatus = document.getElementById("routeStatus");


/* ==============================
   CONTROLES DE ACCESIBILIDAD
============================== */

const increaseTextButton =
    document.getElementById("increaseTextButton");

const decreaseTextButton =
    document.getElementById("decreaseTextButton");

const textSizeValue =
    document.getElementById("textSizeValue");


/* ==============================
   VARIABLES
============================== */

let cameraStream = null;

let activeCheckpoint = null;

let currentFontSize = 20;

const MIN_FONT_SIZE = 18;
const MAX_FONT_SIZE = 32;
const FONT_STEP = 2;


// Estado de navegación
let routeInstructions = [];
let routeCheckpoints = [];

let currentInstructionIndex = 0;

let routeActive = false;


/* ==============================
   AJUSTAR TAMAÑO DEL TEXTO
============================== */

function updateFontSize() {

    document.documentElement.style.setProperty(
        "--base-font-size",
        `${currentFontSize}px`
    );

    textSizeValue.textContent = `${currentFontSize} px`;

    decreaseTextButton.disabled =
        currentFontSize <= MIN_FONT_SIZE;

    increaseTextButton.disabled =
        currentFontSize >= MAX_FONT_SIZE;
}


increaseTextButton.addEventListener("click", () => {

    if (currentFontSize < MAX_FONT_SIZE) {

        currentFontSize += FONT_STEP;

        updateFontSize();
    }

});


decreaseTextButton.addEventListener("click", () => {

    if (currentFontSize > MIN_FONT_SIZE) {

        currentFontSize -= FONT_STEP;

        updateFontSize();
    }

});


/* ==============================
   CAMBIAR ESTADO
============================== */

function setStatus(message, speakMessage = false) {

    statusText.textContent = message;

    if (speakMessage) {
        speak(message);
    }

}


/* ==============================
   CONVERTIR TEXTO EN VOZ
============================== */

function speak(message) {

    if (!("speechSynthesis" in window)) {
        return;
    }

    window.speechSynthesis.cancel();

    const utterance = new SpeechSynthesisUtterance(message);

    utterance.lang = "es-PE";
    utterance.rate = 0.9;
    utterance.pitch = 1;

    window.speechSynthesis.speak(utterance);
}


/* ==============================
   RESULTADOS
============================== */

function clearPreviousResult() {

    resultContainer.hidden = true;

    resultText.textContent = "Esperando análisis...";
}


function showResult(message) {

    resultText.textContent = message;

    resultContainer.hidden = false;
}


function showCapturedImage(imageData) {

    capturedImage.src = imageData;

    emptyPreview.hidden = true;

    capturedPreview.classList.add("has-image");
}


function showRetryButton() {

    retryButton.hidden = false;
}


/* ==============================
   CARGAR UBICACIONES
============================== */

/* ==============================
   CARGAR UBICACIONES
============================== */

async function loadLocations() {

    try {

        routeStatus.textContent = "Cargando ubicaciones...";

        const response = await fetch("/api/navigation/locations");

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.detail || "No se pudieron cargar las ubicaciones."
            );
        }

        originOptions.innerHTML = "";
        destinationOptions.innerHTML = "";

        for (const location of data.locations) {

            createLocationOption(
                originOptions,
                location,
                "origin"
            );

            createLocationOption(
                destinationOptions,
                location,
                "destination"
            );

        }

        originSelectValue.textContent =
            "Selecciona tu ubicación";

        destinationSelectValue.textContent =
            "Selecciona un destino";

        generateRouteButton.disabled = false;

        routeStatus.textContent =
            "Selecciona tu ubicación actual y tu destino.";

    } catch (error) {

        console.error("Error al cargar ubicaciones:", error);

        originSelectValue.textContent = "Error al cargar ubicaciones";

        routeStatus.textContent =
            "No se pudieron cargar las ubicaciones. Comprueba el servidor.";

    }

}


/* ==============================
   CREAR OPCIONES PERSONALIZADAS
============================== */

function createLocationOption(container, location, type) {

    const option = document.createElement("button");

    option.type = "button";
    option.className = "custom-select-option";
    option.setAttribute("role", "option");
    option.setAttribute("aria-selected", "false");

    option.dataset.locationId = location.id;

    option.textContent = location.name;

    option.addEventListener("click", () => {
        selectLocation(type, location.id, location.name);
    });

    container.appendChild(option);
}


/* ==============================
   SELECCIONAR UBICACIÓN
============================== */

function selectLocation(type, id, name) {

    if (type === "origin") {

        selectedOriginId = id;

        originSelectValue.textContent = name;

        closeCustomSelect(originPicker);

    } else {

        selectedDestinationId = id;

        destinationSelectValue.textContent = name;

        closeCustomSelect(destinationPicker);

    }

    // Actualizar el estado visual de la opción seleccionada.

    const container =
        type === "origin" ? originOptions : destinationOptions;

    container.querySelectorAll(".custom-select-option").forEach(option => {

        const isSelected = option.textContent === name;

        option.setAttribute(
            "aria-selected",
            String(isSelected)
        );

    });

    routeStatus.textContent =
        "Ubicación seleccionada. Puedes elegir el otro punto.";

}


/* ==============================
   ABRIR Y CERRAR SELECTORES
============================== */

function toggleCustomSelect(picker) {

    const isOpen =
        picker.classList.contains("is-open");

    closeAllCustomSelects();

    if (!isOpen) {

        picker.classList.add("is-open");

        const trigger =
            picker.querySelector(".custom-select-trigger");

        const options =
            picker.querySelector(".custom-select-options");

        trigger.setAttribute("aria-expanded", "true");

        options.hidden = false;

    }

}


function closeCustomSelect(picker) {

    picker.classList.remove("is-open");

    const trigger =
        picker.querySelector(".custom-select-trigger");

    const options =
        picker.querySelector(".custom-select-options");

    trigger.setAttribute("aria-expanded", "false");

    options.hidden = true;

}


function closeAllCustomSelects() {

    closeCustomSelect(originPicker);

    closeCustomSelect(destinationPicker);

}


originSelectButton.addEventListener("click", () => {

    toggleCustomSelect(originPicker);

});


destinationSelectButton.addEventListener("click", () => {

    toggleCustomSelect(destinationPicker);

});


// Cerrar al pulsar fuera de los selectores.

document.addEventListener("click", (event) => {

    if (
        !originPicker.contains(event.target) &&
        !destinationPicker.contains(event.target)
    ) {

        closeAllCustomSelects();

    }

});


// Cerrar con Escape.

document.addEventListener("keydown", (event) => {

    if (event.key === "Escape") {

        closeAllCustomSelects();

    }

});


/* ==============================
   SOLICITAR RUTA
============================== */


generateRouteButton.addEventListener("click", async () => {

    const origin = selectedOriginId;
    const destination = selectedDestinationId;

    if (!origin || !destination) {

        routeStatus.textContent =
            "Debes seleccionar un origen y un destino.";

        speak(routeStatus.textContent);
        return;
    }

    if (origin === destination) {

        routeStatus.textContent =
            "El origen y el destino no pueden ser iguales.";

        speak(routeStatus.textContent);
        return;
    }

    generateRouteButton.disabled = true;
    nextInstructionButton.disabled = true;

    routeStatus.textContent = "Calculando recorrido...";

    try {

        const response = await fetch("/api/navigation/route", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                origin: origin,
                destination: destination
            })

        });

        const data = await response.json();

        console.log("Ruta recibida:", data);

        if (!response.ok || !data.success) {

            throw new Error(
                data.detail || data.message ||
                "No se pudo calcular la ruta."
            );
        }

        if (
            !Array.isArray(data.instructions) ||
            data.instructions.length === 0
        ) {
            throw new Error(
                "La ruta no contiene instrucciones."
            );
        }

        // Guardar instrucciones y checkpoints

        routeInstructions = data.instructions;

        routeCheckpoints = data.checkpoints || [];

        currentInstructionIndex = 0;

        activeCheckpoint = null;

        routeActive = true;

        routeProgress.hidden = false;

        routeStatus.textContent =
            "Ruta calculada correctamente.";

        generateRouteButton.disabled = false;

        // Mostrar primera instrucción

        presentCurrentInstruction();

    } catch (error) {

        console.error("Error al calcular ruta:", error);

        routeStatus.textContent = error.message;

        speak(error.message);

        generateRouteButton.disabled = false;
        nextInstructionButton.disabled = true;

        routeActive = false;
        activeCheckpoint = null;

    }

});



/* ==============================
   MOSTRAR INSTRUCCIÓN ACTUAL
============================== */

function presentCurrentInstruction() {

    if (!routeActive) {
        return;
    }

    const instruction =
        routeInstructions[currentInstructionIndex];

    if (!instruction) {

        finishRoute();

        return;
    }

    routeStepValue.textContent =
        `Paso ${currentInstructionIndex + 1} de ${routeInstructions.length}`;

    routeInstructionText.textContent =
        instruction.message;

    // Verificar si este paso necesita
    // una comprobación visual.

    const checkpoint = routeCheckpoints.find(
        item => item.route_step === instruction.step
    );

    if (checkpoint) {

        activeCheckpoint = checkpoint;

        nextInstructionButton.disabled = true;

        routeStatus.textContent =
            "Debes verificar visualmente el punto de referencia.";

        requestCheckpointVerification(checkpoint);

        return;
    }

    // Si no necesita verificación,
    // el usuario puede avanzar manualmente.

    activeCheckpoint = null;

    nextInstructionButton.disabled = false;

    routeStatus.textContent =
        "Sigue la instrucción y pulsa siguiente cuando hayas avanzado.";

    speak(instruction.message);

}


/* ==============================
   AVANZAR INSTRUCCIÓN
============================== */

function advanceRoute() {

    if (!routeActive || activeCheckpoint) {
        return;
    }

    currentInstructionIndex++;

    if (currentInstructionIndex >= routeInstructions.length) {

        finishRoute();

        return;
    }

    presentCurrentInstruction();

}


nextInstructionButton.addEventListener(
    "click",
    () => {

        if (activeCheckpoint) {

            setStatus(
                "Primero debes verificar el punto de referencia.",
                true
            );

            return;
        }

        advanceRoute();

    }
);


/* ==============================
   FINALIZAR RECORRIDO
============================== */

function finishRoute() {

    routeActive = false;

    activeCheckpoint = null;

    nextInstructionButton.disabled = true;

    routeStepValue.textContent = "Recorrido finalizado";

    routeInstructionText.textContent =
        "Has llegado a tu destino.";

    routeStatus.textContent =
        "La navegación ha finalizado.";

    showResult("Has llegado a tu destino.");

    setStatus(
        "Recorrido finalizado.",
        true
    );

}


/* ==============================
   ACTIVAR VERIFICACIÓN DE RUTA
============================== */

window.requestCheckpointVerification = function(checkpoint) {

    if (!checkpoint || !checkpoint.expected_type) {

        console.error("Punto de verificación inválido.");

        return;
    }

    activeCheckpoint = checkpoint;

    const message =
        checkpoint.description ||
        "Verifica el punto de referencia.";

    routeInstructionText.textContent = message;

    routeStatus.textContent =
        "Captura una imagen para verificar este punto.";

    if (cameraStream) {

        captureButton.disabled = false;

        setStatus(message, true);

    } else {

        setStatus(
            "Activa la cámara para verificar el punto de referencia.",
            true
        );

    }

};


/* ==============================
   ACTIVAR CÁMARA
============================== */

startCameraButton.addEventListener("click", async () => {

    setStatus("Activando cámara...");

    startCameraButton.disabled = true;

    try {

        cameraStream = await navigator.mediaDevices.getUserMedia({

            video: {
                facingMode: "environment"
            },

            audio: false

        });

        camera.srcObject = cameraStream;

        await camera.play();

        cameraContainer.classList.add("camera-active");

        setStatus(
            "Cámara activa. Puedes capturar una imagen.",
            true
        );

        captureButton.disabled = false;

    } catch (error) {

        console.error(error);

        startCameraButton.disabled = false;

        setStatus(
            "No se pudo acceder a la cámara. Comprueba los permisos.",
            true
        );

    }

});


/* ==============================
   CAPTURAR IMAGEN
============================== */

captureButton.addEventListener("click", () => {

    if (!cameraStream) {

        setStatus(
            "Primero debes activar la cámara.",
            true
        );

        return;
    }

    if (!camera.videoWidth || !camera.videoHeight) {

        setStatus(
            "La cámara todavía no está preparada.",
            true
        );

        return;
    }

    setStatus("Capturando imagen...");

    captureButton.disabled = true;

    const context = canvas.getContext("2d");

    canvas.width = camera.videoWidth;
    canvas.height = camera.videoHeight;

    context.drawImage(
        camera,
        0,
        0,
        canvas.width,
        canvas.height
    );

    const imageData = canvas.toDataURL("image/jpeg");

    showCapturedImage(imageData);

    showRetryButton();

    clearPreviousResult();

    canvas.toBlob(async (blob) => {

        if (!blob) {

            captureButton.disabled = false;

            setStatus(
                "No se pudo crear la imagen.",
                true
            );

            return;
        }

        const formData = new FormData();

        formData.append(
            "file",
            blob,
            "captura.jpg"
        );

        // Guardar el checkpoint que se está verificando.

        const checkpointToVerify = activeCheckpoint;

        const endpoint = checkpointToVerify
            ? "/api/navigation/verify"
            : "/api/analyze/image";

        if (checkpointToVerify) {

            formData.append(
                "expected_type",
                checkpointToVerify.expected_type
            );

            setStatus(
                "Verificando punto de referencia...",
                true
            );

        } else {

            setStatus(
                "Analizando imagen con inteligencia artificial...",
                true
            );

        }

        try {

            const response = await fetch(endpoint, {

                method: "POST",

                body: formData

            });

            const data = await response.json();

            console.log("Respuesta del backend:", data);

            if (!response.ok) {

                throw new Error(
                    data.detail || "No se pudo procesar la imagen."
                );
            }

            let analysisText = "";


            /* ==============================
               VERIFICACIÓN DE RUTA
            ============================== */

            if (checkpointToVerify) {

                const verification = data.verification;

                console.log(
                    "Resultado de verificación:",
                    verification
                );

                if (verification?.verified) {

                    analysisText = verification.message;

                    activeCheckpoint = null;

                    showResult(analysisText);

                    routeStatus.textContent =
                        "Referencia verificada. Continuando recorrido.";

                    setStatus(
                        "Punto de referencia verificado.",
                        true
                    );

                    /*
                     * Avanzar automáticamente
                     * después de una verificación correcta.
                     */

                    advanceRoute();

                } else {

                    analysisText =
                        verification?.message ||
                        "No se pudo confirmar el punto de referencia.";

                    // Conservar el checkpoint para reintentar.

                    activeCheckpoint = checkpointToVerify;

                    showResult(analysisText);

                    routeStatus.textContent =
                        "No se reconoció la referencia. Intenta otra captura.";

                    setStatus(
                        "No se reconoció la referencia. Intenta otra captura.",
                        true
                    );

                }

            }


            /* ==============================
               ANÁLISIS VISUAL NORMAL
            ============================== */

            else {

                const navigationResult =
                    data.analysis?.navigation;

                console.log(
                    "Resultado de navegación:",
                    navigationResult
                );

                analysisText =
                    navigationResult?.message ||
                    "No se pudo obtener una descripción de la imagen.";

                showResult(analysisText);

                setStatus("Análisis completado.");

                speak(analysisText);

            }

        } catch (error) {

            console.error(error);

            setStatus(
                error.message || "No se pudo conectar con el servidor.",
                true
            );

        } finally {

            captureButton.disabled = !cameraStream;

        }

    }, "image/jpeg");

});


/* ==============================
   REINTENTAR CAPTURA
============================== */

retryButton.addEventListener("click", () => {

    capturedImage.removeAttribute("src");

    emptyPreview.hidden = false;

    capturedPreview.classList.remove("has-image");

    clearPreviousResult();

    if (activeCheckpoint) {

        setStatus(
            activeCheckpoint.description ||
            "Vuelve a capturar el punto de referencia.",
            true
        );

    } else {

        setStatus(
            "Cámara activa. Puedes realizar una nueva captura.",
            true
        );

    }

});


/* ==============================
   REPRODUCIR RESULTADO
============================== */

speakResultButton.addEventListener("click", () => {

    const message = resultText.textContent;

    speak(message);

});


/* ==============================
   INICIALIZAR INTERFAZ
============================== */

updateFontSize();

loadLocations();
