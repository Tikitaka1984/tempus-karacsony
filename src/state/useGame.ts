import { useEffect, useReducer, useRef, useState } from 'react';
import type { Campaign, SaveState } from '../engine/types';
import { newGame, reduce, type Action } from '../engine/rules';
import { clearSave, loadSave, writeSave } from './persistence';

interface Store { state: SaveState; notice: string | null }

export function useGame(c: Campaign) {
  const init = useRef<Store | null>(null);
  if (!init.current) {
    const r = loadSave(c);
    init.current = r.kind === 'ok'
      ? { state: r.state, notice: null }
      : { state: newGame(c), notice: r.kind === 'reset' ? r.reason : null };
  }
  const [state, dispatchRaw] = useReducer((s: SaveState, a: Action) => reduce(c, s, a), init.current.state);
  const [notice, setNotice] = useState<string | null>(init.current.notice);
  const [saveFailed, setSaveFailed] = useState(false);

  useEffect(() => { setSaveFailed(!writeSave(state)); }, [state]);

  const dispatch = (a: Action) => {
    if (a.type === 'RESTART') clearSave();
    dispatchRaw(a);
  };
  return { state, dispatch, notice, dismissNotice: () => setNotice(null), saveFailed };
}
