# 内外三条指定桥的交叉质量

**研究推导，待复核。** 在[同一末图的两个起点](../newton/terminal.md)中，可以直接在末图上再开一条去内窗的桥和另一条从外窗去内窗的桥。两条按同表读取。若外二荷太小，这个量不能比内外混合磁配分里第三阶的占比更小。证明只用有限图的两荷稳定性。这里先保留这一占比，不假设两尺度之间有统一的四点下界。

## 有限图

取有限零场铁磁球面图，$N\ge2$，半径可变。沿用两根实色各乘 $\sqrt2$ 后 $z=(X+\mathrm iY)/\sqrt2$ 的单位。非负窗 $w,F,W$，令
$$
       c=V(F,W)>0,\qquad g=V(F,F),\qquad h=V(w,W)>0 .
$$
记普通桥共表的未归一质量为 $R(a,b;d,e;\ldots)$，一对端窗写在相邻两个位置，记
$$
 \begin{gathered}
   A=R(w,W;w,W),\qquad B=R(w,W;w,F),\qquad
                  D=R(w,F;w,F),\\
   M=R(w,W;w,W;F,F),\qquad
       T=R(w,W;w,F;W,F),\qquad
             q_3=\frac{R(F,W;F,W;F,W)}{c^3}.
 \end{gathered}
$$
特别 $A=\tfrac12\langle z_w^2\bar z_W^2\rangle$，$B,D$ 同理。定义初图混合磁配分的根参数 $\lambda_1\ge\lambda_2\ge\cdots\ge0$ 如下，
$$
   \left\langle e^{s z_F+\bar z_W}\right\rangle
                    =e^{d s}\prod_j(1+\lambda_j s),
       \qquad d+\sum_j\lambda_j=c.
$$
令 $\kappa=1-(\lambda_1+\lambda_2)/c$。则
$$
 \boxed{\begin{aligned}
      &2B c\,\kappa\ \le M+2T,\\
      &M\le C\sqrt{A(A g^2+B c g+D c^2)},\\
      &1\ge\kappa\ge q_3/3.
 \end{aligned}}                                                     \tag{1}
$$
第二行常数为绝对常数。特别在 $D c\lesssim B g$ 下，有
$$
                    T\ge Bc\,\kappa-
                        C\sqrt{A g(A g+B c)}.                      \tag{2}
$$
第一行甚至可将 $\kappa$ 换成 $R(w,W;w,W;F,W)/(Ac)$。若混合磁矩有 $R(F,W;F,W)/c^2\to1$，则 $\kappa\to1$，不需要 $c$ 绝对值的下界。

## 先插入两根同号弱端

记
$$
                 P(s,t)=\langle z_w^2
                                  e^{s z_F+\bar z_{W+tF}}\rangle .
$$
在 $t\ge0$ 时系数非负，读原点及一次项有
$$
   \begin{aligned}
        P(0,t)&= A+2Bt+D t^2,\\
        [s]P(s,t)&=R(w,W;w,W;F,W)+(M+2T)t+O(t^2).
   \end{aligned}
