function openModal(id) {
    document.getElementById(id).showModal();
}

function closeModal(id) {
    document.getElementById(id).close();
}

function openEditAssetModal(btn) {
    document.getElementById('editAssetForm').action = btn.dataset.url;
    document.getElementById('edit_asset_name').value = btn.dataset.name;
    document.getElementById('edit_asset_ticker').value = btn.dataset.ticker;
    document.getElementById('edit_asset_quantity').value = btn.dataset.quantity.replace(',', '.');
    document.getElementById('edit_asset_price').value = btn.dataset.price.replace(',', '.');
    document.getElementById('edit_asset_currency').value = btn.dataset.currency;

    const deleteForm = document.getElementById('deleteAssetForm');
    deleteForm.action = btn.dataset.deleteUrl;
    deleteForm.onsubmit = function () {
        return confirm('Delete ' + btn.dataset.name + '?');
    };

    openModal('editAssetModal');
}

document.addEventListener('DOMContentLoaded', function () {
    const modalToOpen = document.querySelector('dialog[data-auto-open="true"]');
    if (modalToOpen) {
        modalToOpen.showModal();
    }
});


function attachTickerAutocomplete(input, datalist) {

    if(!input || !datalist) {
        return;
    }

    let timeout;

    input.addEventListener('input', function () {
        clearTimeout(timeout);
        const q = this.value.trim();
        if (q.length < 2){
            datalist.innerHTML = '';
            return;
        }

        timeout = setTimeout(async () => {
            try {
                const res = await fetch(`/search-tickers/?q=${encodeURIComponent(q)}`);
                if (!res.ok) return;

                const data = await res.json();
                datalist.innerHTML = '';

                (data.results || []).forEach(item => {
                    const option = document.createElement('option');
                    option.value = item.symbol;
                    option.textContent = item.exchange ? `${item.name} (${item.exchange})` : item.name;
                    datalist.appendChild(option);
                });


            } catch (err) {

            }

        }, 300);

    });

}

const tickerDatalist = document.getElementById('ticker-suggestions');
attachTickerAutocomplete(document.getElementById('id_ticker'), tickerDatalist);
attachTickerAutocomplete(document.getElementById('edit_asset_ticker'), tickerDatalist);


function attachCurrencyAutofill(tickerInput, currencyInput, nameInput, priceInput){
    if (!tickerInput || !currencyInput || !nameInput || !priceInput){
        return;
    }

    let lastFetchedTicker = '';

    async function fetchCurrency() {

        const ticker = tickerInput.value.trim().toUpperCase();
        if (!ticker || ticker === lastFetchedTicker) {
            return;
        }

        lastFetchedTicker = ticker;

        try {
            const res = await fetch(`/ticker-info/?ticker=${encodeURIComponent(ticker)}`)
            if (!res.ok) return;

            const data = await res.json();
            if (tickerInput.value.trim().toUpperCase() === ticker && data.currency) {
                currencyInput.value = data.currency;
                nameInput.value = data.name;
                priceInput.value = data.price;
            }

        } catch (err) {

        }
    }

    tickerInput.addEventListener('change', fetchCurrency);
    tickerInput.addEventListener('blur', fetchCurrency);

}

attachCurrencyAutofill(
    document.getElementById('id_ticker'),
    document.getElementById('id_currency'),
    document.getElementById('id_name'),
    document.getElementById('id_price'),
);

attachCurrencyAutofill(
    document.getElementById('edit_asset_ticker'),
    document.getElementById('edit_asset_currency'),
    document.getElementById('edit_asset_name'),
    document.getElementById('edit_asset_price'),
);
