@extends('layouts.app')

@section('title', 'Compétences - recherche')

@section('content')
  <p><a class="btn btn-ghost btn-sm" href="{{ route('hello', ['nom' => session('user_name')]) }}">@include('partials.icone', ['nom' => 'retour']) Retour à l'accueil</a></p>

  <div class="page-header">
    <div>
      <span class="eyebrow">Recherche</span>
      <h1 class="page-title">Les compétences cherchées</h1>
      <p class="page-subtitle">Nom : <strong>{{ request('nom') }}</strong></p>
    </div>
  </div>

  <div class="card">
    @if(count($competences) > 0)
      <div class="table-wrap">
        <table class="table">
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
        <div class="empty-title">Pas de résultat…</div>
        <div>Voulez-vous créer la compétence {{ request('nom') }} ?</div>
        <div class="empty-actions">
          <form method="get" action="{{ route('hello', ['nom' => session('user_name')]) }}">
            <button type="submit" class="btn btn-ghost">Non</button>
          </form>
          <form method="get" action="{{ route('competences.store') }}">
            <input type="hidden" name="nom" value="{{ request('nom') }}">
            <button type="submit" class="btn btn-primary">@include('partials.icone', ['nom' => 'plus']) Oui, la créer</button>
          </form>
        </div>
      </div>
    @endif
  </div>
@endsection
