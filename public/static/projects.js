document.querySelectorAll('.project-card').forEach((card) => {
    const dialog = card.querySelector('.project-dialog');
    card.querySelector('.card-open').addEventListener('click', () => dialog.showModal());
    dialog.querySelector('.dialog-close').addEventListener('click', () => dialog.close());

    // Close on a backdrop click, but not when a text selection is dragged out of the pop-up.
    let pressedBackdrop = false;
    dialog.addEventListener('pointerdown', (event) => {
        pressedBackdrop = event.target === dialog;
    });
    dialog.addEventListener('click', (event) => {
        if (pressedBackdrop && event.target === dialog) dialog.close();
    });
});
