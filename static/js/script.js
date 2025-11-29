document.addEventListener("DOMContentLoaded", () => {

    const registrationForm = document.getElementById('registrationForm')

    const emailInput = document.getElementById('email')
    const emailError = document.getElementById('emailError')

    const usernameInput = document.getElementById('username')
    const usernameError = document.getElementById('usernameError')

    const ageInput = document.getElementById('age')
    const ageError = document.getElementById('ageError')

    const passwordInput = document.getElementById('password')
    const passwordError = document.getElementById('passwordError')

    const aviso = document.getElementById('aviso')

    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
    const passwordRegex = /^(?=.*[0-9])(?=.*[a-z])(?=.*[A-Z])(?=.*[@#$%^&+=])(?=\S+$).{8,20}$/

    registrationForm.addEventListener('submit', event => {
        event.preventDefault()

        emailError.textContent = ''
        usernameError.textContent = ''
        ageError.textContent = ''
        passwordError.textContent = ''
        aviso.textContent = ''

        let isValid = true
        let blankCounter = 0

        if (emailInput.value.trim() === '') {
            emailError.textContent = 'Por favor, digite seu e-mail.'
            isValid = false
            blankCounter++
        } else if (!emailRegex.test(emailInput.value.trim())) {
            emailError.textContent = 'Por favor, digite um e-mail válido.'
            isValid = false
        }

        if (usernameInput.value.trim() === '') {
            usernameError.textContent = 'Por favor, digite seu nome de usuário.'
            isValid = false
            blankCounter++
        }

        if (ageInput.value.trim() === '') {
            ageError.textContent = 'Por favor, digite sua idade.'
            isValid = false
            blankCounter++
        } else {
            const ageValue = Number(ageInput.value.trim())
            if (ageValue < 18 || ageValue > 120) {
                ageError.textContent = 'Por favor, entre com uma idade entre 18 e 120 anos.'
                isValid = false
            }
        }

        if (passwordInput.value.trim() === '') {
            passwordError.textContent = 'Por favor, digite sua senha.'
            isValid = false
            blankCounter++
        } else if (!passwordRegex.test(passwordInput.value.trim())) {
            passwordError.textContent = 'Entre com uma senha forte.'
            isValid = false
        }

        if (blankCounter === 4) aviso.textContent = 'Todos os campos são obrigatórios!'

        if (isValid) registrationForm.submit()
    })
})