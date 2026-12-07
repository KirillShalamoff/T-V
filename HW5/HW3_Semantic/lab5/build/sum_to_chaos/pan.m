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
	case 3: // STATE 1 - _spin_nvr.tmp:52 - [((!(!(!(((((IN[0]==(2|(IN[1]&250)))&&(IN[1]==(3|((IN[2]|IN[3])&255))))&&(IN[2]==(5|(IN[1]&250))))&&(IN[3]==(4|(0&255)))))))&&!(((((IN[0]==(2|(IN[1]&250)))&&(IN[1]==(3|((IN[2]|IN[3])&255))))&&(IN[2]==(5|(IN[1]&250))))&&(IN[3]==(4|(0&255)))))))] (0:0:0 - 1)
		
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
		if (!(( !( !( !(((((((int)now.IN[0])==(2|(((int)now.IN[1])&250)))&&(((int)now.IN[1])==(3|((((int)now.IN[2])|((int)now.IN[3]))&255))))&&(((int)now.IN[2])==(5|(((int)now.IN[1])&250))))&&(((int)now.IN[3])==(4|(0&255)))))))&& !(((((((int)now.IN[0])==(2|(((int)now.IN[1])&250)))&&(((int)now.IN[1])==(3|((((int)now.IN[2])|((int)now.IN[3]))&255))))&&(((int)now.IN[2])==(5|(((int)now.IN[1])&250))))&&(((int)now.IN[3])==(4|(0&255))))))))
			continue;
		_m = 3; goto P999; /* 0 */
	case 4: // STATE 8 - _spin_nvr.tmp:57 - [(!(((((IN[0]==(2|(IN[1]&250)))&&(IN[1]==(3|((IN[2]|IN[3])&255))))&&(IN[2]==(5|(IN[1]&250))))&&(IN[3]==(4|(0&255))))))] (0:0:0 - 1)
		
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
		reached[9][8] = 1;
		if (!( !(((((((int)now.IN[0])==(2|(((int)now.IN[1])&250)))&&(((int)now.IN[1])==(3|((((int)now.IN[2])|((int)now.IN[3]))&255))))&&(((int)now.IN[2])==(5|(((int)now.IN[1])&250))))&&(((int)now.IN[3])==(4|(0&255)))))))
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
		reached[9][13] = 1;
		if (!delproc(1, II)) continue;
		_m = 3; goto P999; /* 0 */

		 /* CLAIM term */
	case 6: // STATE 1 - _spin_nvr.tmp:46 - [(!(((((IN[0]==(2|(IN[1]&250)))&&(IN[1]==(3|((IN[2]|IN[3])&255))))&&(IN[2]==(5|(IN[1]&250))))&&(IN[3]==(4|(0&255))))))] (0:0:0 - 1)
		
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
		if (!( !(((((((int)now.IN[0])==(2|(((int)now.IN[1])&250)))&&(((int)now.IN[1])==(3|((((int)now.IN[2])|((int)now.IN[3]))&255))))&&(((int)now.IN[2])==(5|(((int)now.IN[1])&250))))&&(((int)now.IN[3])==(4|(0&255)))))))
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
		reached[8][6] = 1;
		if (!delproc(1, II)) continue;
		_m = 3; goto P999; /* 0 */

		 /* CLAIM stable */
	case 8: // STATE 1 - _spin_nvr.tmp:30 - [((!(!(((((IN[0]==(2|(IN[1]&250)))&&(IN[1]==(3|((IN[2]|IN[3])&255))))&&(IN[2]==(5|(IN[1]&250))))&&(IN[3]==(4|(0&255))))))&&!(((((IN[0]==(2|(IN[1]&250)))&&(IN[1]==(3|((IN[2]|IN[3])&255))))&&(IN[2]==(5|(IN[1]&250))))&&(IN[3]==(4|(0&255)))))))] (8:0:0 - 1)
		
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
		if (!(( !( !(((((((int)now.IN[0])==(2|(((int)now.IN[1])&250)))&&(((int)now.IN[1])==(3|((((int)now.IN[2])|((int)now.IN[3]))&255))))&&(((int)now.IN[2])==(5|(((int)now.IN[1])&250))))&&(((int)now.IN[3])==(4|(0&255))))))&& !(((((((int)now.IN[0])==(2|(((int)now.IN[1])&250)))&&(((int)now.IN[1])==(3|((((int)now.IN[2])|((int)now.IN[3]))&255))))&&(((int)now.IN[2])==(5|(((int)now.IN[1])&250))))&&(((int)now.IN[3])==(4|(0&255))))))))
			continue;
		/* merge: assert(!((!(!(((((IN[0]==(2|(IN[1]&250)))&&(IN[1]==(3|((IN[2]|IN[3])&255))))&&(IN[2]==(5|(IN[1]&250))))&&(IN[3]==(4|(0&255))))))&&!(((((IN[0]==(2|(IN[1]&250)))&&(IN[1]==(3|((IN[2]|IN[3])&255))))&&(IN[2]==(5|(IN[1]&250))))&&(IN[3]==(4|(0&255))))))))(0, 2, 8) */
		reached[7][2] = 1;
		spin_assert( !(( !( !(((((((int)now.IN[0])==(2|(((int)now.IN[1])&250)))&&(((int)now.IN[1])==(3|((((int)now.IN[2])|((int)now.IN[3]))&255))))&&(((int)now.IN[2])==(5|(((int)now.IN[1])&250))))&&(((int)now.IN[3])==(4|(0&255))))))&& !(((((((int)now.IN[0])==(2|(((int)now.IN[1])&250)))&&(((int)now.IN[1])==(3|((((int)now.IN[2])|((int)now.IN[3]))&255))))&&(((int)now.IN[2])==(5|(((int)now.IN[1])&250))))&&(((int)now.IN[3])==(4|(0&255))))))), " !(( !( !(((((IN[0]==(2|(IN[1]&250)))&&(IN[1]==(3|((IN[2]|IN[3])&255))))&&(IN[2]==(5|(IN[1]&250))))&&(IN[3]==(4|(0&255))))))&& !(((((IN[0]==(2|(IN[1]&250)))&&(IN[1]==(3|((IN[2]|IN[3])&255))))&&(IN[2]==(5|(IN[1]&250))))&&(IN[3]==(4|(0&255)))))))", II, tt, t);
		/* merge: .(goto)(0, 9, 8) */
		reached[7][9] = 1;
		;
		_m = 3; goto P999; /* 2 */
	case 9: // STATE 4 - _spin_nvr.tmp:31 - [(!(!(((((IN[0]==(2|(IN[1]&250)))&&(IN[1]==(3|((IN[2]|IN[3])&255))))&&(IN[2]==(5|(IN[1]&250))))&&(IN[3]==(4|(0&255)))))))] (0:0:0 - 1)
		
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
		reached[7][4] = 1;
		if (!( !( !(((((((int)now.IN[0])==(2|(((int)now.IN[1])&250)))&&(((int)now.IN[1])==(3|((((int)now.IN[2])|((int)now.IN[3]))&255))))&&(((int)now.IN[2])==(5|(((int)now.IN[1])&250))))&&(((int)now.IN[3])==(4|(0&255))))))))
			continue;
		_m = 3; goto P999; /* 0 */
	case 10: // STATE 11 - _spin_nvr.tmp:36 - [(!(((((IN[0]==(2|(IN[1]&250)))&&(IN[1]==(3|((IN[2]|IN[3])&255))))&&(IN[2]==(5|(IN[1]&250))))&&(IN[3]==(4|(0&255))))))] (16:0:0 - 1)
		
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
		reached[7][11] = 1;
		if (!( !(((((((int)now.IN[0])==(2|(((int)now.IN[1])&250)))&&(((int)now.IN[1])==(3|((((int)now.IN[2])|((int)now.IN[3]))&255))))&&(((int)now.IN[2])==(5|(((int)now.IN[1])&250))))&&(((int)now.IN[3])==(4|(0&255)))))))
			continue;
		/* merge: assert(!(!(((((IN[0]==(2|(IN[1]&250)))&&(IN[1]==(3|((IN[2]|IN[3])&255))))&&(IN[2]==(5|(IN[1]&250))))&&(IN[3]==(4|(0&255)))))))(0, 12, 16) */
		reached[7][12] = 1;
		spin_assert( !( !(((((((int)now.IN[0])==(2|(((int)now.IN[1])&250)))&&(((int)now.IN[1])==(3|((((int)now.IN[2])|((int)now.IN[3]))&255))))&&(((int)now.IN[2])==(5|(((int)now.IN[1])&250))))&&(((int)now.IN[3])==(4|(0&255)))))), " !( !(((((IN[0]==(2|(IN[1]&250)))&&(IN[1]==(3|((IN[2]|IN[3])&255))))&&(IN[2]==(5|(IN[1]&250))))&&(IN[3]==(4|(0&255))))))", II, tt, t);
		/* merge: .(goto)(0, 17, 16) */
		reached[7][17] = 1;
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
		reached[7][20] = 1;
		if (!delproc(1, II)) continue;
		_m = 3; goto P999; /* 0 */

		 /* CLAIM correct */
	case 12: // STATE 1 - _spin_nvr.tmp:21 - [(!((!(((((IN[0]==(2|(IN[1]&250)))&&(IN[1]==(3|((IN[2]|IN[3])&255))))&&(IN[2]==(5|(IN[1]&250))))&&(IN[3]==(4|(0&255)))))||((((IN[0]==2)&&(IN[1]==7))&&(IN[2]==7))&&(IN[3]==4)))))] (6:0:0 - 1)
		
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
		reached[6][1] = 1;
		if (!( !(( !(((((((int)now.IN[0])==(2|(((int)now.IN[1])&250)))&&(((int)now.IN[1])==(3|((((int)now.IN[2])|((int)now.IN[3]))&255))))&&(((int)now.IN[2])==(5|(((int)now.IN[1])&250))))&&(((int)now.IN[3])==(4|(0&255)))))||((((((int)now.IN[0])==2)&&(((int)now.IN[1])==7))&&(((int)now.IN[2])==7))&&(((int)now.IN[3])==4))))))
			continue;
		/* merge: assert(!(!((!(((((IN[0]==(2|(IN[1]&250)))&&(IN[1]==(3|((IN[2]|IN[3])&255))))&&(IN[2]==(5|(IN[1]&250))))&&(IN[3]==(4|(0&255)))))||((((IN[0]==2)&&(IN[1]==7))&&(IN[2]==7))&&(IN[3]==4))))))(0, 2, 6) */
		reached[6][2] = 1;
		spin_assert( !( !(( !(((((((int)now.IN[0])==(2|(((int)now.IN[1])&250)))&&(((int)now.IN[1])==(3|((((int)now.IN[2])|((int)now.IN[3]))&255))))&&(((int)now.IN[2])==(5|(((int)now.IN[1])&250))))&&(((int)now.IN[3])==(4|(0&255)))))||((((((int)now.IN[0])==2)&&(((int)now.IN[1])==7))&&(((int)now.IN[2])==7))&&(((int)now.IN[3])==4))))), " !( !(( !(((((IN[0]==(2|(IN[1]&250)))&&(IN[1]==(3|((IN[2]|IN[3])&255))))&&(IN[2]==(5|(IN[1]&250))))&&(IN[3]==(4|(0&255)))))||((((IN[0]==2)&&(IN[1]==7))&&(IN[2]==7))&&(IN[3]==4)))))", II, tt, t);
		/* merge: .(goto)(0, 7, 6) */
		reached[6][7] = 1;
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
		reached[6][10] = 1;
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
		reached[5][1] = 1;
		if (!( !( !(((int)now.shrunk)))))
			continue;
		/* merge: assert(!(!(!(shrunk))))(0, 2, 6) */
		reached[5][2] = 1;
		spin_assert( !( !( !(((int)now.shrunk)))), " !( !( !(shrunk)))", II, tt, t);
		/* merge: .(goto)(0, 7, 6) */
		reached[5][7] = 1;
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
		reached[5][10] = 1;
		if (!delproc(1, II)) continue;
		_m = 3; goto P999; /* 0 */

		 /* CLAIM sound */
	case 16: // STATE 1 - _spin_nvr.tmp:3 - [(!(!((((((IN[0]&253)!=0)||((IN[1]&248)!=0))||((IN[2]&248)!=0))||((IN[3]&251)!=0)))))] (6:0:0 - 1)
		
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
		reached[4][1] = 1;
		if (!( !( !((((((((int)now.IN[0])&253)!=0)||((((int)now.IN[1])&248)!=0))||((((int)now.IN[2])&248)!=0))||((((int)now.IN[3])&251)!=0))))))
			continue;
		/* merge: assert(!(!(!((((((IN[0]&253)!=0)||((IN[1]&248)!=0))||((IN[2]&248)!=0))||((IN[3]&251)!=0))))))(0, 2, 6) */
		reached[4][2] = 1;
		spin_assert( !( !( !((((((((int)now.IN[0])&253)!=0)||((((int)now.IN[1])&248)!=0))||((((int)now.IN[2])&248)!=0))||((((int)now.IN[3])&251)!=0))))), " !( !( !((((((IN[0]&253)!=0)||((IN[1]&248)!=0))||((IN[2]&248)!=0))||((IN[3]&251)!=0)))))", II, tt, t);
		/* merge: .(goto)(0, 7, 6) */
		reached[4][7] = 1;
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
		reached[4][10] = 1;
		if (!delproc(1, II)) continue;
		_m = 3; goto P999; /* 0 */

		 /* PROC B3 */
	case 18: // STATE 1 - model.pml:62 - [tmp = (4|(0&255))] (0:0:1 - 1)
		IfNotBlocked
		reached[3][1] = 1;
		(trpt+1)->bup.oval = ((int)((P3 *)_this)->tmp);
		((P3 *)_this)->tmp = (4|(0&255));
