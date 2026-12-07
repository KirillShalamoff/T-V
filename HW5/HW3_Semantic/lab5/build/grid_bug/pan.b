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

	case 18: // STATE 3
		;
		((P6 *)_this)->tmp = trpt->bup.ovals[1];
		now.busy[6] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 2);
		goto R999;
;
		;
		;
		;
		
	case 21: // STATE 20
		;
		((P6 *)_this)->tmp = trpt->bup.ovals[5];
		now.busy[6] = trpt->bup.ovals[4];
		now.dirty[6] = trpt->bup.ovals[3];
		now.dirty[1] = trpt->bup.ovals[2];
		now.IN[6] = trpt->bup.ovals[1];
		now.shrunk = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 6);
		goto R999;

	case 22: // STATE 20
		;
		((P6 *)_this)->tmp = trpt->bup.ovals[4];
		now.busy[6] = trpt->bup.ovals[3];
		now.dirty[6] = trpt->bup.ovals[2];
		now.dirty[1] = trpt->bup.ovals[1];
		now.IN[6] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 5);
		goto R999;

	case 23: // STATE 20
		;
		((P6 *)_this)->tmp = trpt->bup.ovals[2];
		now.busy[6] = trpt->bup.ovals[1];
		now.dirty[6] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 3);
		goto R999;

	case 24: // STATE 25
		;
		p_restor(II);
		;
		;
		goto R999;

		 /* PROC B5 */

	case 25: // STATE 3
		;
		((P5 *)_this)->tmp = trpt->bup.ovals[1];
		now.busy[5] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 2);
		goto R999;
;
		;
		;
		;
		
	case 28: // STATE 20
		;
		((P5 *)_this)->tmp = trpt->bup.ovals[5];
		now.busy[5] = trpt->bup.ovals[4];
		now.dirty[5] = trpt->bup.ovals[3];
		now.dirty[3] = trpt->bup.ovals[2];
		now.IN[5] = trpt->bup.ovals[1];
		now.shrunk = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 6);
		goto R999;

	case 29: // STATE 20
		;
		((P5 *)_this)->tmp = trpt->bup.ovals[4];
		now.busy[5] = trpt->bup.ovals[3];
		now.dirty[5] = trpt->bup.ovals[2];
		now.dirty[3] = trpt->bup.ovals[1];
		now.IN[5] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 5);
		goto R999;

	case 30: // STATE 20
		;
		((P5 *)_this)->tmp = trpt->bup.ovals[2];
		now.busy[5] = trpt->bup.ovals[1];
		now.dirty[5] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 3);
		goto R999;

	case 31: // STATE 25
		;
		p_restor(II);
		;
		;
		goto R999;

		 /* PROC B4 */

	case 32: // STATE 3
		;
		((P4 *)_this)->tmp = trpt->bup.ovals[1];
		now.busy[4] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 2);
		goto R999;
;
		;
		;
		;
		
	case 35: // STATE 20
		;
		((P4 *)_this)->tmp = trpt->bup.ovals[5];
		now.busy[4] = trpt->bup.ovals[4];
		now.dirty[4] = trpt->bup.ovals[3];
		now.dirty[3] = trpt->bup.ovals[2];
		now.IN[4] = trpt->bup.ovals[1];
		now.shrunk = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 6);
		goto R999;

	case 36: // STATE 20
		;
		((P4 *)_this)->tmp = trpt->bup.ovals[4];
		now.busy[4] = trpt->bup.ovals[3];
		now.dirty[4] = trpt->bup.ovals[2];
		now.dirty[3] = trpt->bup.ovals[1];
		now.IN[4] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 5);
		goto R999;

	case 37: // STATE 20
		;
		((P4 *)_this)->tmp = trpt->bup.ovals[2];
		now.busy[4] = trpt->bup.ovals[1];
		now.dirty[4] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 3);
		goto R999;

	case 38: // STATE 25
		;
		p_restor(II);
		;
		;
		goto R999;

		 /* PROC B3 */

	case 39: // STATE 3
		;
		((P3 *)_this)->tmp = trpt->bup.ovals[1];
		now.busy[3] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 2);
		goto R999;
