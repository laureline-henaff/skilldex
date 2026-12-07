{{-- Champ qui filtre les lignes du tableau pendant la frappe --}}
<label class="search">
  @include('partials.icone', ['nom' => 'recherche'])
  <input class="input" type="search" placeholder="{{ $placeholder }}" data-filtre="{{ $cible }}" aria-label="{{ $placeholder }}">
</label>

@push('scripts')
<script>
  document.querySelectorAll('[data-filtre]').forEach(function (champ) {
    champ.addEventListener('input', function () {
      var texte = champ.value.toLowerCase();
      document.querySelectorAll(champ.dataset.filtre + ' tbody tr').forEach(function (ligne) {
        ligne.hidden = ligne.textContent.toLowerCase().indexOf(texte) === -1;
      });
    });
  });
</script>
@endpush
