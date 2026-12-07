@extends('layouts.app')

@section('title', 'Compétences')

@section('content')
  <div class="page-header">
    <div>
      <span class="eyebrow">Référentiel</span>
      <h1 class="page-title">Les compétences</h1>
      <p class="page-subtitle">Toutes les compétences connues dans l'entreprise.</p>
    </div>
  </div>

  <div class="card">
    <div class="card-header">
      <h2 class="card-title">Liste des compétences <span class="count">{{ count($competences) }}</span></h2>
      @include('partials.filtre', ['cible' => '#table-competences', 'placeholder' => 'Filtrer les compétences'])
    </div>
    @if(count($competences) > 0)
      <div class="table-wrap">
        <table class="table" id="table-competences">
          <thead><tr><th>Id</th><th>Compétence</th></tr></thead>
          <tbody>
            @foreach($competences as $competence)
              <tr>
                <td><span class="code">{{ $competence->id_competence }}</span></td>
                <td>
                  <div class="person">
                    <span class="avatar">@include('partials.icone', ['nom' => 'competences'])</span>
                    <span class="person-name">{{ $competence->nom }}</span>
                  </div>
                </td>
              </tr>
            @endforeach
          </tbody>
        </table>
      </div>
    @else
      <div class="empty">
        <div class="empty-icon">@include('partials.icone', ['nom' => 'vide'])</div>
        <div class="empty-title">Aucune compétence</div>
        <div>Cherchez une compétence depuis l'accueil pour la créer.</div>
      </div>
    @endif
  </div>
@endsection