;
		;
		;
		;
		
	case 42: // STATE 21
		;
		((P3 *)_this)->tmp = trpt->bup.ovals[6];
		now.busy[3] = trpt->bup.ovals[5];
		now.dirty[3] = trpt->bup.ovals[4];
		now.dirty[4] = trpt->bup.ovals[3];
		now.dirty[2] = trpt->bup.ovals[2];
		now.IN[3] = trpt->bup.ovals[1];
		now.shrunk = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 7);
		goto R999;

	case 43: // STATE 21
		;
		((P3 *)_this)->tmp = trpt->bup.ovals[5];
		now.busy[3] = trpt->bup.ovals[4];
		now.dirty[3] = trpt->bup.ovals[3];
		now.dirty[4] = trpt->bup.ovals[2];
		now.dirty[2] = trpt->bup.ovals[1];
		now.IN[3] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 6);
		goto R999;

	case 44: // STATE 21
		;
		((P3 *)_this)->tmp = trpt->bup.ovals[2];
		now.busy[3] = trpt->bup.ovals[1];
		now.dirty[3] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 3);
		goto R999;

	case 45: // STATE 26
		;
		p_restor(II);
		;
		;
		goto R999;

		 /* PROC B2 */

	case 46: // STATE 3
		;
		((P2 *)_this)->tmp = trpt->bup.ovals[1];
		now.busy[2] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 2);
		goto R999;
;
		;
		;
		;
		
	case 49: // STATE 20
		;
		((P2 *)_this)->tmp = trpt->bup.ovals[5];
		now.busy[2] = trpt->bup.ovals[4];
		now.dirty[2] = trpt->bup.ovals[3];
		now.dirty[1] = trpt->bup.ovals[2];
		now.IN[2] = trpt->bup.ovals[1];
		now.shrunk = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 6);
		goto R999;

	case 50: // STATE 20
		;
		((P2 *)_this)->tmp = trpt->bup.ovals[4];
		now.busy[2] = trpt->bup.ovals[3];
		now.dirty[2] = trpt->bup.ovals[2];
		now.dirty[1] = trpt->bup.ovals[1];
		now.IN[2] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 5);
		goto R999;

	case 51: // STATE 20
		;
		((P2 *)_this)->tmp = trpt->bup.ovals[2];
		now.busy[2] = trpt->bup.ovals[1];
		now.dirty[2] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 3);
		goto R999;

	case 52: // STATE 25
		;
		p_restor(II);
		;
		;
		goto R999;

		 /* PROC B1 */

	case 53: // STATE 3
		;
		((P1 *)_this)->tmp = trpt->bup.ovals[1];
		now.busy[1] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 2);
		goto R999;
;
		;
		;
		;
		
	case 56: // STATE 21
		;
		((P1 *)_this)->tmp = trpt->bup.ovals[6];
		now.busy[1] = trpt->bup.ovals[5];
		now.dirty[1] = trpt->bup.ovals[4];
		now.dirty[5] = trpt->bup.ovals[3];
		now.dirty[0] = trpt->bup.ovals[2];
		now.IN[1] = trpt->bup.ovals[1];
		now.shrunk = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 7);
		goto R999;

	case 57: // STATE 21
		;
		((P1 *)_this)->tmp = trpt->bup.ovals[5];
		now.busy[1] = trpt->bup.ovals[4];
		now.dirty[1] = trpt->bup.ovals[3];
		now.dirty[5] = trpt->bup.ovals[2];
		now.dirty[0] = trpt->bup.ovals[1];
		now.IN[1] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 6);
		goto R999;

	case 58: // STATE 21
		;
		((P1 *)_this)->tmp = trpt->bup.ovals[2];
		now.busy[1] = trpt->bup.ovals[1];
		now.dirty[1] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 3);
		goto R999;

	case 59: // STATE 26
		;
		p_restor(II);
		;
		;
		goto R999;

		 /* PROC B0 */

	case 60: // STATE 3
		;
		((P0 *)_this)->tmp = trpt->bup.ovals[1];
		now.busy[0] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 2);
		goto R999;
;
		;
		;
		;
		
	case 63: // STATE 13
		;
		now.IN[0] = trpt->bup.ovals[1];
		now.shrunk = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 2);
		goto R999;

	case 64: // STATE 13
		;
		now.IN[0] = trpt->bup.oval;
		;
		goto R999;

	case 65: // STATE 20
		;
		((P0 *)_this)->tmp = trpt->bup.ovals[2];
		now.busy[0] = trpt->bup.ovals[1];
		now.dirty[0] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 3);
		goto R999;

	case 66: // STATE 20
		;
		((P0 *)_this)->tmp = trpt->bup.ovals[2];
		now.busy[0] = trpt->bup.ovals[1];
		now.dirty[0] = trpt->bup.ovals[0];
		;
		ungrab_ints(trpt->bup.ovals, 3);
		goto R999;

	case 67: // STATE 25
		;
		p_restor(II);
		;
		;
		goto R999;
	}

