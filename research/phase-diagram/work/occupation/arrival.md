# 真桥首次到达时赋权，比较步数、访问点数和实际时间

研究推导，待复核。任意有限零场铁磁球面图，$N\ge2$，度数和耦合有统一上界。先给定各点实际平方半径 $0<q_i\le1$。取固定条数的[指定配对普通桥](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#普通链的绝对时间)，可混合非负端窗，按其总质量归一。选其中一条先读，也可取按顺序读出的前若干条作为整体。以下各数只计这部分，余下的桥继续计入原联合权。

设 $L_i$ 为到访 $i$ 的次数，计每次停留，含起终点和重复访问，零步链只计一次。$I_i=\mathbf1_{L_i>0}$，$T_i$ 为实际总时间。在首次到达 $i$ 而未读本次停留时可指定任意非负权 $v_i$，可用此前实走的步列和时间，到达后该点的权就固定。未到达时取零。写
$$
          B=\sum_i v_i L_i,\qquad
          V=\sum_i v_i I_i,\qquad
          T=\sum_i v_i T_i/q_i .
$$
对于任意固定 $1\le p<\infty$ 有
$$
       \boxed{\qquad
            \|T\|_p\le\|V\|_p\le\|B\|_p\le C_p\|T\|_p .
          \qquad}                                                   \tag{1}
$$
还有不损小概率的截断比较，对任意 $a>0$ 有
$$
        \boxed{\qquad
          \mathbb E\min(B,a)\asymp\mathbb E\min(V,a)
                          \asymp\mathbb E\min(T,a).
         \qquad}                                                    \tag{2}
$$
特别对同一场地上的非负衰减，步数与时间给出的 $1-e^{-B}$、$1-e^{-T}$ 平均可比。常数只读分量数、桥数、固定阶与上述图参数界。不允许依据整桥读完后的筛选再对任意条件律使用。

## 在首次到达处的两个条件界

将第 $i$ 处首次到达前已读的资料连同本次到达的位置记为 $\mathcal F_{\tau_i}$。未到达时停在全过程末端。可先固定外端及各条桥的方向。给定一个真前缀后，未完的一条以当前点为起点，连同全部未读指定配对正是同一余图上的指定桥组，由[绝对时间密度 (4)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#普通链的绝对时间)的配分比约消。首次到达时该点仍有原始的 $q_i$。记 $t_i$ 为本次停留，未到达记零。对每个固定 $k<\infty$，
$$
       \mathbb E[L_i^k\mid\mathcal F_{\tau_i}]\le C_k I_i,\qquad
       \mathbb E[t_i/q_i\mid\mathcal F_{\tau_i}]\ge c I_i .          \tag{3}
$$
第一项用[指定配对的单边重数 (1)–(2)](../../../ising-to-o-n/work/non-gaussianity/reconnect/edgecount.md#结论)于余图。新半径可吸入边强和外腿，所有尚余到访数至多为总入射副本数加固定个端头。这也是[逐次接纳](../../../ising-to-o-n/work/non-gaussianity/fock/retune.md#在到达步改变尚未读取的律)只选一点的情形。给定余图的离散配对后，每个接合的相对时间均值为 $1/(N/2+d_i)$，$d_i$ 是该点余图的全部接合数，包含真空。它的一阶矩同样有界，故 Jensen 给出第二项。无需给整条步列上的最大度数付对数。

## 对任意权的合并

$p=1$ 时对 (3) 乘 $v_i$ 后相加即可。取 $1<p<\infty$，$p'=p/(p-1)$。对非负测试 $Y$ 令 $Y^*=\sup_n\mathbb E[Y\mid\mathcal F_n]$，其中 $\mathcal F_n$ 是按到达次序的过滤。取 $1<q<p'$，由条件 Hölder 和 (3)，
$$
    \mathbb E[B Y]
       \le C_q\,\mathbb E[V ((Y^q)^*)^{1/q}]
       \le C_{p,q}\|V\|_p\|Y\|_{p'} .
$$
后一步用 Doob 最大不等式，取指数 $p'/q$。反过来
$$
    \mathbb E[VY]
       =\sum_i\mathbb E[v_i I_i\mathbb E(Y\mid\mathcal F_{\tau_i})]
       \le C\sum_i\mathbb E[v_i(t_i/q_i)\mathbb E(Y\mid\mathcal F_{\tau_i})]
       \le C\mathbb E[T Y^*] .
$$
再用一次 Doob 及对偶得 (1)。各式可先截断权再单调取极限。

为证 (2)，依次在新到达的点用余下预算把 $v_i$ 截至 $\widetilde v_i$，使累计新权不超过 $a$，用满即停止。新权仍满足 (3) 所需的可测性。加波浪的三数满足
$$
        \widetilde V=\min(V,a),\quad
        \widetilde T\le\min(T,a),\quad
                         \min(B,a)\le\widetilde B .
$$
末式因为若用满则 $\widetilde B\ge a$，否则没有截断。对新权用 (1) 的一次矩即得 (2)。对 (2) 再按 $a$ 积分也给 $0<p<1$ 的 $p$ 次矩比较。