#ifdef VAR_RANGES
		logval("B3:tmp", ((int)((P3 *)_this)->tmp));
#endif
		;
		_m = 3; goto P999; /* 0 */
	case 19: // STATE 2 - model.pml:63 - [(((IN[3]&(255-tmp))!=0))] (11:0:3 - 1)
		IfNotBlocked
		reached[3][2] = 1;
		if (!(((((int)now.IN[3])&(255-((int)((P3 *)_this)->tmp)))!=0)))
			continue;
		/* merge: shrunk = 1(11, 3, 11) */
		reached[3][3] = 1;
		(trpt+1)->bup.ovals = grab_ints(3);
		(trpt+1)->bup.ovals[0] = ((int)now.shrunk);
		now.shrunk = 1;
#ifdef VAR_RANGES
		logval("shrunk", ((int)now.shrunk));
#endif
		;
		/* merge: .(goto)(11, 6, 11) */
		reached[3][6] = 1;
		;
		/* merge: printf('B3 recompute: IN=%d -> %d\\n',IN[3],tmp)(11, 7, 11) */
		reached[3][7] = 1;
		Printf("B3 recompute: IN=%d -> %d\n", ((int)now.IN[3]), ((int)((P3 *)_this)->tmp));
		/* merge: IN[3] = tmp(11, 8, 11) */
		reached[3][8] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.IN[3]);
		now.IN[3] = ((int)((P3 *)_this)->tmp);
