	switch (t->back) {
	default: Uerror("bad return move");
	case  0: goto R999; /* nothing to undo */

		 /* CLAIM response */
;
		;
		;
		;
		
	case 5: // STATE 13
		;
		p_restor(II);
		;
		;
		goto R999;

		 /* CLAIM term */
;
		;
		
	case 7: // STATE 6
		;
		p_restor(II);
		;
		;
		goto R999;

		 /* CLAIM stable */
;
		
	case 8: // STATE 1
		goto R999;
;
		;
		;
		
	case 10: // STATE 11
		goto R999;

	case 11: // STATE 20
		;
		p_restor(II);
		;
		;
		goto R999;

		 /* CLAIM correct */
;
		
	case 12: // STATE 1
		goto R999;

	case 13: // STATE 10
		;
		p_restor(II);
		;
		;
		goto R999;

		 /* CLAIM monotone */
;
		
	case 14: // STATE 1
		goto R999;

	case 15: // STATE 10
		;
		p_restor(II);
		;
		;
		goto R999;

		 /* CLAIM sound */
;
		
	case 16: // STATE 1
		goto R999;

	case 17: // STATE 10
		;
		p_restor(II);
		;
		;
		goto R999;

		 /* PROC B6 */

	case 18: // STATE 1
		;
		((P6 *)_this)->tmp = trpt->bup.oval;
		;
		goto R999;

	case 19: // STATE 9
		;
		((P6 *)_this)->tmp = trpt->bup.ovals[2];
		now.IN[6] = trpt->bup.ovals[1];
		now.shrunk = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 3);
		goto R999;

	case 20: // STATE 9
		;
		((P6 *)_this)->tmp = trpt->bup.ovals[1];
		now.IN[6] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 2);
		goto R999;

	case 21: // STATE 14
		;
		p_restor(II);
		;
		;
		goto R999;

		 /* PROC B5 */

	case 22: // STATE 1
		;
		((P5 *)_this)->tmp = trpt->bup.oval;
		;
		goto R999;

	case 23: // STATE 9
		;
		((P5 *)_this)->tmp = trpt->bup.ovals[2];
		now.IN[5] = trpt->bup.ovals[1];
		now.shrunk = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 3);
		goto R999;

	case 24: // STATE 9
		;
		((P5 *)_this)->tmp = trpt->bup.ovals[1];
		now.IN[5] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 2);
		goto R999;

	case 25: // STATE 14
		;
		p_restor(II);
		;
		;
		goto R999;

		 /* PROC B4 */

	case 26: // STATE 1
		;
		((P4 *)_this)->tmp = trpt->bup.oval;
		;
		goto R999;

	case 27: // STATE 9
		;
		((P4 *)_this)->tmp = trpt->bup.ovals[2];
		now.IN[4] = trpt->bup.ovals[1];
		now.shrunk = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 3);
		goto R999;

	case 28: // STATE 9
		;
		((P4 *)_this)->tmp = trpt->bup.ovals[1];
		now.IN[4] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 2);
		goto R999;

	case 29: // STATE 14
		;
		p_restor(II);
		;
		;
		goto R999;

		 /* PROC B3 */

	case 30: // STATE 1
		;
		((P3 *)_this)->tmp = trpt->bup.oval;
		;
		goto R999;

	case 31: // STATE 9
		;
		((P3 *)_this)->tmp = trpt->bup.ovals[2];
		now.IN[3] = trpt->bup.ovals[1];
		now.shrunk = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 3);
		goto R999;

	case 32: // STATE 9
		;
		((P3 *)_this)->tmp = trpt->bup.ovals[1];
		now.IN[3] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 2);
		goto R999;

	case 33: // STATE 14
		;
		p_restor(II);
		;
		;
		goto R999;

		 /* PROC B2 */

	case 34: // STATE 1
		;
		((P2 *)_this)->tmp = trpt->bup.oval;
		;
		goto R999;

	case 35: // STATE 9
		;
		((P2 *)_this)->tmp = trpt->bup.ovals[2];
		now.IN[2] = trpt->bup.ovals[1];
		now.shrunk = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 3);
		goto R999;

	case 36: // STATE 9
		;
		((P2 *)_this)->tmp = trpt->bup.ovals[1];
		now.IN[2] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 2);
		goto R999;

	case 37: // STATE 14
		;
		p_restor(II);
		;
		;
		goto R999;

		 /* PROC B1 */

	case 38: // STATE 1
		;
		((P1 *)_this)->tmp = trpt->bup.oval;
		;
		goto R999;

	case 39: // STATE 9
		;
		((P1 *)_this)->tmp = trpt->bup.ovals[2];
		now.IN[1] = trpt->bup.ovals[1];
		now.shrunk = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 3);
		goto R999;

	case 40: // STATE 9
		;
		((P1 *)_this)->tmp = trpt->bup.ovals[1];
		now.IN[1] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 2);
		goto R999;

	case 41: // STATE 14
		;
		p_restor(II);
		;
		;
		goto R999;

		 /* PROC B0 */

	case 42: // STATE 1
		;
		((P0 *)_this)->tmp = trpt->bup.oval;
		;
		goto R999;

	case 43: // STATE 9
		;
		((P0 *)_this)->tmp = trpt->bup.ovals[2];
		now.IN[0] = trpt->bup.ovals[1];
		now.shrunk = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 3);
		goto R999;

	case 44: // STATE 9
		;
		((P0 *)_this)->tmp = trpt->bup.ovals[1];
		now.IN[0] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 2);
		goto R999;

	case 45: // STATE 14
		;
		p_restor(II);
		;
		;
		goto R999;
	}

