#define rand	pan_rand
#define pthread_equal(a,b)	((a)==(b))
#if defined(HAS_CODE) && defined(VERBOSE)
	#ifdef BFS_PAR
		bfs_printf("Pr: %d Tr: %d\n", II, t->forw);
	#else
		cpu_printf("Pr: %d Tr: %d\n", II, t->forw);
	#endif
#endif
	switch (t->forw) {
	default: Uerror("bad forward move");
	case 0:	/* if without executable clauses */
		continue;
	case 1: /* generic 'goto' or 'skip' */
		IfNotBlocked
		_m = 3; goto P999;
	case 2: /* generic 'else' */
		IfNotBlocked
		if (trpt->o_pm&1) continue;
		_m = 3; goto P999;

		 /* CLAIM response */
	case 3: // STATE 1 - _spin_nvr.tmp:52 - [((!(!(!((((((((IN[0]==(8|(IN[1]&238)))&&(IN[1]==(9|((IN[2]|IN[6])&255))))&&(IN[2]==(0|(IN[3]&253))))&&(IN[3]==(6|((IN[4]|IN[5])&255))))&&(IN[4]==(19|(IN[3]&237))))&&(IN[5]==(1|(IN[1]&254))))&&(IN[6]==(16|(0&255)))))))&&!((((((((IN[0]==(8|(IN[1]&238)))&&(IN[1]==(9|((IN[2]|IN[6])&255))))&&(IN[2]==(0|(IN[3]&253))))&&(IN[3]==(6|((IN[4]|IN[5])&255))))&&(IN[4]==(19|(IN[3]&237))))&&(IN[5]==(1|(IN[1]&254))))&&(IN[6]==(16|(0&255)))))))] (0:0:0 - 1)
		
#if defined(VERI) && !defined(NP)
#if NCLAIMS>1
		{	static int reported1 = 0;
			if (verbose && !reported1)
			{	int nn = (int) ((Pclaim *)pptr(0))->_n;
				printf("depth %ld: Claim %s (%d), state %d (line %d)\n",
					depth, procname[spin_c_typ[nn]], nn, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported1 = 1;
				fflush(stdout);
		}	}
#else
		{	static int reported1 = 0;
			if (verbose && !reported1)
			{	printf("depth %d: Claim, state %d (line %d)\n",
					(int) depth, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported1 = 1;
				fflush(stdout);
		}	}
#endif
#endif
		reached[12][1] = 1;
		if (!(( !( !( !((((((((((int)now.IN[0])==(8|(((int)now.IN[1])&238)))&&(((int)now.IN[1])==(9|((((int)now.IN[2])|((int)now.IN[6]))&255))))&&(((int)now.IN[2])==(0|(((int)now.IN[3])&253))))&&(((int)now.IN[3])==(6|((((int)now.IN[4])|((int)now.IN[5]))&255))))&&(((int)now.IN[4])==(19|(((int)now.IN[3])&237))))&&(((int)now.IN[5])==(1|(((int)now.IN[1])&254))))&&(((int)now.IN[6])==(16|(0&255)))))))&& !((((((((((int)now.IN[0])==(8|(((int)now.IN[1])&238)))&&(((int)now.IN[1])==(9|((((int)now.IN[2])|((int)now.IN[6]))&255))))&&(((int)now.IN[2])==(0|(((int)now.IN[3])&253))))&&(((int)now.IN[3])==(6|((((int)now.IN[4])|((int)now.IN[5]))&255))))&&(((int)now.IN[4])==(19|(((int)now.IN[3])&237))))&&(((int)now.IN[5])==(1|(((int)now.IN[1])&254))))&&(((int)now.IN[6])==(16|(0&255))))))))
			continue;
		_m = 3; goto P999; /* 0 */
	case 4: // STATE 8 - _spin_nvr.tmp:57 - [(!((((((((IN[0]==(8|(IN[1]&238)))&&(IN[1]==(9|((IN[2]|IN[6])&255))))&&(IN[2]==(0|(IN[3]&253))))&&(IN[3]==(6|((IN[4]|IN[5])&255))))&&(IN[4]==(19|(IN[3]&237))))&&(IN[5]==(1|(IN[1]&254))))&&(IN[6]==(16|(0&255))))))] (0:0:0 - 1)
		
#if defined(VERI) && !defined(NP)
#if NCLAIMS>1
		{	static int reported8 = 0;
			if (verbose && !reported8)
			{	int nn = (int) ((Pclaim *)pptr(0))->_n;
				printf("depth %ld: Claim %s (%d), state %d (line %d)\n",
					depth, procname[spin_c_typ[nn]], nn, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported8 = 1;
				fflush(stdout);
		}	}
#else
		{	static int reported8 = 0;
			if (verbose && !reported8)
			{	printf("depth %d: Claim, state %d (line %d)\n",
					(int) depth, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported8 = 1;
				fflush(stdout);
		}	}
#endif
#endif
		reached[12][8] = 1;
		if (!( !((((((((((int)now.IN[0])==(8|(((int)now.IN[1])&238)))&&(((int)now.IN[1])==(9|((((int)now.IN[2])|((int)now.IN[6]))&255))))&&(((int)now.IN[2])==(0|(((int)now.IN[3])&253))))&&(((int)now.IN[3])==(6|((((int)now.IN[4])|((int)now.IN[5]))&255))))&&(((int)now.IN[4])==(19|(((int)now.IN[3])&237))))&&(((int)now.IN[5])==(1|(((int)now.IN[1])&254))))&&(((int)now.IN[6])==(16|(0&255)))))))
			continue;
		_m = 3; goto P999; /* 0 */
	case 5: // STATE 13 - _spin_nvr.tmp:59 - [-end-] (0:0:0 - 1)
		
#if defined(VERI) && !defined(NP)
#if NCLAIMS>1
		{	static int reported13 = 0;
			if (verbose && !reported13)
			{	int nn = (int) ((Pclaim *)pptr(0))->_n;
				printf("depth %ld: Claim %s (%d), state %d (line %d)\n",
					depth, procname[spin_c_typ[nn]], nn, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported13 = 1;
				fflush(stdout);
		}	}
#else
		{	static int reported13 = 0;
			if (verbose && !reported13)
			{	printf("depth %d: Claim, state %d (line %d)\n",
					(int) depth, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported13 = 1;
				fflush(stdout);
		}	}
#endif
#endif
		reached[12][13] = 1;
		if (!delproc(1, II)) continue;
		_m = 3; goto P999; /* 0 */

		 /* CLAIM term */
	case 6: // STATE 1 - _spin_nvr.tmp:46 - [(!((((((((((((((!(dirty[0])&&!(busy[0]))&&!(dirty[1]))&&!(busy[1]))&&!(dirty[2]))&&!(busy[2]))&&!(dirty[3]))&&!(busy[3]))&&!(dirty[4]))&&!(busy[4]))&&!(dirty[5]))&&!(busy[5]))&&!(dirty[6]))&&!(busy[6]))))] (0:0:0 - 1)
		
#if defined(VERI) && !defined(NP)
#if NCLAIMS>1
		{	static int reported1 = 0;
			if (verbose && !reported1)
			{	int nn = (int) ((Pclaim *)pptr(0))->_n;
				printf("depth %ld: Claim %s (%d), state %d (line %d)\n",
					depth, procname[spin_c_typ[nn]], nn, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported1 = 1;
				fflush(stdout);
		}	}
#else
		{	static int reported1 = 0;
			if (verbose && !reported1)
			{	printf("depth %d: Claim, state %d (line %d)\n",
					(int) depth, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported1 = 1;
				fflush(stdout);
		}	}
#endif
#endif
		reached[11][1] = 1;
		if (!( !(((((((((((((( !(((int)now.dirty[0]))&& !(((int)now.busy[0])))&& !(((int)now.dirty[1])))&& !(((int)now.busy[1])))&& !(((int)now.dirty[2])))&& !(((int)now.busy[2])))&& !(((int)now.dirty[3])))&& !(((int)now.busy[3])))&& !(((int)now.dirty[4])))&& !(((int)now.busy[4])))&& !(((int)now.dirty[5])))&& !(((int)now.busy[5])))&& !(((int)now.dirty[6])))&& !(((int)now.busy[6]))))))
			continue;
		_m = 3; goto P999; /* 0 */
	case 7: // STATE 6 - _spin_nvr.tmp:48 - [-end-] (0:0:0 - 1)
		
#if defined(VERI) && !defined(NP)
#if NCLAIMS>1
		{	static int reported6 = 0;
			if (verbose && !reported6)
			{	int nn = (int) ((Pclaim *)pptr(0))->_n;
				printf("depth %ld: Claim %s (%d), state %d (line %d)\n",
					depth, procname[spin_c_typ[nn]], nn, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported6 = 1;
				fflush(stdout);
		}	}
#else
		{	static int reported6 = 0;
			if (verbose && !reported6)
			{	printf("depth %d: Claim, state %d (line %d)\n",
					(int) depth, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported6 = 1;
				fflush(stdout);
		}	}
#endif
#endif
		reached[11][6] = 1;
		if (!delproc(1, II)) continue;
		_m = 3; goto P999; /* 0 */

		 /* CLAIM stable */
	case 8: // STATE 1 - _spin_nvr.tmp:30 - [((!(!((((((((((((((!(dirty[0])&&!(busy[0]))&&!(dirty[1]))&&!(busy[1]))&&!(dirty[2]))&&!(busy[2]))&&!(dirty[3]))&&!(busy[3]))&&!(dirty[4]))&&!(busy[4]))&&!(dirty[5]))&&!(busy[5]))&&!(dirty[6]))&&!(busy[6]))))&&!((((((((((((((!(dirty[0])&&!(busy[0]))&&!(dirty[1]))&&!(busy[1]))&&!(dirty[2]))&&!(busy[2]))&&!(dirty[3]))&&!(busy[3]))&&!(dirty[4]))&&!(busy[4]))&&!(dirty[5]))&&!(busy[5]))&&!(dirty[6]))&&!(busy[6])))))] (8:0:0 - 1)
		
#if defined(VERI) && !defined(NP)
#if NCLAIMS>1
		{	static int reported1 = 0;
			if (verbose && !reported1)
			{	int nn = (int) ((Pclaim *)pptr(0))->_n;
				printf("depth %ld: Claim %s (%d), state %d (line %d)\n",
					depth, procname[spin_c_typ[nn]], nn, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported1 = 1;
				fflush(stdout);
		}	}
#else
		{	static int reported1 = 0;
			if (verbose && !reported1)
			{	printf("depth %d: Claim, state %d (line %d)\n",
					(int) depth, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported1 = 1;
				fflush(stdout);
		}	}
#endif
#endif
		reached[10][1] = 1;
		if (!(( !( !(((((((((((((( !(((int)now.dirty[0]))&& !(((int)now.busy[0])))&& !(((int)now.dirty[1])))&& !(((int)now.busy[1])))&& !(((int)now.dirty[2])))&& !(((int)now.busy[2])))&& !(((int)now.dirty[3])))&& !(((int)now.busy[3])))&& !(((int)now.dirty[4])))&& !(((int)now.busy[4])))&& !(((int)now.dirty[5])))&& !(((int)now.busy[5])))&& !(((int)now.dirty[6])))&& !(((int)now.busy[6])))))&& !(((((((((((((( !(((int)now.dirty[0]))&& !(((int)now.busy[0])))&& !(((int)now.dirty[1])))&& !(((int)now.busy[1])))&& !(((int)now.dirty[2])))&& !(((int)now.busy[2])))&& !(((int)now.dirty[3])))&& !(((int)now.busy[3])))&& !(((int)now.dirty[4])))&& !(((int)now.busy[4])))&& !(((int)now.dirty[5])))&& !(((int)now.busy[5])))&& !(((int)now.dirty[6])))&& !(((int)now.busy[6])))))))
			continue;
		/* merge: assert(!((!(!((((((((((((((!(dirty[0])&&!(busy[0]))&&!(dirty[1]))&&!(busy[1]))&&!(dirty[2]))&&!(busy[2]))&&!(dirty[3]))&&!(busy[3]))&&!(dirty[4]))&&!(busy[4]))&&!(dirty[5]))&&!(busy[5]))&&!(dirty[6]))&&!(busy[6]))))&&!((((((((((((((!(dirty[0])&&!(busy[0]))&&!(dirty[1]))&&!(busy[1]))&&!(dirty[2]))&&!(busy[2]))&&!(dirty[3]))&&!(busy[3]))&&!(dirty[4]))&&!(busy[4]))&&!(dirty[5]))&&!(busy[5]))&&!(dirty[6]))&&!(busy[6]))))))(0, 2, 8) */
		reached[10][2] = 1;
		spin_assert( !(( !( !(((((((((((((( !(((int)now.dirty[0]))&& !(((int)now.busy[0])))&& !(((int)now.dirty[1])))&& !(((int)now.busy[1])))&& !(((int)now.dirty[2])))&& !(((int)now.busy[2])))&& !(((int)now.dirty[3])))&& !(((int)now.busy[3])))&& !(((int)now.dirty[4])))&& !(((int)now.busy[4])))&& !(((int)now.dirty[5])))&& !(((int)now.busy[5])))&& !(((int)now.dirty[6])))&& !(((int)now.busy[6])))))&& !(((((((((((((( !(((int)now.dirty[0]))&& !(((int)now.busy[0])))&& !(((int)now.dirty[1])))&& !(((int)now.busy[1])))&& !(((int)now.dirty[2])))&& !(((int)now.busy[2])))&& !(((int)now.dirty[3])))&& !(((int)now.busy[3])))&& !(((int)now.dirty[4])))&& !(((int)now.busy[4])))&& !(((int)now.dirty[5])))&& !(((int)now.busy[5])))&& !(((int)now.dirty[6])))&& !(((int)now.busy[6])))))), " !(( !( !(((((((((((((( !(dirty[0])&& !(busy[0]))&& !(dirty[1]))&& !(busy[1]))&& !(dirty[2]))&& !(busy[2]))&& !(dirty[3]))&& !(busy[3]))&& !(dirty[4]))&& !(busy[4]))&& !(dirty[5]))&& !(busy[5]))&& !(dirty[6]))&& !(busy[6]))))&& !(((((((((((((( !(dirty[0])&& !(busy[0]))&& !(dirty[1]))&& !(busy[1]))&& !(dirty[2]))&& !(busy[2]))&& !(dirty[3]))&& !(busy[3]))&& !(dirty[4]))&& !(busy[4]))&& !(dirty[5]))&& !(busy[5]))&& !(dirty[6]))&& !(busy[6])))))", II, tt, t);
		/* merge: .(goto)(0, 9, 8) */
		reached[10][9] = 1;
		;
		_m = 3; goto P999; /* 2 */
	case 9: // STATE 4 - _spin_nvr.tmp:31 - [(!(!((((((((((((((!(dirty[0])&&!(busy[0]))&&!(dirty[1]))&&!(busy[1]))&&!(dirty[2]))&&!(busy[2]))&&!(dirty[3]))&&!(busy[3]))&&!(dirty[4]))&&!(busy[4]))&&!(dirty[5]))&&!(busy[5]))&&!(dirty[6]))&&!(busy[6])))))] (0:0:0 - 1)
		
#if defined(VERI) && !defined(NP)
#if NCLAIMS>1
		{	static int reported4 = 0;
			if (verbose && !reported4)
			{	int nn = (int) ((Pclaim *)pptr(0))->_n;
				printf("depth %ld: Claim %s (%d), state %d (line %d)\n",
					depth, procname[spin_c_typ[nn]], nn, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported4 = 1;
				fflush(stdout);
		}	}
#else
		{	static int reported4 = 0;
			if (verbose && !reported4)
			{	printf("depth %d: Claim, state %d (line %d)\n",
					(int) depth, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported4 = 1;
				fflush(stdout);
		}	}
#endif
#endif
		reached[10][4] = 1;
		if (!( !( !(((((((((((((( !(((int)now.dirty[0]))&& !(((int)now.busy[0])))&& !(((int)now.dirty[1])))&& !(((int)now.busy[1])))&& !(((int)now.dirty[2])))&& !(((int)now.busy[2])))&& !(((int)now.dirty[3])))&& !(((int)now.busy[3])))&& !(((int)now.dirty[4])))&& !(((int)now.busy[4])))&& !(((int)now.dirty[5])))&& !(((int)now.busy[5])))&& !(((int)now.dirty[6])))&& !(((int)now.busy[6])))))))
			continue;
		_m = 3; goto P999; /* 0 */
	case 10: // STATE 11 - _spin_nvr.tmp:36 - [(!((((((((((((((!(dirty[0])&&!(busy[0]))&&!(dirty[1]))&&!(busy[1]))&&!(dirty[2]))&&!(busy[2]))&&!(dirty[3]))&&!(busy[3]))&&!(dirty[4]))&&!(busy[4]))&&!(dirty[5]))&&!(busy[5]))&&!(dirty[6]))&&!(busy[6]))))] (16:0:0 - 1)
		
#if defined(VERI) && !defined(NP)
#if NCLAIMS>1
		{	static int reported11 = 0;
			if (verbose && !reported11)
			{	int nn = (int) ((Pclaim *)pptr(0))->_n;
				printf("depth %ld: Claim %s (%d), state %d (line %d)\n",
					depth, procname[spin_c_typ[nn]], nn, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported11 = 1;
				fflush(stdout);
		}	}
#else
		{	static int reported11 = 0;
			if (verbose && !reported11)
			{	printf("depth %d: Claim, state %d (line %d)\n",
					(int) depth, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported11 = 1;
				fflush(stdout);
		}	}
#endif
#endif
		reached[10][11] = 1;
		if (!( !(((((((((((((( !(((int)now.dirty[0]))&& !(((int)now.busy[0])))&& !(((int)now.dirty[1])))&& !(((int)now.busy[1])))&& !(((int)now.dirty[2])))&& !(((int)now.busy[2])))&& !(((int)now.dirty[3])))&& !(((int)now.busy[3])))&& !(((int)now.dirty[4])))&& !(((int)now.busy[4])))&& !(((int)now.dirty[5])))&& !(((int)now.busy[5])))&& !(((int)now.dirty[6])))&& !(((int)now.busy[6]))))))
			continue;
		/* merge: assert(!(!((((((((((((((!(dirty[0])&&!(busy[0]))&&!(dirty[1]))&&!(busy[1]))&&!(dirty[2]))&&!(busy[2]))&&!(dirty[3]))&&!(busy[3]))&&!(dirty[4]))&&!(busy[4]))&&!(dirty[5]))&&!(busy[5]))&&!(dirty[6]))&&!(busy[6])))))(0, 12, 16) */
		reached[10][12] = 1;
		spin_assert( !( !(((((((((((((( !(((int)now.dirty[0]))&& !(((int)now.busy[0])))&& !(((int)now.dirty[1])))&& !(((int)now.busy[1])))&& !(((int)now.dirty[2])))&& !(((int)now.busy[2])))&& !(((int)now.dirty[3])))&& !(((int)now.busy[3])))&& !(((int)now.dirty[4])))&& !(((int)now.busy[4])))&& !(((int)now.dirty[5])))&& !(((int)now.busy[5])))&& !(((int)now.dirty[6])))&& !(((int)now.busy[6]))))), " !( !(((((((((((((( !(dirty[0])&& !(busy[0]))&& !(dirty[1]))&& !(busy[1]))&& !(dirty[2]))&& !(busy[2]))&& !(dirty[3]))&& !(busy[3]))&& !(dirty[4]))&& !(busy[4]))&& !(dirty[5]))&& !(busy[5]))&& !(dirty[6]))&& !(busy[6]))))", II, tt, t);
		/* merge: .(goto)(0, 17, 16) */
		reached[10][17] = 1;
		;
		_m = 3; goto P999; /* 2 */
	case 11: // STATE 20 - _spin_nvr.tmp:41 - [-end-] (0:0:0 - 1)
		
#if defined(VERI) && !defined(NP)
#if NCLAIMS>1
		{	static int reported20 = 0;
			if (verbose && !reported20)
			{	int nn = (int) ((Pclaim *)pptr(0))->_n;
				printf("depth %ld: Claim %s (%d), state %d (line %d)\n",
					depth, procname[spin_c_typ[nn]], nn, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported20 = 1;
				fflush(stdout);
		}	}
#else
		{	static int reported20 = 0;
			if (verbose && !reported20)
			{	printf("depth %d: Claim, state %d (line %d)\n",
					(int) depth, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported20 = 1;
				fflush(stdout);
		}	}
#endif
#endif
		reached[10][20] = 1;
		if (!delproc(1, II)) continue;
		_m = 3; goto P999; /* 0 */

		 /* CLAIM correct */
	case 12: // STATE 1 - _spin_nvr.tmp:21 - [(!((!((((((((((((((!(dirty[0])&&!(busy[0]))&&!(dirty[1]))&&!(busy[1]))&&!(dirty[2]))&&!(busy[2]))&&!(dirty[3]))&&!(busy[3]))&&!(dirty[4]))&&!(busy[4]))&&!(dirty[5]))&&!(busy[5]))&&!(dirty[6]))&&!(busy[6])))||(((((((IN[0]==12)&&(IN[1]==29))&&(IN[2]==29))&&(IN[3]==31))&&(IN[4]==31))&&(IN[5]==29))&&(IN[6]==16)))))] (6:0:0 - 1)
		
#if defined(VERI) && !defined(NP)
#if NCLAIMS>1
		{	static int reported1 = 0;
			if (verbose && !reported1)
			{	int nn = (int) ((Pclaim *)pptr(0))->_n;
				printf("depth %ld: Claim %s (%d), state %d (line %d)\n",
					depth, procname[spin_c_typ[nn]], nn, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported1 = 1;
				fflush(stdout);
		}	}
#else
		{	static int reported1 = 0;
			if (verbose && !reported1)
			{	printf("depth %d: Claim, state %d (line %d)\n",
					(int) depth, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported1 = 1;
				fflush(stdout);
		}	}
#endif
#endif
		reached[9][1] = 1;
		if (!( !(( !(((((((((((((( !(((int)now.dirty[0]))&& !(((int)now.busy[0])))&& !(((int)now.dirty[1])))&& !(((int)now.busy[1])))&& !(((int)now.dirty[2])))&& !(((int)now.busy[2])))&& !(((int)now.dirty[3])))&& !(((int)now.busy[3])))&& !(((int)now.dirty[4])))&& !(((int)now.busy[4])))&& !(((int)now.dirty[5])))&& !(((int)now.busy[5])))&& !(((int)now.dirty[6])))&& !(((int)now.busy[6]))))||(((((((((int)now.IN[0])==12)&&(((int)now.IN[1])==29))&&(((int)now.IN[2])==29))&&(((int)now.IN[3])==31))&&(((int)now.IN[4])==31))&&(((int)now.IN[5])==29))&&(((int)now.IN[6])==16))))))
			continue;
		/* merge: assert(!(!((!((((((((((((((!(dirty[0])&&!(busy[0]))&&!(dirty[1]))&&!(busy[1]))&&!(dirty[2]))&&!(busy[2]))&&!(dirty[3]))&&!(busy[3]))&&!(dirty[4]))&&!(busy[4]))&&!(dirty[5]))&&!(busy[5]))&&!(dirty[6]))&&!(busy[6])))||(((((((IN[0]==12)&&(IN[1]==29))&&(IN[2]==29))&&(IN[3]==31))&&(IN[4]==31))&&(IN[5]==29))&&(IN[6]==16))))))(0, 2, 6) */
		reached[9][2] = 1;
		spin_assert( !( !(( !(((((((((((((( !(((int)now.dirty[0]))&& !(((int)now.busy[0])))&& !(((int)now.dirty[1])))&& !(((int)now.busy[1])))&& !(((int)now.dirty[2])))&& !(((int)now.busy[2])))&& !(((int)now.dirty[3])))&& !(((int)now.busy[3])))&& !(((int)now.dirty[4])))&& !(((int)now.busy[4])))&& !(((int)now.dirty[5])))&& !(((int)now.busy[5])))&& !(((int)now.dirty[6])))&& !(((int)now.busy[6]))))||(((((((((int)now.IN[0])==12)&&(((int)now.IN[1])==29))&&(((int)now.IN[2])==29))&&(((int)now.IN[3])==31))&&(((int)now.IN[4])==31))&&(((int)now.IN[5])==29))&&(((int)now.IN[6])==16))))), " !( !(( !(((((((((((((( !(dirty[0])&& !(busy[0]))&& !(dirty[1]))&& !(busy[1]))&& !(dirty[2]))&& !(busy[2]))&& !(dirty[3]))&& !(busy[3]))&& !(dirty[4]))&& !(busy[4]))&& !(dirty[5]))&& !(busy[5]))&& !(dirty[6]))&& !(busy[6])))||(((((((IN[0]==12)&&(IN[1]==29))&&(IN[2]==29))&&(IN[3]==31))&&(IN[4]==31))&&(IN[5]==29))&&(IN[6]==16)))))", II, tt, t);
		/* merge: .(goto)(0, 7, 6) */
		reached[9][7] = 1;
		;
		_m = 3; goto P999; /* 2 */
	case 13: // STATE 10 - _spin_nvr.tmp:26 - [-end-] (0:0:0 - 1)
		
#if defined(VERI) && !defined(NP)
#if NCLAIMS>1
		{	static int reported10 = 0;
			if (verbose && !reported10)
			{	int nn = (int) ((Pclaim *)pptr(0))->_n;
				printf("depth %ld: Claim %s (%d), state %d (line %d)\n",
					depth, procname[spin_c_typ[nn]], nn, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported10 = 1;
				fflush(stdout);
		}	}
#else
		{	static int reported10 = 0;
			if (verbose && !reported10)
			{	printf("depth %d: Claim, state %d (line %d)\n",
					(int) depth, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported10 = 1;
				fflush(stdout);
		}	}
#endif
#endif
		reached[9][10] = 1;
		if (!delproc(1, II)) continue;
		_m = 3; goto P999; /* 0 */

		 /* CLAIM monotone */
	case 14: // STATE 1 - _spin_nvr.tmp:12 - [(!(!(shrunk)))] (6:0:0 - 1)
		
#if defined(VERI) && !defined(NP)
#if NCLAIMS>1
		{	static int reported1 = 0;
			if (verbose && !reported1)
			{	int nn = (int) ((Pclaim *)pptr(0))->_n;
				printf("depth %ld: Claim %s (%d), state %d (line %d)\n",
					depth, procname[spin_c_typ[nn]], nn, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported1 = 1;
				fflush(stdout);
		}	}
#else
		{	static int reported1 = 0;
			if (verbose && !reported1)
			{	printf("depth %d: Claim, state %d (line %d)\n",
					(int) depth, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported1 = 1;
				fflush(stdout);
		}	}
#endif
#endif
		reached[8][1] = 1;
		if (!( !( !(((int)now.shrunk)))))
			continue;
		/* merge: assert(!(!(!(shrunk))))(0, 2, 6) */
		reached[8][2] = 1;
		spin_assert( !( !( !(((int)now.shrunk)))), " !( !( !(shrunk)))", II, tt, t);
		/* merge: .(goto)(0, 7, 6) */
		reached[8][7] = 1;
		;
		_m = 3; goto P999; /* 2 */
	case 15: // STATE 10 - _spin_nvr.tmp:17 - [-end-] (0:0:0 - 1)
		
#if defined(VERI) && !defined(NP)
#if NCLAIMS>1
		{	static int reported10 = 0;
			if (verbose && !reported10)
			{	int nn = (int) ((Pclaim *)pptr(0))->_n;
				printf("depth %ld: Claim %s (%d), state %d (line %d)\n",
					depth, procname[spin_c_typ[nn]], nn, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported10 = 1;
				fflush(stdout);
		}	}
#else
		{	static int reported10 = 0;
			if (verbose && !reported10)
			{	printf("depth %d: Claim, state %d (line %d)\n",
					(int) depth, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported10 = 1;
				fflush(stdout);
		}	}
#endif
#endif
		reached[8][10] = 1;
		if (!delproc(1, II)) continue;
		_m = 3; goto P999; /* 0 */

		 /* CLAIM sound */
	case 16: // STATE 1 - _spin_nvr.tmp:3 - [(!(!(((((((((IN[0]&243)!=0)||((IN[1]&226)!=0))||((IN[2]&226)!=0))||((IN[3]&224)!=0))||((IN[4]&224)!=0))||((IN[5]&226)!=0))||((IN[6]&239)!=0)))))] (6:0:0 - 1)
		
#if defined(VERI) && !defined(NP)
#if NCLAIMS>1
		{	static int reported1 = 0;
			if (verbose && !reported1)
			{	int nn = (int) ((Pclaim *)pptr(0))->_n;
				printf("depth %ld: Claim %s (%d), state %d (line %d)\n",
					depth, procname[spin_c_typ[nn]], nn, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported1 = 1;
				fflush(stdout);
		}	}
#else
		{	static int reported1 = 0;
			if (verbose && !reported1)
			{	printf("depth %d: Claim, state %d (line %d)\n",
					(int) depth, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported1 = 1;
				fflush(stdout);
		}	}
#endif
#endif
		reached[7][1] = 1;
		if (!( !( !(((((((((((int)now.IN[0])&243)!=0)||((((int)now.IN[1])&226)!=0))||((((int)now.IN[2])&226)!=0))||((((int)now.IN[3])&224)!=0))||((((int)now.IN[4])&224)!=0))||((((int)now.IN[5])&226)!=0))||((((int)now.IN[6])&239)!=0))))))
			continue;
		/* merge: assert(!(!(!(((((((((IN[0]&243)!=0)||((IN[1]&226)!=0))||((IN[2]&226)!=0))||((IN[3]&224)!=0))||((IN[4]&224)!=0))||((IN[5]&226)!=0))||((IN[6]&239)!=0))))))(0, 2, 6) */
		reached[7][2] = 1;
		spin_assert( !( !( !(((((((((((int)now.IN[0])&243)!=0)||((((int)now.IN[1])&226)!=0))||((((int)now.IN[2])&226)!=0))||((((int)now.IN[3])&224)!=0))||((((int)now.IN[4])&224)!=0))||((((int)now.IN[5])&226)!=0))||((((int)now.IN[6])&239)!=0))))), " !( !( !(((((((((IN[0]&243)!=0)||((IN[1]&226)!=0))||((IN[2]&226)!=0))||((IN[3]&224)!=0))||((IN[4]&224)!=0))||((IN[5]&226)!=0))||((IN[6]&239)!=0)))))", II, tt, t);
		/* merge: .(goto)(0, 7, 6) */
		reached[7][7] = 1;
		;
		_m = 3; goto P999; /* 2 */
	case 17: // STATE 10 - _spin_nvr.tmp:8 - [-end-] (0:0:0 - 1)
		
#if defined(VERI) && !defined(NP)
#if NCLAIMS>1
		{	static int reported10 = 0;
			if (verbose && !reported10)
			{	int nn = (int) ((Pclaim *)pptr(0))->_n;
				printf("depth %ld: Claim %s (%d), state %d (line %d)\n",
					depth, procname[spin_c_typ[nn]], nn, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported10 = 1;
				fflush(stdout);
		}	}
#else
		{	static int reported10 = 0;
			if (verbose && !reported10)
			{	printf("depth %d: Claim, state %d (line %d)\n",
					(int) depth, (int) ((Pclaim *)pptr(0))->_p, src_claim[ (int) ((Pclaim *)pptr(0))->_p ]);
				reported10 = 1;
				fflush(stdout);
		}	}
#endif
#endif
		reached[7][10] = 1;
		if (!delproc(1, II)) continue;
		_m = 3; goto P999; /* 0 */

		 /* PROC B6 */
	case 18: // STATE 1 - model.pml:163 - [(dirty[6])] (21:0:2 - 1)
		IfNotBlocked
		reached[6][1] = 1;
		if (!(((int)now.dirty[6])))
			continue;
		/* merge: busy[6] = 1(21, 2, 21) */
		reached[6][2] = 1;
		(trpt+1)->bup.ovals = grab_ints(2);
		(trpt+1)->bup.ovals[0] = ((int)now.busy[6]);
		now.busy[6] = 1;
#ifdef VAR_RANGES
		logval("busy[6]", ((int)now.busy[6]));
#endif
		;
		/* merge: tmp = (16|(0&255))(21, 3, 21) */
		reached[6][3] = 1;
		(trpt+1)->bup.ovals[1] = ((int)((P6 *)_this)->tmp);
		((P6 *)_this)->tmp = (16|(0&255));
#ifdef VAR_RANGES
		logval("B6:tmp", ((int)((P6 *)_this)->tmp));
#endif
		;
		/* merge: printf('B6 READ  -> tmp=%d\\n',tmp)(21, 4, 21) */
		reached[6][4] = 1;
		Printf("B6 READ  -> tmp=%d\n", ((int)((P6 *)_this)->tmp));
		_m = 3; goto P999; /* 3 */
	case 19: // STATE 6 - model.pml:168 - [printf('B6 WRITE IN=%d -> %d\\n',IN[6],tmp)] (0:0:0 - 1)
		IfNotBlocked
		reached[6][6] = 1;
		Printf("B6 WRITE IN=%d -> %d\n", ((int)now.IN[6]), ((int)((P6 *)_this)->tmp));
		_m = 3; goto P999; /* 0 */
	case 20: // STATE 7 - model.pml:170 - [((tmp!=IN[6]))] (0:0:0 - 1)
		IfNotBlocked
		reached[6][7] = 1;
		if (!((((int)((P6 *)_this)->tmp)!=((int)now.IN[6]))))
			continue;
		_m = 3; goto P999; /* 0 */
	case 21: // STATE 8 - model.pml:171 - [(((IN[6]&(255-tmp))!=0))] (22:0:6 - 1)
		IfNotBlocked
		reached[6][8] = 1;
		if (!(((((int)now.IN[6])&(255-((int)((P6 *)_this)->tmp)))!=0)))
			continue;
		/* merge: shrunk = 1(22, 9, 22) */
		reached[6][9] = 1;
		(trpt+1)->bup.ovals = grab_ints(6);
		(trpt+1)->bup.ovals[0] = ((int)now.shrunk);
		now.shrunk = 1;
#ifdef VAR_RANGES
		logval("shrunk", ((int)now.shrunk));
#endif
		;
		/* merge: .(goto)(22, 12, 22) */
		reached[6][12] = 1;
		;
		/* merge: IN[6] = tmp(22, 13, 22) */
		reached[6][13] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.IN[6]);
		now.IN[6] = ((int)((P6 *)_this)->tmp);
#ifdef VAR_RANGES
		logval("IN[6]", ((int)now.IN[6]));
#endif
		;
		/* merge: dirty[1] = 1(22, 14, 22) */
		reached[6][14] = 1;
		(trpt+1)->bup.ovals[2] = ((int)now.dirty[1]);
		now.dirty[1] = 1;
#ifdef VAR_RANGES
		logval("dirty[1]", ((int)now.dirty[1]));
#endif
		;
		/* merge: .(goto)(22, 17, 22) */
		reached[6][17] = 1;
		;
		/* merge: dirty[6] = 0(22, 18, 22) */
		reached[6][18] = 1;
		(trpt+1)->bup.ovals[3] = ((int)now.dirty[6]);
		now.dirty[6] = 0;
#ifdef VAR_RANGES
		logval("dirty[6]", ((int)now.dirty[6]));
#endif
		;
		/* merge: busy[6] = 0(22, 19, 22) */
		reached[6][19] = 1;
		(trpt+1)->bup.ovals[4] = ((int)now.busy[6]);
		now.busy[6] = 0;
#ifdef VAR_RANGES
		logval("busy[6]", ((int)now.busy[6]));
#endif
		;
		/* merge: tmp = 0(22, 20, 22) */
		reached[6][20] = 1;
		(trpt+1)->bup.ovals[5] = ((int)((P6 *)_this)->tmp);
		((P6 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B6:tmp", ((int)((P6 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 23, 22) */
		reached[6][23] = 1;
		;
		_m = 3; goto P999; /* 9 */
	case 22: // STATE 13 - model.pml:172 - [IN[6] = tmp] (0:22:5 - 3)
		IfNotBlocked
		reached[6][13] = 1;
		(trpt+1)->bup.ovals = grab_ints(5);
		(trpt+1)->bup.ovals[0] = ((int)now.IN[6]);
		now.IN[6] = ((int)((P6 *)_this)->tmp);
#ifdef VAR_RANGES
		logval("IN[6]", ((int)now.IN[6]));
#endif
		;
		/* merge: dirty[1] = 1(22, 14, 22) */
		reached[6][14] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.dirty[1]);
		now.dirty[1] = 1;
#ifdef VAR_RANGES
		logval("dirty[1]", ((int)now.dirty[1]));
#endif
		;
		/* merge: .(goto)(22, 17, 22) */
		reached[6][17] = 1;
		;
		/* merge: dirty[6] = 0(22, 18, 22) */
		reached[6][18] = 1;
		(trpt+1)->bup.ovals[2] = ((int)now.dirty[6]);
		now.dirty[6] = 0;
#ifdef VAR_RANGES
		logval("dirty[6]", ((int)now.dirty[6]));
#endif
		;
		/* merge: busy[6] = 0(22, 19, 22) */
		reached[6][19] = 1;
		(trpt+1)->bup.ovals[3] = ((int)now.busy[6]);
		now.busy[6] = 0;
#ifdef VAR_RANGES
		logval("busy[6]", ((int)now.busy[6]));
#endif
		;
		/* merge: tmp = 0(22, 20, 22) */
		reached[6][20] = 1;
		(trpt+1)->bup.ovals[4] = ((int)((P6 *)_this)->tmp);
		((P6 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B6:tmp", ((int)((P6 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 23, 22) */
		reached[6][23] = 1;
		;
		_m = 3; goto P999; /* 6 */
	case 23: // STATE 18 - model.pml:175 - [dirty[6] = 0] (0:22:3 - 3)
		IfNotBlocked
		reached[6][18] = 1;
		(trpt+1)->bup.ovals = grab_ints(3);
		(trpt+1)->bup.ovals[0] = ((int)now.dirty[6]);
		now.dirty[6] = 0;
#ifdef VAR_RANGES
		logval("dirty[6]", ((int)now.dirty[6]));
#endif
		;
		/* merge: busy[6] = 0(22, 19, 22) */
		reached[6][19] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.busy[6]);
		now.busy[6] = 0;
#ifdef VAR_RANGES
		logval("busy[6]", ((int)now.busy[6]));
#endif
		;
		/* merge: tmp = 0(22, 20, 22) */
		reached[6][20] = 1;
		(trpt+1)->bup.ovals[2] = ((int)((P6 *)_this)->tmp);
		((P6 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B6:tmp", ((int)((P6 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 23, 22) */
		reached[6][23] = 1;
		;
		_m = 3; goto P999; /* 3 */
	case 24: // STATE 25 - model.pml:178 - [-end-] (0:0:0 - 1)
		IfNotBlocked
		reached[6][25] = 1;
		if (!delproc(1, II)) continue;
		_m = 3; goto P999; /* 0 */

		 /* PROC B5 */
	case 25: // STATE 1 - model.pml:142 - [(dirty[5])] (21:0:2 - 1)
		IfNotBlocked
		reached[5][1] = 1;
		if (!(((int)now.dirty[5])))
			continue;
		/* merge: busy[5] = 1(21, 2, 21) */
		reached[5][2] = 1;
		(trpt+1)->bup.ovals = grab_ints(2);
		(trpt+1)->bup.ovals[0] = ((int)now.busy[5]);
		now.busy[5] = 1;
#ifdef VAR_RANGES
		logval("busy[5]", ((int)now.busy[5]));
#endif
		;
		/* merge: tmp = (1|(IN[1]&254))(21, 3, 21) */
		reached[5][3] = 1;
		(trpt+1)->bup.ovals[1] = ((int)((P5 *)_this)->tmp);
		((P5 *)_this)->tmp = (1|(((int)now.IN[1])&254));
#ifdef VAR_RANGES
		logval("B5:tmp", ((int)((P5 *)_this)->tmp));
#endif
		;
		/* merge: printf('B5 READ  -> tmp=%d\\n',tmp)(21, 4, 21) */
		reached[5][4] = 1;
		Printf("B5 READ  -> tmp=%d\n", ((int)((P5 *)_this)->tmp));
		_m = 3; goto P999; /* 3 */
	case 26: // STATE 6 - model.pml:147 - [printf('B5 WRITE IN=%d -> %d\\n',IN[5],tmp)] (0:0:0 - 1)
		IfNotBlocked
		reached[5][6] = 1;
		Printf("B5 WRITE IN=%d -> %d\n", ((int)now.IN[5]), ((int)((P5 *)_this)->tmp));
		_m = 3; goto P999; /* 0 */
	case 27: // STATE 7 - model.pml:149 - [((tmp!=IN[5]))] (0:0:0 - 1)
		IfNotBlocked
		reached[5][7] = 1;
		if (!((((int)((P5 *)_this)->tmp)!=((int)now.IN[5]))))
			continue;
		_m = 3; goto P999; /* 0 */
	case 28: // STATE 8 - model.pml:150 - [(((IN[5]&(255-tmp))!=0))] (22:0:6 - 1)
		IfNotBlocked
		reached[5][8] = 1;
		if (!(((((int)now.IN[5])&(255-((int)((P5 *)_this)->tmp)))!=0)))
			continue;
		/* merge: shrunk = 1(22, 9, 22) */
		reached[5][9] = 1;
		(trpt+1)->bup.ovals = grab_ints(6);
		(trpt+1)->bup.ovals[0] = ((int)now.shrunk);
		now.shrunk = 1;
#ifdef VAR_RANGES
		logval("shrunk", ((int)now.shrunk));
#endif
		;
		/* merge: .(goto)(22, 12, 22) */
		reached[5][12] = 1;
		;
		/* merge: IN[5] = tmp(22, 13, 22) */
		reached[5][13] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.IN[5]);
		now.IN[5] = ((int)((P5 *)_this)->tmp);
#ifdef VAR_RANGES
		logval("IN[5]", ((int)now.IN[5]));
#endif
		;
		/* merge: dirty[3] = 1(22, 14, 22) */
		reached[5][14] = 1;
		(trpt+1)->bup.ovals[2] = ((int)now.dirty[3]);
		now.dirty[3] = 1;
#ifdef VAR_RANGES
		logval("dirty[3]", ((int)now.dirty[3]));
#endif
		;
		/* merge: .(goto)(22, 17, 22) */
		reached[5][17] = 1;
		;
		/* merge: dirty[5] = 0(22, 18, 22) */
		reached[5][18] = 1;
		(trpt+1)->bup.ovals[3] = ((int)now.dirty[5]);
		now.dirty[5] = 0;
#ifdef VAR_RANGES
		logval("dirty[5]", ((int)now.dirty[5]));
#endif
		;
		/* merge: busy[5] = 0(22, 19, 22) */
		reached[5][19] = 1;
		(trpt+1)->bup.ovals[4] = ((int)now.busy[5]);
		now.busy[5] = 0;
#ifdef VAR_RANGES
		logval("busy[5]", ((int)now.busy[5]));
#endif
		;
		/* merge: tmp = 0(22, 20, 22) */
		reached[5][20] = 1;
		(trpt+1)->bup.ovals[5] = ((int)((P5 *)_this)->tmp);
		((P5 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B5:tmp", ((int)((P5 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 23, 22) */
		reached[5][23] = 1;
		;
		_m = 3; goto P999; /* 9 */
	case 29: // STATE 13 - model.pml:151 - [IN[5] = tmp] (0:22:5 - 3)
		IfNotBlocked
		reached[5][13] = 1;
		(trpt+1)->bup.ovals = grab_ints(5);
		(trpt+1)->bup.ovals[0] = ((int)now.IN[5]);
		now.IN[5] = ((int)((P5 *)_this)->tmp);
#ifdef VAR_RANGES
		logval("IN[5]", ((int)now.IN[5]));
#endif
		;
		/* merge: dirty[3] = 1(22, 14, 22) */
		reached[5][14] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.dirty[3]);
		now.dirty[3] = 1;
#ifdef VAR_RANGES
		logval("dirty[3]", ((int)now.dirty[3]));
#endif
		;
		/* merge: .(goto)(22, 17, 22) */
		reached[5][17] = 1;
		;
		/* merge: dirty[5] = 0(22, 18, 22) */
		reached[5][18] = 1;
		(trpt+1)->bup.ovals[2] = ((int)now.dirty[5]);
		now.dirty[5] = 0;
#ifdef VAR_RANGES
		logval("dirty[5]", ((int)now.dirty[5]));
#endif
		;
		/* merge: busy[5] = 0(22, 19, 22) */
		reached[5][19] = 1;
		(trpt+1)->bup.ovals[3] = ((int)now.busy[5]);
		now.busy[5] = 0;
#ifdef VAR_RANGES
		logval("busy[5]", ((int)now.busy[5]));
#endif
		;
		/* merge: tmp = 0(22, 20, 22) */
		reached[5][20] = 1;
		(trpt+1)->bup.ovals[4] = ((int)((P5 *)_this)->tmp);
		((P5 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B5:tmp", ((int)((P5 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 23, 22) */
		reached[5][23] = 1;
		;
		_m = 3; goto P999; /* 6 */
	case 30: // STATE 18 - model.pml:154 - [dirty[5] = 0] (0:22:3 - 3)
		IfNotBlocked
		reached[5][18] = 1;
		(trpt+1)->bup.ovals = grab_ints(3);
		(trpt+1)->bup.ovals[0] = ((int)now.dirty[5]);
		now.dirty[5] = 0;
#ifdef VAR_RANGES
		logval("dirty[5]", ((int)now.dirty[5]));
#endif
		;
		/* merge: busy[5] = 0(22, 19, 22) */
		reached[5][19] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.busy[5]);
		now.busy[5] = 0;
#ifdef VAR_RANGES
		logval("busy[5]", ((int)now.busy[5]));
#endif
		;
		/* merge: tmp = 0(22, 20, 22) */
		reached[5][20] = 1;
		(trpt+1)->bup.ovals[2] = ((int)((P5 *)_this)->tmp);
		((P5 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B5:tmp", ((int)((P5 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 23, 22) */
		reached[5][23] = 1;
		;
		_m = 3; goto P999; /* 3 */
	case 31: // STATE 25 - model.pml:157 - [-end-] (0:0:0 - 1)
		IfNotBlocked
		reached[5][25] = 1;
		if (!delproc(1, II)) continue;
		_m = 3; goto P999; /* 0 */

		 /* PROC B4 */
	case 32: // STATE 1 - model.pml:121 - [(dirty[4])] (21:0:2 - 1)
		IfNotBlocked
		reached[4][1] = 1;
		if (!(((int)now.dirty[4])))
			continue;
		/* merge: busy[4] = 1(21, 2, 21) */
		reached[4][2] = 1;
		(trpt+1)->bup.ovals = grab_ints(2);
		(trpt+1)->bup.ovals[0] = ((int)now.busy[4]);
		now.busy[4] = 1;
#ifdef VAR_RANGES
		logval("busy[4]", ((int)now.busy[4]));
#endif
		;
		/* merge: tmp = (19|(IN[3]&237))(21, 3, 21) */
		reached[4][3] = 1;
		(trpt+1)->bup.ovals[1] = ((int)((P4 *)_this)->tmp);
		((P4 *)_this)->tmp = (19|(((int)now.IN[3])&237));
#ifdef VAR_RANGES
		logval("B4:tmp", ((int)((P4 *)_this)->tmp));
#endif
		;
		/* merge: printf('B4 READ  -> tmp=%d\\n',tmp)(21, 4, 21) */
		reached[4][4] = 1;
		Printf("B4 READ  -> tmp=%d\n", ((int)((P4 *)_this)->tmp));
		_m = 3; goto P999; /* 3 */
	case 33: // STATE 6 - model.pml:126 - [printf('B4 WRITE IN=%d -> %d\\n',IN[4],tmp)] (0:0:0 - 1)
		IfNotBlocked
		reached[4][6] = 1;
		Printf("B4 WRITE IN=%d -> %d\n", ((int)now.IN[4]), ((int)((P4 *)_this)->tmp));
		_m = 3; goto P999; /* 0 */
	case 34: // STATE 7 - model.pml:128 - [((tmp!=IN[4]))] (0:0:0 - 1)
		IfNotBlocked
		reached[4][7] = 1;
		if (!((((int)((P4 *)_this)->tmp)!=((int)now.IN[4]))))
			continue;
		_m = 3; goto P999; /* 0 */
	case 35: // STATE 8 - model.pml:129 - [(((IN[4]&(255-tmp))!=0))] (22:0:6 - 1)
		IfNotBlocked
		reached[4][8] = 1;
		if (!(((((int)now.IN[4])&(255-((int)((P4 *)_this)->tmp)))!=0)))
			continue;
		/* merge: shrunk = 1(22, 9, 22) */
		reached[4][9] = 1;
		(trpt+1)->bup.ovals = grab_ints(6);
		(trpt+1)->bup.ovals[0] = ((int)now.shrunk);
		now.shrunk = 1;
#ifdef VAR_RANGES
		logval("shrunk", ((int)now.shrunk));
#endif
		;
		/* merge: .(goto)(22, 12, 22) */
		reached[4][12] = 1;
		;
		/* merge: IN[4] = tmp(22, 13, 22) */
		reached[4][13] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.IN[4]);
		now.IN[4] = ((int)((P4 *)_this)->tmp);
#ifdef VAR_RANGES
		logval("IN[4]", ((int)now.IN[4]));
#endif
		;
		/* merge: dirty[3] = 1(22, 14, 22) */
		reached[4][14] = 1;
		(trpt+1)->bup.ovals[2] = ((int)now.dirty[3]);
		now.dirty[3] = 1;
#ifdef VAR_RANGES
		logval("dirty[3]", ((int)now.dirty[3]));
#endif
		;
		/* merge: .(goto)(22, 17, 22) */
		reached[4][17] = 1;
		;
		/* merge: dirty[4] = 0(22, 18, 22) */
		reached[4][18] = 1;
		(trpt+1)->bup.ovals[3] = ((int)now.dirty[4]);
		now.dirty[4] = 0;
#ifdef VAR_RANGES
		logval("dirty[4]", ((int)now.dirty[4]));
#endif
		;
		/* merge: busy[4] = 0(22, 19, 22) */
		reached[4][19] = 1;
		(trpt+1)->bup.ovals[4] = ((int)now.busy[4]);
		now.busy[4] = 0;
#ifdef VAR_RANGES
		logval("busy[4]", ((int)now.busy[4]));
#endif
		;
		/* merge: tmp = 0(22, 20, 22) */
		reached[4][20] = 1;
		(trpt+1)->bup.ovals[5] = ((int)((P4 *)_this)->tmp);
		((P4 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B4:tmp", ((int)((P4 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 23, 22) */
		reached[4][23] = 1;
		;
		_m = 3; goto P999; /* 9 */
	case 36: // STATE 13 - model.pml:130 - [IN[4] = tmp] (0:22:5 - 3)
		IfNotBlocked
		reached[4][13] = 1;
		(trpt+1)->bup.ovals = grab_ints(5);
		(trpt+1)->bup.ovals[0] = ((int)now.IN[4]);
		now.IN[4] = ((int)((P4 *)_this)->tmp);
#ifdef VAR_RANGES
		logval("IN[4]", ((int)now.IN[4]));
#endif
		;
		/* merge: dirty[3] = 1(22, 14, 22) */
		reached[4][14] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.dirty[3]);
		now.dirty[3] = 1;
#ifdef VAR_RANGES
		logval("dirty[3]", ((int)now.dirty[3]));
#endif
		;
		/* merge: .(goto)(22, 17, 22) */
		reached[4][17] = 1;
		;
		/* merge: dirty[4] = 0(22, 18, 22) */
		reached[4][18] = 1;
		(trpt+1)->bup.ovals[2] = ((int)now.dirty[4]);
		now.dirty[4] = 0;
#ifdef VAR_RANGES
		logval("dirty[4]", ((int)now.dirty[4]));
#endif
		;
		/* merge: busy[4] = 0(22, 19, 22) */
		reached[4][19] = 1;
		(trpt+1)->bup.ovals[3] = ((int)now.busy[4]);
		now.busy[4] = 0;
#ifdef VAR_RANGES
		logval("busy[4]", ((int)now.busy[4]));
#endif
		;
		/* merge: tmp = 0(22, 20, 22) */
		reached[4][20] = 1;
		(trpt+1)->bup.ovals[4] = ((int)((P4 *)_this)->tmp);
		((P4 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B4:tmp", ((int)((P4 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 23, 22) */
		reached[4][23] = 1;
		;
		_m = 3; goto P999; /* 6 */
	case 37: // STATE 18 - model.pml:133 - [dirty[4] = 0] (0:22:3 - 3)
		IfNotBlocked
		reached[4][18] = 1;
		(trpt+1)->bup.ovals = grab_ints(3);
		(trpt+1)->bup.ovals[0] = ((int)now.dirty[4]);
		now.dirty[4] = 0;
#ifdef VAR_RANGES
		logval("dirty[4]", ((int)now.dirty[4]));
#endif
		;
		/* merge: busy[4] = 0(22, 19, 22) */
		reached[4][19] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.busy[4]);
		now.busy[4] = 0;
#ifdef VAR_RANGES
		logval("busy[4]", ((int)now.busy[4]));
#endif
		;
		/* merge: tmp = 0(22, 20, 22) */
		reached[4][20] = 1;
		(trpt+1)->bup.ovals[2] = ((int)((P4 *)_this)->tmp);
		((P4 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B4:tmp", ((int)((P4 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 23, 22) */
		reached[4][23] = 1;
		;
		_m = 3; goto P999; /* 3 */
	case 38: // STATE 25 - model.pml:136 - [-end-] (0:0:0 - 1)
		IfNotBlocked
		reached[4][25] = 1;
		if (!delproc(1, II)) continue;
		_m = 3; goto P999; /* 0 */

		 /* PROC B3 */
	case 39: // STATE 1 - model.pml:100 - [(dirty[3])] (22:0:2 - 1)
		IfNotBlocked
		reached[3][1] = 1;
		if (!(((int)now.dirty[3])))
			continue;
		/* merge: busy[3] = 1(22, 2, 22) */
		reached[3][2] = 1;
		(trpt+1)->bup.ovals = grab_ints(2);
		(trpt+1)->bup.ovals[0] = ((int)now.busy[3]);
		now.busy[3] = 1;
#ifdef VAR_RANGES
		logval("busy[3]", ((int)now.busy[3]));
#endif
		;
		/* merge: tmp = (6|((IN[4]|IN[5])&255))(22, 3, 22) */
		reached[3][3] = 1;
		(trpt+1)->bup.ovals[1] = ((int)((P3 *)_this)->tmp);
		((P3 *)_this)->tmp = (6|((((int)now.IN[4])|((int)now.IN[5]))&255));
#ifdef VAR_RANGES
		logval("B3:tmp", ((int)((P3 *)_this)->tmp));
#endif
		;
		/* merge: printf('B3 READ  -> tmp=%d\\n',tmp)(22, 4, 22) */
		reached[3][4] = 1;
		Printf("B3 READ  -> tmp=%d\n", ((int)((P3 *)_this)->tmp));
		_m = 3; goto P999; /* 3 */
	case 40: // STATE 6 - model.pml:105 - [printf('B3 WRITE IN=%d -> %d\\n',IN[3],tmp)] (0:0:0 - 1)
		IfNotBlocked
		reached[3][6] = 1;
		Printf("B3 WRITE IN=%d -> %d\n", ((int)now.IN[3]), ((int)((P3 *)_this)->tmp));
		_m = 3; goto P999; /* 0 */
	case 41: // STATE 7 - model.pml:107 - [((tmp!=IN[3]))] (0:0:0 - 1)
		IfNotBlocked
		reached[3][7] = 1;
		if (!((((int)((P3 *)_this)->tmp)!=((int)now.IN[3]))))
			continue;
		_m = 3; goto P999; /* 0 */
	case 42: // STATE 8 - model.pml:108 - [(((IN[3]&(255-tmp))!=0))] (23:0:7 - 1)
		IfNotBlocked
		reached[3][8] = 1;
		if (!(((((int)now.IN[3])&(255-((int)((P3 *)_this)->tmp)))!=0)))
			continue;
		/* merge: shrunk = 1(23, 9, 23) */
		reached[3][9] = 1;
		(trpt+1)->bup.ovals = grab_ints(7);
		(trpt+1)->bup.ovals[0] = ((int)now.shrunk);
		now.shrunk = 1;
#ifdef VAR_RANGES
		logval("shrunk", ((int)now.shrunk));
#endif
		;
		/* merge: .(goto)(23, 12, 23) */
		reached[3][12] = 1;
		;
		/* merge: IN[3] = tmp(23, 13, 23) */
		reached[3][13] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.IN[3]);
		now.IN[3] = ((int)((P3 *)_this)->tmp);
#ifdef VAR_RANGES
		logval("IN[3]", ((int)now.IN[3]));
#endif
		;
		/* merge: dirty[2] = 1(23, 14, 23) */
		reached[3][14] = 1;
		(trpt+1)->bup.ovals[2] = ((int)now.dirty[2]);
		now.dirty[2] = 1;
#ifdef VAR_RANGES
		logval("dirty[2]", ((int)now.dirty[2]));
#endif
		;
		/* merge: dirty[4] = 1(23, 15, 23) */
		reached[3][15] = 1;
		(trpt+1)->bup.ovals[3] = ((int)now.dirty[4]);
		now.dirty[4] = 1;
#ifdef VAR_RANGES
		logval("dirty[4]", ((int)now.dirty[4]));
#endif
		;
		/* merge: .(goto)(23, 18, 23) */
		reached[3][18] = 1;
		;
		/* merge: dirty[3] = 0(23, 19, 23) */
		reached[3][19] = 1;
		(trpt+1)->bup.ovals[4] = ((int)now.dirty[3]);
		now.dirty[3] = 0;
#ifdef VAR_RANGES
		logval("dirty[3]", ((int)now.dirty[3]));
#endif
		;
		/* merge: busy[3] = 0(23, 20, 23) */
		reached[3][20] = 1;
		(trpt+1)->bup.ovals[5] = ((int)now.busy[3]);
		now.busy[3] = 0;
#ifdef VAR_RANGES
		logval("busy[3]", ((int)now.busy[3]));
#endif
		;
		/* merge: tmp = 0(23, 21, 23) */
		reached[3][21] = 1;
		(trpt+1)->bup.ovals[6] = ((int)((P3 *)_this)->tmp);
		((P3 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B3:tmp", ((int)((P3 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 24, 23) */
		reached[3][24] = 1;
		;
		_m = 3; goto P999; /* 10 */
	case 43: // STATE 13 - model.pml:109 - [IN[3] = tmp] (0:23:6 - 3)
		IfNotBlocked
		reached[3][13] = 1;
		(trpt+1)->bup.ovals = grab_ints(6);
		(trpt+1)->bup.ovals[0] = ((int)now.IN[3]);
		now.IN[3] = ((int)((P3 *)_this)->tmp);
#ifdef VAR_RANGES
		logval("IN[3]", ((int)now.IN[3]));
#endif
		;
		/* merge: dirty[2] = 1(23, 14, 23) */
		reached[3][14] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.dirty[2]);
		now.dirty[2] = 1;
#ifdef VAR_RANGES
		logval("dirty[2]", ((int)now.dirty[2]));
#endif
		;
		/* merge: dirty[4] = 1(23, 15, 23) */
		reached[3][15] = 1;
		(trpt+1)->bup.ovals[2] = ((int)now.dirty[4]);
		now.dirty[4] = 1;
#ifdef VAR_RANGES
		logval("dirty[4]", ((int)now.dirty[4]));
#endif
		;
		/* merge: .(goto)(23, 18, 23) */
		reached[3][18] = 1;
		;
		/* merge: dirty[3] = 0(23, 19, 23) */
		reached[3][19] = 1;
		(trpt+1)->bup.ovals[3] = ((int)now.dirty[3]);
		now.dirty[3] = 0;
#ifdef VAR_RANGES
		logval("dirty[3]", ((int)now.dirty[3]));
#endif
		;
		/* merge: busy[3] = 0(23, 20, 23) */
		reached[3][20] = 1;
		(trpt+1)->bup.ovals[4] = ((int)now.busy[3]);
		now.busy[3] = 0;
#ifdef VAR_RANGES
		logval("busy[3]", ((int)now.busy[3]));
#endif
		;
		/* merge: tmp = 0(23, 21, 23) */
		reached[3][21] = 1;
		(trpt+1)->bup.ovals[5] = ((int)((P3 *)_this)->tmp);
		((P3 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B3:tmp", ((int)((P3 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 24, 23) */
		reached[3][24] = 1;
		;
		_m = 3; goto P999; /* 7 */
	case 44: // STATE 19 - model.pml:112 - [dirty[3] = 0] (0:23:3 - 3)
		IfNotBlocked
		reached[3][19] = 1;
		(trpt+1)->bup.ovals = grab_ints(3);
		(trpt+1)->bup.ovals[0] = ((int)now.dirty[3]);
		now.dirty[3] = 0;
#ifdef VAR_RANGES
		logval("dirty[3]", ((int)now.dirty[3]));
#endif
		;
		/* merge: busy[3] = 0(23, 20, 23) */
		reached[3][20] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.busy[3]);
		now.busy[3] = 0;
#ifdef VAR_RANGES
		logval("busy[3]", ((int)now.busy[3]));
#endif
		;
		/* merge: tmp = 0(23, 21, 23) */
		reached[3][21] = 1;
		(trpt+1)->bup.ovals[2] = ((int)((P3 *)_this)->tmp);
		((P3 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B3:tmp", ((int)((P3 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 24, 23) */
		reached[3][24] = 1;
		;
		_m = 3; goto P999; /* 3 */
	case 45: // STATE 26 - model.pml:115 - [-end-] (0:0:0 - 1)
		IfNotBlocked
		reached[3][26] = 1;
		if (!delproc(1, II)) continue;
		_m = 3; goto P999; /* 0 */

		 /* PROC B2 */
	case 46: // STATE 1 - model.pml:79 - [(dirty[2])] (21:0:2 - 1)
		IfNotBlocked
		reached[2][1] = 1;
		if (!(((int)now.dirty[2])))
			continue;
		/* merge: busy[2] = 1(21, 2, 21) */
		reached[2][2] = 1;
		(trpt+1)->bup.ovals = grab_ints(2);
		(trpt+1)->bup.ovals[0] = ((int)now.busy[2]);
		now.busy[2] = 1;
#ifdef VAR_RANGES
		logval("busy[2]", ((int)now.busy[2]));
#endif
		;
		/* merge: tmp = (0|(IN[3]&253))(21, 3, 21) */
		reached[2][3] = 1;
		(trpt+1)->bup.ovals[1] = ((int)((P2 *)_this)->tmp);
		((P2 *)_this)->tmp = (0|(((int)now.IN[3])&253));
#ifdef VAR_RANGES
		logval("B2:tmp", ((int)((P2 *)_this)->tmp));
#endif
		;
		/* merge: printf('B2 READ  -> tmp=%d\\n',tmp)(21, 4, 21) */
		reached[2][4] = 1;
		Printf("B2 READ  -> tmp=%d\n", ((int)((P2 *)_this)->tmp));
		_m = 3; goto P999; /* 3 */
	case 47: // STATE 6 - model.pml:84 - [printf('B2 WRITE IN=%d -> %d\\n',IN[2],tmp)] (0:0:0 - 1)
		IfNotBlocked
		reached[2][6] = 1;
		Printf("B2 WRITE IN=%d -> %d\n", ((int)now.IN[2]), ((int)((P2 *)_this)->tmp));
		_m = 3; goto P999; /* 0 */
	case 48: // STATE 7 - model.pml:86 - [((tmp!=IN[2]))] (0:0:0 - 1)
		IfNotBlocked
		reached[2][7] = 1;
		if (!((((int)((P2 *)_this)->tmp)!=((int)now.IN[2]))))
			continue;
		_m = 3; goto P999; /* 0 */
	case 49: // STATE 8 - model.pml:87 - [(((IN[2]&(255-tmp))!=0))] (22:0:6 - 1)
		IfNotBlocked
		reached[2][8] = 1;
		if (!(((((int)now.IN[2])&(255-((int)((P2 *)_this)->tmp)))!=0)))
			continue;
		/* merge: shrunk = 1(22, 9, 22) */
		reached[2][9] = 1;
		(trpt+1)->bup.ovals = grab_ints(6);
		(trpt+1)->bup.ovals[0] = ((int)now.shrunk);
		now.shrunk = 1;
#ifdef VAR_RANGES
		logval("shrunk", ((int)now.shrunk));
#endif
		;
		/* merge: .(goto)(22, 12, 22) */
		reached[2][12] = 1;
		;
		/* merge: IN[2] = tmp(22, 13, 22) */
		reached[2][13] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.IN[2]);
		now.IN[2] = ((int)((P2 *)_this)->tmp);
#ifdef VAR_RANGES
		logval("IN[2]", ((int)now.IN[2]));
#endif
		;
		/* merge: dirty[1] = 1(22, 14, 22) */
		reached[2][14] = 1;
		(trpt+1)->bup.ovals[2] = ((int)now.dirty[1]);
		now.dirty[1] = 1;
#ifdef VAR_RANGES
		logval("dirty[1]", ((int)now.dirty[1]));
#endif
		;
		/* merge: .(goto)(22, 17, 22) */
		reached[2][17] = 1;
		;
		/* merge: dirty[2] = 0(22, 18, 22) */
		reached[2][18] = 1;
		(trpt+1)->bup.ovals[3] = ((int)now.dirty[2]);
		now.dirty[2] = 0;
#ifdef VAR_RANGES
		logval("dirty[2]", ((int)now.dirty[2]));
#endif
		;
		/* merge: busy[2] = 0(22, 19, 22) */
		reached[2][19] = 1;
		(trpt+1)->bup.ovals[4] = ((int)now.busy[2]);
		now.busy[2] = 0;
#ifdef VAR_RANGES
		logval("busy[2]", ((int)now.busy[2]));
#endif
		;
		/* merge: tmp = 0(22, 20, 22) */
		reached[2][20] = 1;
		(trpt+1)->bup.ovals[5] = ((int)((P2 *)_this)->tmp);
		((P2 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B2:tmp", ((int)((P2 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 23, 22) */
		reached[2][23] = 1;
		;
		_m = 3; goto P999; /* 9 */
	case 50: // STATE 13 - model.pml:88 - [IN[2] = tmp] (0:22:5 - 3)
		IfNotBlocked
		reached[2][13] = 1;
		(trpt+1)->bup.ovals = grab_ints(5);
		(trpt+1)->bup.ovals[0] = ((int)now.IN[2]);
		now.IN[2] = ((int)((P2 *)_this)->tmp);
#ifdef VAR_RANGES
		logval("IN[2]", ((int)now.IN[2]));
#endif
		;
		/* merge: dirty[1] = 1(22, 14, 22) */
		reached[2][14] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.dirty[1]);
		now.dirty[1] = 1;
#ifdef VAR_RANGES
		logval("dirty[1]", ((int)now.dirty[1]));
#endif
		;
		/* merge: .(goto)(22, 17, 22) */
		reached[2][17] = 1;
		;
		/* merge: dirty[2] = 0(22, 18, 22) */
		reached[2][18] = 1;
		(trpt+1)->bup.ovals[2] = ((int)now.dirty[2]);
		now.dirty[2] = 0;
#ifdef VAR_RANGES
		logval("dirty[2]", ((int)now.dirty[2]));
#endif
		;
		/* merge: busy[2] = 0(22, 19, 22) */
		reached[2][19] = 1;
		(trpt+1)->bup.ovals[3] = ((int)now.busy[2]);
		now.busy[2] = 0;
#ifdef VAR_RANGES
		logval("busy[2]", ((int)now.busy[2]));
#endif
		;
		/* merge: tmp = 0(22, 20, 22) */
		reached[2][20] = 1;
		(trpt+1)->bup.ovals[4] = ((int)((P2 *)_this)->tmp);
		((P2 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B2:tmp", ((int)((P2 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 23, 22) */
		reached[2][23] = 1;
		;
		_m = 3; goto P999; /* 6 */
	case 51: // STATE 18 - model.pml:91 - [dirty[2] = 0] (0:22:3 - 3)
		IfNotBlocked
		reached[2][18] = 1;
		(trpt+1)->bup.ovals = grab_ints(3);
		(trpt+1)->bup.ovals[0] = ((int)now.dirty[2]);
		now.dirty[2] = 0;
#ifdef VAR_RANGES
		logval("dirty[2]", ((int)now.dirty[2]));
#endif
		;
		/* merge: busy[2] = 0(22, 19, 22) */
		reached[2][19] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.busy[2]);
		now.busy[2] = 0;
#ifdef VAR_RANGES
		logval("busy[2]", ((int)now.busy[2]));
#endif
		;
		/* merge: tmp = 0(22, 20, 22) */
		reached[2][20] = 1;
		(trpt+1)->bup.ovals[2] = ((int)((P2 *)_this)->tmp);
		((P2 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B2:tmp", ((int)((P2 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 23, 22) */
		reached[2][23] = 1;
		;
		_m = 3; goto P999; /* 3 */
	case 52: // STATE 25 - model.pml:94 - [-end-] (0:0:0 - 1)
		IfNotBlocked
		reached[2][25] = 1;
		if (!delproc(1, II)) continue;
		_m = 3; goto P999; /* 0 */

		 /* PROC B1 */
	case 53: // STATE 1 - model.pml:58 - [(dirty[1])] (22:0:2 - 1)
		IfNotBlocked
		reached[1][1] = 1;
		if (!(((int)now.dirty[1])))
			continue;
		/* merge: busy[1] = 1(22, 2, 22) */
		reached[1][2] = 1;
		(trpt+1)->bup.ovals = grab_ints(2);
		(trpt+1)->bup.ovals[0] = ((int)now.busy[1]);
		now.busy[1] = 1;
#ifdef VAR_RANGES
		logval("busy[1]", ((int)now.busy[1]));
#endif
		;
		/* merge: tmp = (9|((IN[2]|IN[6])&255))(22, 3, 22) */
		reached[1][3] = 1;
		(trpt+1)->bup.ovals[1] = ((int)((P1 *)_this)->tmp);
		((P1 *)_this)->tmp = (9|((((int)now.IN[2])|((int)now.IN[6]))&255));
#ifdef VAR_RANGES
		logval("B1:tmp", ((int)((P1 *)_this)->tmp));
#endif
		;
		/* merge: printf('B1 READ  -> tmp=%d\\n',tmp)(22, 4, 22) */
		reached[1][4] = 1;
		Printf("B1 READ  -> tmp=%d\n", ((int)((P1 *)_this)->tmp));
		_m = 3; goto P999; /* 3 */
	case 54: // STATE 6 - model.pml:63 - [printf('B1 WRITE IN=%d -> %d\\n',IN[1],tmp)] (0:0:0 - 1)
		IfNotBlocked
		reached[1][6] = 1;
		Printf("B1 WRITE IN=%d -> %d\n", ((int)now.IN[1]), ((int)((P1 *)_this)->tmp));
		_m = 3; goto P999; /* 0 */
	case 55: // STATE 7 - model.pml:65 - [((tmp!=IN[1]))] (0:0:0 - 1)
		IfNotBlocked
		reached[1][7] = 1;
		if (!((((int)((P1 *)_this)->tmp)!=((int)now.IN[1]))))
			continue;
		_m = 3; goto P999; /* 0 */
	case 56: // STATE 8 - model.pml:66 - [(((IN[1]&(255-tmp))!=0))] (23:0:7 - 1)
		IfNotBlocked
		reached[1][8] = 1;
		if (!(((((int)now.IN[1])&(255-((int)((P1 *)_this)->tmp)))!=0)))
			continue;
		/* merge: shrunk = 1(23, 9, 23) */
		reached[1][9] = 1;
		(trpt+1)->bup.ovals = grab_ints(7);
		(trpt+1)->bup.ovals[0] = ((int)now.shrunk);
		now.shrunk = 1;
#ifdef VAR_RANGES
		logval("shrunk", ((int)now.shrunk));
#endif
		;
		/* merge: .(goto)(23, 12, 23) */
		reached[1][12] = 1;
		;
		/* merge: IN[1] = tmp(23, 13, 23) */
		reached[1][13] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.IN[1]);
		now.IN[1] = ((int)((P1 *)_this)->tmp);
#ifdef VAR_RANGES
		logval("IN[1]", ((int)now.IN[1]));
#endif
		;
		/* merge: dirty[0] = 1(23, 14, 23) */
		reached[1][14] = 1;
		(trpt+1)->bup.ovals[2] = ((int)now.dirty[0]);
		now.dirty[0] = 1;
#ifdef VAR_RANGES
		logval("dirty[0]", ((int)now.dirty[0]));
#endif
		;
		/* merge: dirty[5] = 1(23, 15, 23) */
		reached[1][15] = 1;
		(trpt+1)->bup.ovals[3] = ((int)now.dirty[5]);
		now.dirty[5] = 1;
#ifdef VAR_RANGES
		logval("dirty[5]", ((int)now.dirty[5]));
#endif
		;
		/* merge: .(goto)(23, 18, 23) */
		reached[1][18] = 1;
		;
		/* merge: dirty[1] = 0(23, 19, 23) */
		reached[1][19] = 1;
		(trpt+1)->bup.ovals[4] = ((int)now.dirty[1]);
		now.dirty[1] = 0;
#ifdef VAR_RANGES
		logval("dirty[1]", ((int)now.dirty[1]));
#endif
		;
		/* merge: busy[1] = 0(23, 20, 23) */
		reached[1][20] = 1;
		(trpt+1)->bup.ovals[5] = ((int)now.busy[1]);
		now.busy[1] = 0;
#ifdef VAR_RANGES
		logval("busy[1]", ((int)now.busy[1]));
#endif
		;
		/* merge: tmp = 0(23, 21, 23) */
		reached[1][21] = 1;
		(trpt+1)->bup.ovals[6] = ((int)((P1 *)_this)->tmp);
		((P1 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B1:tmp", ((int)((P1 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 24, 23) */
		reached[1][24] = 1;
		;
		_m = 3; goto P999; /* 10 */
	case 57: // STATE 13 - model.pml:67 - [IN[1] = tmp] (0:23:6 - 3)
		IfNotBlocked
		reached[1][13] = 1;
		(trpt+1)->bup.ovals = grab_ints(6);
		(trpt+1)->bup.ovals[0] = ((int)now.IN[1]);
		now.IN[1] = ((int)((P1 *)_this)->tmp);
#ifdef VAR_RANGES
		logval("IN[1]", ((int)now.IN[1]));
#endif
		;
		/* merge: dirty[0] = 1(23, 14, 23) */
		reached[1][14] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.dirty[0]);
		now.dirty[0] = 1;
#ifdef VAR_RANGES
		logval("dirty[0]", ((int)now.dirty[0]));
#endif
		;
		/* merge: dirty[5] = 1(23, 15, 23) */
		reached[1][15] = 1;
		(trpt+1)->bup.ovals[2] = ((int)now.dirty[5]);
		now.dirty[5] = 1;
#ifdef VAR_RANGES
		logval("dirty[5]", ((int)now.dirty[5]));
#endif
		;
		/* merge: .(goto)(23, 18, 23) */
		reached[1][18] = 1;
		;
		/* merge: dirty[1] = 0(23, 19, 23) */
		reached[1][19] = 1;
		(trpt+1)->bup.ovals[3] = ((int)now.dirty[1]);
		now.dirty[1] = 0;
#ifdef VAR_RANGES
		logval("dirty[1]", ((int)now.dirty[1]));
#endif
		;
		/* merge: busy[1] = 0(23, 20, 23) */
		reached[1][20] = 1;
		(trpt+1)->bup.ovals[4] = ((int)now.busy[1]);
		now.busy[1] = 0;
#ifdef VAR_RANGES
		logval("busy[1]", ((int)now.busy[1]));
#endif
		;
		/* merge: tmp = 0(23, 21, 23) */
		reached[1][21] = 1;
		(trpt+1)->bup.ovals[5] = ((int)((P1 *)_this)->tmp);
		((P1 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B1:tmp", ((int)((P1 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 24, 23) */
		reached[1][24] = 1;
		;
		_m = 3; goto P999; /* 7 */
	case 58: // STATE 19 - model.pml:70 - [dirty[1] = 0] (0:23:3 - 3)
		IfNotBlocked
		reached[1][19] = 1;
		(trpt+1)->bup.ovals = grab_ints(3);
		(trpt+1)->bup.ovals[0] = ((int)now.dirty[1]);
		now.dirty[1] = 0;
#ifdef VAR_RANGES
		logval("dirty[1]", ((int)now.dirty[1]));
#endif
		;
		/* merge: busy[1] = 0(23, 20, 23) */
		reached[1][20] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.busy[1]);
		now.busy[1] = 0;
#ifdef VAR_RANGES
		logval("busy[1]", ((int)now.busy[1]));
#endif
		;
		/* merge: tmp = 0(23, 21, 23) */
		reached[1][21] = 1;
		(trpt+1)->bup.ovals[2] = ((int)((P1 *)_this)->tmp);
		((P1 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B1:tmp", ((int)((P1 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 24, 23) */
		reached[1][24] = 1;
		;
		_m = 3; goto P999; /* 3 */
	case 59: // STATE 26 - model.pml:73 - [-end-] (0:0:0 - 1)
		IfNotBlocked
		reached[1][26] = 1;
		if (!delproc(1, II)) continue;
		_m = 3; goto P999; /* 0 */

		 /* PROC B0 */
	case 60: // STATE 1 - model.pml:37 - [(dirty[0])] (21:0:2 - 1)
		IfNotBlocked
		reached[0][1] = 1;
		if (!(((int)now.dirty[0])))
			continue;
		/* merge: busy[0] = 1(21, 2, 21) */
		reached[0][2] = 1;
		(trpt+1)->bup.ovals = grab_ints(2);
		(trpt+1)->bup.ovals[0] = ((int)now.busy[0]);
		now.busy[0] = 1;
#ifdef VAR_RANGES
		logval("busy[0]", ((int)now.busy[0]));
#endif
		;
		/* merge: tmp = (8|(IN[1]&238))(21, 3, 21) */
		reached[0][3] = 1;
		(trpt+1)->bup.ovals[1] = ((int)((P0 *)_this)->tmp);
		((P0 *)_this)->tmp = (8|(((int)now.IN[1])&238));
#ifdef VAR_RANGES
		logval("B0:tmp", ((int)((P0 *)_this)->tmp));
#endif
		;
		/* merge: printf('B0 READ  -> tmp=%d\\n',tmp)(21, 4, 21) */
		reached[0][4] = 1;
		Printf("B0 READ  -> tmp=%d\n", ((int)((P0 *)_this)->tmp));
		_m = 3; goto P999; /* 3 */
	case 61: // STATE 6 - model.pml:42 - [printf('B0 WRITE IN=%d -> %d\\n',IN[0],tmp)] (0:0:0 - 1)
		IfNotBlocked
		reached[0][6] = 1;
		Printf("B0 WRITE IN=%d -> %d\n", ((int)now.IN[0]), ((int)((P0 *)_this)->tmp));
		_m = 3; goto P999; /* 0 */
	case 62: // STATE 7 - model.pml:44 - [((tmp!=IN[0]))] (0:0:0 - 1)
		IfNotBlocked
		reached[0][7] = 1;
		if (!((((int)((P0 *)_this)->tmp)!=((int)now.IN[0]))))
			continue;
		_m = 3; goto P999; /* 0 */
	case 63: // STATE 8 - model.pml:45 - [(((IN[0]&(255-tmp))!=0))] (14:0:2 - 1)
		IfNotBlocked
		reached[0][8] = 1;
		if (!(((((int)now.IN[0])&(255-((int)((P0 *)_this)->tmp)))!=0)))
			continue;
		/* merge: shrunk = 1(14, 9, 14) */
		reached[0][9] = 1;
		(trpt+1)->bup.ovals = grab_ints(2);
		(trpt+1)->bup.ovals[0] = ((int)now.shrunk);
		now.shrunk = 1;
#ifdef VAR_RANGES
		logval("shrunk", ((int)now.shrunk));
#endif
		;
		/* merge: .(goto)(14, 12, 14) */
		reached[0][12] = 1;
		;
		/* merge: IN[0] = tmp(14, 13, 14) */
		reached[0][13] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.IN[0]);
		now.IN[0] = ((int)((P0 *)_this)->tmp);
#ifdef VAR_RANGES
		logval("IN[0]", ((int)now.IN[0]));
#endif
		;
		_m = 3; goto P999; /* 3 */
	case 64: // STATE 13 - model.pml:46 - [IN[0] = tmp] (0:14:1 - 3)
		IfNotBlocked
		reached[0][13] = 1;
		(trpt+1)->bup.oval = ((int)now.IN[0]);
		now.IN[0] = ((int)((P0 *)_this)->tmp);
#ifdef VAR_RANGES
		logval("IN[0]", ((int)now.IN[0]));
#endif
		;
		_m = 3; goto P999; /* 0 */
	case 65: // STATE 14 - model.pml:46 - [(1)] (22:0:3 - 1)
		IfNotBlocked
		reached[0][14] = 1;
		if (!(1))
			continue;
		/* merge: .(goto)(22, 17, 22) */
		reached[0][17] = 1;
		;
		/* merge: dirty[0] = 0(22, 18, 22) */
		reached[0][18] = 1;
		(trpt+1)->bup.ovals = grab_ints(3);
		(trpt+1)->bup.ovals[0] = ((int)now.dirty[0]);
		now.dirty[0] = 0;
#ifdef VAR_RANGES
		logval("dirty[0]", ((int)now.dirty[0]));
#endif
		;
		/* merge: busy[0] = 0(22, 19, 22) */
		reached[0][19] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.busy[0]);
		now.busy[0] = 0;
#ifdef VAR_RANGES
		logval("busy[0]", ((int)now.busy[0]));
#endif
		;
		/* merge: tmp = 0(22, 20, 22) */
		reached[0][20] = 1;
		(trpt+1)->bup.ovals[2] = ((int)((P0 *)_this)->tmp);
		((P0 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B0:tmp", ((int)((P0 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 23, 22) */
		reached[0][23] = 1;
		;
		_m = 3; goto P999; /* 5 */
	case 66: // STATE 18 - model.pml:49 - [dirty[0] = 0] (0:22:3 - 3)
		IfNotBlocked
		reached[0][18] = 1;
		(trpt+1)->bup.ovals = grab_ints(3);
		(trpt+1)->bup.ovals[0] = ((int)now.dirty[0]);
		now.dirty[0] = 0;
#ifdef VAR_RANGES
		logval("dirty[0]", ((int)now.dirty[0]));
#endif
		;
		/* merge: busy[0] = 0(22, 19, 22) */
		reached[0][19] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.busy[0]);
		now.busy[0] = 0;
#ifdef VAR_RANGES
		logval("busy[0]", ((int)now.busy[0]));
#endif
		;
		/* merge: tmp = 0(22, 20, 22) */
		reached[0][20] = 1;
		(trpt+1)->bup.ovals[2] = ((int)((P0 *)_this)->tmp);
		((P0 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B0:tmp", ((int)((P0 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 23, 22) */
		reached[0][23] = 1;
		;
		_m = 3; goto P999; /* 3 */
	case 67: // STATE 25 - model.pml:52 - [-end-] (0:0:0 - 1)
		IfNotBlocked
		reached[0][25] = 1;
		if (!delproc(1, II)) continue;
		_m = 3; goto P999; /* 0 */
	case  _T5:	/* np_ */
		if (!((!(trpt->o_pm&4) && !(trpt->tau&128))))
			continue;
		/* else fall through */
	case  _T2:	/* true */
		_m = 3; goto P999;
#undef rand
	}