#ifdef VAR_RANGES
		logval("IN[3]", ((int)now.IN[3]));
#endif
		;
		/* merge: tmp = 0(11, 9, 11) */
		reached[3][9] = 1;
		(trpt+1)->bup.ovals[2] = ((int)((P3 *)_this)->tmp);
		((P3 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B3:tmp", ((int)((P3 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 12, 11) */
		reached[3][12] = 1;
		;
		_m = 3; goto P999; /* 6 */
	case 20: // STATE 7 - model.pml:64 - [printf('B3 recompute: IN=%d -> %d\\n',IN[3],tmp)] (0:11:2 - 3)
		IfNotBlocked
		reached[3][7] = 1;
		Printf("B3 recompute: IN=%d -> %d\n", ((int)now.IN[3]), ((int)((P3 *)_this)->tmp));
		/* merge: IN[3] = tmp(11, 8, 11) */
		reached[3][8] = 1;
		(trpt+1)->bup.ovals = grab_ints(2);
		(trpt+1)->bup.ovals[0] = ((int)now.IN[3]);
		now.IN[3] = ((int)((P3 *)_this)->tmp);
#ifdef VAR_RANGES
		logval("IN[3]", ((int)now.IN[3]));
#endif
		;
		/* merge: tmp = 0(11, 9, 11) */
		reached[3][9] = 1;
		(trpt+1)->bup.ovals[1] = ((int)((P3 *)_this)->tmp);
		((P3 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B3:tmp", ((int)((P3 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 12, 11) */
		reached[3][12] = 1;
		;
		_m = 3; goto P999; /* 3 */
	case 21: // STATE 14 - model.pml:67 - [-end-] (0:0:0 - 1)
		IfNotBlocked
		reached[3][14] = 1;
		if (!delproc(1, II)) continue;
		_m = 3; goto P999; /* 0 */

		 /* PROC B2 */
	case 22: // STATE 1 - model.pml:51 - [tmp = (5|(IN[1]&250))] (0:0:1 - 1)
		IfNotBlocked
		reached[2][1] = 1;
		(trpt+1)->bup.oval = ((int)((P2 *)_this)->tmp);
		((P2 *)_this)->tmp = (5|(((int)now.IN[1])&250));
#ifdef VAR_RANGES
		logval("B2:tmp", ((int)((P2 *)_this)->tmp));
#endif
		;
		_m = 3; goto P999; /* 0 */
	case 23: // STATE 2 - model.pml:52 - [(((IN[2]&(255-tmp))!=0))] (11:0:3 - 1)
		IfNotBlocked
		reached[2][2] = 1;
		if (!(((((int)now.IN[2])&(255-((int)((P2 *)_this)->tmp)))!=0)))
			continue;
		/* merge: shrunk = 1(11, 3, 11) */
		reached[2][3] = 1;
		(trpt+1)->bup.ovals = grab_ints(3);
		(trpt+1)->bup.ovals[0] = ((int)now.shrunk);
		now.shrunk = 1;
#ifdef VAR_RANGES
		logval("shrunk", ((int)now.shrunk));
#endif
		;
		/* merge: .(goto)(11, 6, 11) */
		reached[2][6] = 1;
		;
		/* merge: printf('B2 recompute: IN=%d -> %d\\n',IN[2],tmp)(11, 7, 11) */
		reached[2][7] = 1;
		Printf("B2 recompute: IN=%d -> %d\n", ((int)now.IN[2]), ((int)((P2 *)_this)->tmp));
		/* merge: IN[2] = tmp(11, 8, 11) */
		reached[2][8] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.IN[2]);
		now.IN[2] = ((int)((P2 *)_this)->tmp);
#ifdef VAR_RANGES
		logval("IN[2]", ((int)now.IN[2]));
#endif
		;
		/* merge: tmp = 0(11, 9, 11) */
		reached[2][9] = 1;
		(trpt+1)->bup.ovals[2] = ((int)((P2 *)_this)->tmp);
		((P2 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B2:tmp", ((int)((P2 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 12, 11) */
		reached[2][12] = 1;
		;
		_m = 3; goto P999; /* 6 */
	case 24: // STATE 7 - model.pml:53 - [printf('B2 recompute: IN=%d -> %d\\n',IN[2],tmp)] (0:11:2 - 3)
		IfNotBlocked
		reached[2][7] = 1;
		Printf("B2 recompute: IN=%d -> %d\n", ((int)now.IN[2]), ((int)((P2 *)_this)->tmp));
		/* merge: IN[2] = tmp(11, 8, 11) */
		reached[2][8] = 1;
		(trpt+1)->bup.ovals = grab_ints(2);
		(trpt+1)->bup.ovals[0] = ((int)now.IN[2]);
		now.IN[2] = ((int)((P2 *)_this)->tmp);
#ifdef VAR_RANGES
		logval("IN[2]", ((int)now.IN[2]));
#endif
		;
		/* merge: tmp = 0(11, 9, 11) */
		reached[2][9] = 1;
		(trpt+1)->bup.ovals[1] = ((int)((P2 *)_this)->tmp);
		((P2 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B2:tmp", ((int)((P2 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 12, 11) */
		reached[2][12] = 1;
		;
		_m = 3; goto P999; /* 3 */
	case 25: // STATE 14 - model.pml:56 - [-end-] (0:0:0 - 1)
		IfNotBlocked
		reached[2][14] = 1;
		if (!delproc(1, II)) continue;
		_m = 3; goto P999; /* 0 */

		 /* PROC B1 */
	case 26: // STATE 1 - model.pml:40 - [tmp = (3|((IN[2]|IN[3])&255))] (0:0:1 - 1)
		IfNotBlocked
		reached[1][1] = 1;
		(trpt+1)->bup.oval = ((int)((P1 *)_this)->tmp);
		((P1 *)_this)->tmp = (3|((((int)now.IN[2])|((int)now.IN[3]))&255));
#ifdef VAR_RANGES
		logval("B1:tmp", ((int)((P1 *)_this)->tmp));
#endif
		;
		_m = 3; goto P999; /* 0 */
	case 27: // STATE 2 - model.pml:41 - [(((IN[1]&(255-tmp))!=0))] (11:0:3 - 1)
		IfNotBlocked
		reached[1][2] = 1;
		if (!(((((int)now.IN[1])&(255-((int)((P1 *)_this)->tmp)))!=0)))
			continue;
		/* merge: shrunk = 1(11, 3, 11) */
		reached[1][3] = 1;
		(trpt+1)->bup.ovals = grab_ints(3);
		(trpt+1)->bup.ovals[0] = ((int)now.shrunk);
		now.shrunk = 1;
#ifdef VAR_RANGES
		logval("shrunk", ((int)now.shrunk));
#endif
		;
		/* merge: .(goto)(11, 6, 11) */
		reached[1][6] = 1;
		;
		/* merge: printf('B1 recompute: IN=%d -> %d\\n',IN[1],tmp)(11, 7, 11) */
		reached[1][7] = 1;
		Printf("B1 recompute: IN=%d -> %d\n", ((int)now.IN[1]), ((int)((P1 *)_this)->tmp));
		/* merge: IN[1] = tmp(11, 8, 11) */
		reached[1][8] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.IN[1]);
		now.IN[1] = ((int)((P1 *)_this)->tmp);
#ifdef VAR_RANGES
		logval("IN[1]", ((int)now.IN[1]));
#endif
		;
		/* merge: tmp = 0(11, 9, 11) */
		reached[1][9] = 1;
		(trpt+1)->bup.ovals[2] = ((int)((P1 *)_this)->tmp);
		((P1 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B1:tmp", ((int)((P1 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 12, 11) */
		reached[1][12] = 1;
		;
		_m = 3; goto P999; /* 6 */
	case 28: // STATE 7 - model.pml:42 - [printf('B1 recompute: IN=%d -> %d\\n',IN[1],tmp)] (0:11:2 - 3)
		IfNotBlocked
		reached[1][7] = 1;
		Printf("B1 recompute: IN=%d -> %d\n", ((int)now.IN[1]), ((int)((P1 *)_this)->tmp));
		/* merge: IN[1] = tmp(11, 8, 11) */
		reached[1][8] = 1;
		(trpt+1)->bup.ovals = grab_ints(2);
		(trpt+1)->bup.ovals[0] = ((int)now.IN[1]);
		now.IN[1] = ((int)((P1 *)_this)->tmp);
#ifdef VAR_RANGES
		logval("IN[1]", ((int)now.IN[1]));
#endif
		;
		/* merge: tmp = 0(11, 9, 11) */
		reached[1][9] = 1;
		(trpt+1)->bup.ovals[1] = ((int)((P1 *)_this)->tmp);
		((P1 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B1:tmp", ((int)((P1 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 12, 11) */
		reached[1][12] = 1;
		;
		_m = 3; goto P999; /* 3 */
	case 29: // STATE 14 - model.pml:45 - [-end-] (0:0:0 - 1)
		IfNotBlocked
		reached[1][14] = 1;
		if (!delproc(1, II)) continue;
		_m = 3; goto P999; /* 0 */

		 /* PROC B0 */
	case 30: // STATE 1 - model.pml:29 - [tmp = (2|(IN[1]&250))] (0:0:1 - 1)
		IfNotBlocked
		reached[0][1] = 1;
		(trpt+1)->bup.oval = ((int)((P0 *)_this)->tmp);
		((P0 *)_this)->tmp = (2|(((int)now.IN[1])&250));
#ifdef VAR_RANGES
		logval("B0:tmp", ((int)((P0 *)_this)->tmp));
#endif
		;
		_m = 3; goto P999; /* 0 */
	case 31: // STATE 2 - model.pml:30 - [(((IN[0]&(255-tmp))!=0))] (11:0:3 - 1)
		IfNotBlocked
		reached[0][2] = 1;
		if (!(((((int)now.IN[0])&(255-((int)((P0 *)_this)->tmp)))!=0)))
			continue;
		/* merge: shrunk = 1(11, 3, 11) */
		reached[0][3] = 1;
		(trpt+1)->bup.ovals = grab_ints(3);
		(trpt+1)->bup.ovals[0] = ((int)now.shrunk);
		now.shrunk = 1;
#ifdef VAR_RANGES
		logval("shrunk", ((int)now.shrunk));
#endif
		;
		/* merge: .(goto)(11, 6, 11) */
		reached[0][6] = 1;
		;
		/* merge: printf('B0 recompute: IN=%d -> %d\\n',IN[0],tmp)(11, 7, 11) */
		reached[0][7] = 1;
		Printf("B0 recompute: IN=%d -> %d\n", ((int)now.IN[0]), ((int)((P0 *)_this)->tmp));
		/* merge: IN[0] = tmp(11, 8, 11) */
		reached[0][8] = 1;
		(trpt+1)->bup.ovals[1] = ((int)now.IN[0]);
		now.IN[0] = ((int)((P0 *)_this)->tmp);
#ifdef VAR_RANGES
		logval("IN[0]", ((int)now.IN[0]));
#endif
		;
		/* merge: tmp = 0(11, 9, 11) */
		reached[0][9] = 1;
		(trpt+1)->bup.ovals[2] = ((int)((P0 *)_this)->tmp);
		((P0 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B0:tmp", ((int)((P0 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 12, 11) */
		reached[0][12] = 1;
		;
		_m = 3; goto P999; /* 6 */
	case 32: // STATE 7 - model.pml:31 - [printf('B0 recompute: IN=%d -> %d\\n',IN[0],tmp)] (0:11:2 - 3)
		IfNotBlocked
		reached[0][7] = 1;
		Printf("B0 recompute: IN=%d -> %d\n", ((int)now.IN[0]), ((int)((P0 *)_this)->tmp));
		/* merge: IN[0] = tmp(11, 8, 11) */
		reached[0][8] = 1;
		(trpt+1)->bup.ovals = grab_ints(2);
		(trpt+1)->bup.ovals[0] = ((int)now.IN[0]);
		now.IN[0] = ((int)((P0 *)_this)->tmp);
#ifdef VAR_RANGES
		logval("IN[0]", ((int)now.IN[0]));
#endif
		;
		/* merge: tmp = 0(11, 9, 11) */
		reached[0][9] = 1;
		(trpt+1)->bup.ovals[1] = ((int)((P0 *)_this)->tmp);
		((P0 *)_this)->tmp = 0;
#ifdef VAR_RANGES
		logval("B0:tmp", ((int)((P0 *)_this)->tmp));
#endif
		;
		/* merge: .(goto)(0, 12, 11) */
		reached[0][12] = 1;
		;
		_m = 3; goto P999; /* 3 */
	case 33: // STATE 14 - model.pml:34 - [-end-] (0:0:0 - 1)
		IfNotBlocked
		reached[0][14] = 1;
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

