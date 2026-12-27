# 保留整条续臂的一份低费用试验

**研究推导，待复核。** 采用[运动表](../selection/pulse.md#所需的运动表)，下文 $d(p,q)$ 要取[物理开臂的条件信息](../armmotion/tube.md#条件信息及原格直臂)，$I$ 取[同网轨道的有号费用](packet.md#同时改动的代价)。两类局部替换由[等末端段替换 (3)](../pulserow/replace.md#同步替换)给出。其它费用界、续臂、有限性、直臂上界及几何各项见[单侧费用](../screening/rail.md)、[交叉增量](../armmotion/balance.md)、[平带下界](../screening/strip.md)、[实际运动臂](../armmotion/tube.md)和[有限切口](../armmotion/finite.md)。以下不要求 W，不要求在同一半径上把物理直臂费用认成原格读数的极限。

## 结论

固定半径 $R>0$，$a=2R$，$h>0$ 为物理步长。写
$$
       q_R(v)=e_{S_{\log R}P}(v/R)/v,\quad
       \alpha_R=q_R(0+),\qquad z_R=Z_P(2R).
$$
采用[周期参数](../armmotion/period.md#条件及结论) $\tau=\epsilon/4,\ \eta=\epsilon/(2-\epsilon),\ 0<\epsilon\le1/8$。沿用[多片改动](packet.md)的 $w_n=X^nY^{2n}X^n$、$T=nh$、$(g,K)$。记 $p=X^n,\ r=Y^{2n}X^n$，$M_p$ 为 $p$ 的末端运动，$\mathcal D_R$ 为起点盘代数。取
$$
 \begin{aligned}
     A&=\mathcal D_R\vee R(p),\quad D=M_p\mathcal D_R,
      \quad Y_*=M_p R(r),\\
     X_*&=V_K\vee Z,\qquad W_*=X_*\vee Y_* .
 \end{aligned}
$$
这里 $Y_*$ 为后面三段时长 $3T$ 的整条右臂，$Z$ 为两头尾部。给定 $B>0$ 及 $f$，其中 $f$ 非负，支在 $[-B,B]$，高至多 $R/8$，Lipschitz 常数至多一，写
$$
       f_i(x)=f(x-x_+(ih)),\qquad
       b_i=c(U_g,U_{g+f_i};W_*).
$$
在 $n$ 充分大、$n/3\le i\le2n/3$ 时，有
$$
       [U_{g+f_i},W_*]=0,\qquad
                        (U_g\vee W_*)'=A.                           \tag{1}
$$
若 $h/R$ 充分小，则
$$
 \boxed{\begin{aligned}
  &\limsup_{n\to\infty,\ 2\mid n}
       \min_{n/3\le i\le 2n/3} b_i\\
  &\quad\le C(B+h)\left(
     q_R(4h)-z_R+6[q_R(4h)-q_R(8h)]
            +\frac{C'}R\left(\frac h{R\epsilon}+\sqrt\epsilon\right)
                 \right).
 \end{aligned}}                                                     \tag{2}
$$
特别当 $\alpha_R=z_R$，取 $\epsilon=(h/R)^{2/3}$，小括号至多为 $C R^{-1}(h/R)^\gamma$，$\gamma=\log_2(7/6)$。可以先定 $h,\epsilon$ 再任意增大 $n$。所选一枚标记的试验端是整份 $W_*$，没有把后继臂换成有限的一列小段。

## 整个周期中的一次切口

对正偶数 $n$ 用[周期中的短词 (2)–(6)](../selection/pulse.md#从周期中取出短词)，设 $P_0=XYYX$。对所有 $M\ge1$，
$$
 \begin{aligned}
    M d(p,r)&\le M C(w_n)\le C(w_n^M)\\
         &\le nM e_{S_{\log R}P}(4h/R)+nM J(P_0)+I(w_n^M).
 \end{aligned}
$$
前两步只用非负、超可加。因此与[同向词的估计 (1)](../screening/repeat.md#每一步的极限费用)一样，先令 $M\to\infty$，再令偶数 $n\to\infty$，得到
$$
  \limsup_{2\mid n,\ n\to\infty}\frac{d(p,r)}{4nh}
        \le q_R(4h)-z_R+6[q_R(4h)-q_R(8h)]
              +\frac{C}R\left(\frac h{R\epsilon}+\sqrt\epsilon\right).
                                                                    \tag{3}
$$
这里用了同页[物理单位的换算](../screening/repeat.md#物理单位)。两端的固定费用由 $M$ 除去。保留的是 $C(w_n)$ 内**首段与所有后继**之间的一刀。故无需在带改动的词上再证明新的周期恒等式。

## 位置及对易

取一份如[多片改动](packet.md)的 $F$。只须证明 $U_{g+F}$ 同 $D,Y_*$ 对易。对 $X_*$ 的对易已由全轨间隔。取 $D$ 的开盘发展或 $Y_*$ 的开臂中一点 $(q,x,v)$。有 $0<q<a$，且
$$
     x\ \ge\ T+(R-q)b(T)-\sqrt{q(a-q)},\qquad
     E(u)=v+(x-u)^2/q-g(u)\ \ge0
                          \quad(u\in\mathbb R).                     \tag{4}
$$
第一项由[末盘及右臂的投影](../armmotion/tube.md#任意字的两种读法)。第二项是整管的上轨条件。右臂直接在全图中切出。末盘可把首段从末端逆读，故整段开区包含末盘，再用首段与全管的拼接。这里用的是所引图论证中的开区包含，具体地，子片在同图上时其因果影在子片内部，换成同边界的图时整个开区不变。

若 $u\in[T/2,3T/2+T/16]$，写 $u=x_+(s)$，则 $0\le s\le 7T/8$ 于充分大的 $n$ 成立，因为 $x_+(s)=(2-\epsilon)s+O(h)$ 在首段上。按 $g'(u)=2b(s)$ 及 $R\operatorname{Lip}(b)\le1-\eta$，
$$
       q E'(u)/2=u-x-q b(s)
           \le -(T-s)-(R-q)(b(T)-b(s))+R
           \le -\eta T/8+R .
$$
若 $u\in\operatorname{supp} F$，积分到 $u+T/16$，用 (4) 得 $E(u)>a/16$，只需 $T$ 充分大。其余处未改动，故由两段平方配方，$U_{g+F}$ 与这两片对易。这给出了[末盘及续臂的余量](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Modular/Table/Tile/Layout.lean#L118)。

## 由末盘回收整段

令 $P_0^*=U_g,\ Q=U_{g+F}$，以及 $d_Y(H)=(H\vee Y_*)'$。由[整管 (4)–(6)](../armmotion/tube.md#水平字的带帽轨道)、[带帽对偶 (1)](../pulserow/capped.md)和[有限性](../armmotion/finite.md)，
$$
 \begin{gathered}
   D\subset A,\quad [A,Y_*]=0,\qquad
   d_Y(A)=P_0^*\vee X_*,\qquad d_Y^2(D)=D,\\
                         c(D,A;Y_*)=d(p,r)<\infty .
 \end{gathered}
$$
于是[单向对偶与相对闭性 (2)、(5)](../pulserow/complement.md#有限费用传递相对闭性)给
$$
      d_Y^2(A)=A,\qquad
                    c(d_Y(A),d_Y(D);Y_*)\le d(p,r) .
$$
首项即 (1) 的回收。由 $Q\vee X_*\subset d_Y(D)$ 和[测试端分解 (3)](../armmotion/balance.md#增加一片对易代数时的恒等式)，
$$
 \begin{aligned}
       c(P_0^*,Q;W_*)
        &= c(P_0^*,Q;X_*)+c(P_0^*\vee X_*,Q\vee X_*;Y_*)\\
        &\le I(g+F,K)-I(g,K)+d(p,r).
 \end{aligned}                                                      \tag{5}
$$
实际用到 $X_*$ 和 $Y_*$ 间的对易，因 $X_*\subset d_Y(A)$ 即有。该式是 [Ising 的额外臂计费](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Modular/Table/Tile/Expense.lean#L58)，右端未换成新词的总费用。

## 多份标记

以 $\lceil 2B/h\rceil+1$ 为整数步距，在 $[n/3,2n/3]$ 的整数中从左向右取 $i$，得集合 $J_n$。有 $|J_n|\ge c\,nh/(B+h)$ 对固定 $h,B$ 及充分大 $n$ 成立。由 $x_+(ih)=(2-\epsilon)ih$ 及步距，$F=\sum_{i\in J_n}f_i$ 符合[同时改动](packet.md)的全部条件。按[光向增量的单调性 (3)](../screening/rail.md#光向增量的单调性)，从左向右加入各 $f_i$ 时，每份费用不少于直接把该份加到 $g$。由同一 $W_*$ 的链式，
$$
                    \sum_{i\in J_n} b_i\le c(P_0^*,Q;W_*).
$$
$W_*$ 为物理开集代数，适用[共同的内矩阵](../screening/matrix.md)，没有对 $i$ 改换测试端。合并 (3)、(5) 及[多片费用 (1)](packet.md)，取一枚最小者得 (2)。最后的幂次用[有限臂递推 (7)](../selection/pulse.md#幂次下界和全时间窗)下界 $q_R(8h)$，及 $q_R(4h)\le\alpha_R$。