$$
用[正负荷源的符号](meeting.md#反号腿与有限图比较)在先插两枚 $z_w$ 后比较 $s,t$，异号对数混合导数非负。常数项 $A$ 正，故
$$
                   M+2T\ \ge\
                  \frac{2B}A R(w,W;w,W;F,W).
$$
沿 $z_F,\bar z_W$ 两根非负方向同时加同一磁源 $x$，未插入配分正是上述初图混合磁配分在 $s=x^2$ 的值。依次插两次 $z_w$，每步原点阶数增一，见[正荷源交错](interlace.md#一边沿正荷源交错)。除去 $A x^2$ 以后得到 $P(x^2,0)/A$。根参数和最多失去前两项，指数因子不变，给出 (1) 第一行。相同论证也给和的上界。

初图 $s^3$ 系数为 $R(F,W;F,W;F,W)/6$。在根乘积中把指数先用许多相同小参数逼近。三枚必有至少一枚不在前二，故该系数至多 $(c-\lambda_1-\lambda_2)c^2/2$，得到 (1) 末行。另外 $\sum_j\lambda_j^2=c^2-R(F,W;F,W)$，故所述混合磁矩条件确实足够。

## 不能把余图的内窗方差任意放大

对每个 $t>0$，刚才的根交错也可把 $W$ 换成 $W+tF$。因此
$$
        [s^2]P(s,t)\le\tfrac12(A+2Bt+D t^2)(c+t g)^2 .
$$
左侧关于 $t$ 的系数亦非负，取 $t=c/g$ 即得
$$
       [s^2 t^2]P(s,t)\lesssim A g^2+B c g+D c^2.
$$
其中保留两根 $w$ 接向 $W$ 的配法，
$$
    [s^2t^2]P(s,t)\ge
          \tfrac12 R(w,W;w,W;F,F;F,F)
              \ge\tfrac16\int V_p(F,F)^2 d\Pi_{wW,wW}.
$$
$p$ 为前两条桥走完以后的表。最后一步在 $p$ 上用两条同窗共表等于单色四次矩的三分之一。因为 $M=\int V_p(F,F)d\Pi_{wW,wW}$，Cauchy 得 (1) 第二行。

## 一切阶数与对数费用

定义 $q_2=R(F,W;F,W)/c^2$，它严格为正，因为 $V(F,W)>0$。实际上
$$
 \boxed{\quad
      \kappa\ge \frac{q_3}{3q_2},\qquad
      M\lesssim A g(1+\log L),\qquad
      L=1+\frac{2Bc}{Ag}+\frac{D c^2}{Ag^2}.
        \quad}                                                      \tag{3}
$$
第一式只需将 (1) 中的三枚根求和先选一枚不在前二的根，另两枚按 $s^2$ 的真实系数求和。第二式利用同一交错，对任意 $k\ge1$ 和 $t>0$ 都有
$$
 \begin{aligned}
       [s^k]P(s,t)&\le (A+2Bt+Dt^2)(c+t g)^k/k!,\\
       [s^kt^k]P(s,t)&\ge \frac1{k!(2k-1)!!}
                          \int V_p(F,F)^k\,d\Pi_{wW,wW}.
 \end{aligned}
$$
确实在第二行的系数中保留两枚 $w$ 都接 $W$。另 $k$ 条 $F$ 自配共表的质量为 $\langle X_F^{2k}\rangle_p/(2k-1)!!$，由 Jensen 即得。取 $t=c/g$，得到
$$
         \frac1A\int V_p(F,F)^k\,d\Pi_{wW,wW}
                    \le L (2k-1)!! (2g)^k .
$$
取 $k=\lceil1+\log L\rceil$ 用 Hölder，便得到 (3)。以上只用确定非负窗与零场。一般 $N$ 下用的是两种荷源的[稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)。[D’Ambrosio 推论 1.4(b)](https://hexagonmath.org/pdf/2612.05780v1#page=2) 的单实轴偶累积量符号不直接比较这里的两组源和指定配法。

## 把三条桥读成一次标记

取 $w$ 为格点，$\Pi_{FW,FW}$ 为两条 $F$ 到 $W$ 的共表，$T^1_w$ 为第一条在 $w$ 的实际停留。由[时间切口](../traceaxis/active.md#普通链的绝对时间)，
$$
   T=\int T^1_w\, d\Pi_{FW,FW},\qquad
   B=\int T^1_w\, d\Pi_{FW}.
$$
这里接回的是一枚 $w$ 到 $F$ 和一枚 $w$ 到 $W$，另一条 $F$ 到 $W$ 仍在同表中。因而对任意格点非负表 $m$，
$$
  \boxed{\qquad
     \mathbb E_{FW,FW} T^1(m)
      \ge \frac{q_3}{3q_2^2}\,\mathbb E_{FW} T^1(m)
             -\frac{C g}{q_2c^2}\sum_w m_w A_w(1+\log L_w).
         \qquad}                                                    \tag{4}
$$
两边的期望各按桥表质量归一，$T^1(m)=\sum m_w T^1_w$。下标 $w$ 指用该格点作窗，取各点与两窗都连通。式 (4) 直接由 (1)、(3) 相加得到。此式未要求 $q_2,c$ 一致离零。若 $W$ 是任意正窗，不能把 $T$ 中两枚 $W$ 的位置也合为一枚停留。
