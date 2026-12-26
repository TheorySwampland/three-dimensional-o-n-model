# 倾斜柱中割面净荷的负实零点与小能隙

采用[倾斜柱](tilt.md)的临界全格距假设。$R$ 是标准柱相对角曲率的纪录半径，$T=\mathcal T_R\to\infty$。同一自由横截面先取时间无穷。令 $h>0$，$t=h R^3a_R$，下文允许
$$
                  D=tT^\theta=o(T),\qquad L=\sqrt{D/T}.
$$
例如 $t=1$ 给 $L=T^{-(1-\theta)/2}$。本页把[微小次能隙](tilt.md#平均荷与能隙)定位到割面上一个整荷读数的过零处，并把过零与化学势增压定量联系起来。

## 割面读数

把[传递位置](../../large-charge/growth.md#两个传递位置)移到时间键中点。令 $b_v$ 为此处在化学势 $v$、纵场 $h$ 的单位首向量，取正的 Fourier 坐标。中点传递与原层传递有相同非零谱。记归一化后的能级 $0=m_0(v)<m_1(v)\le m_2(v)\le\cdots$，按重数计。下面只用
$$
 F_v(z)=\langle b_v,z^Q b_v\rangle
          =\mathbb E_{v,h}z^{q_0}\qquad(z\ne0),
$$
即任选一个时间割面的净荷 $q_0$ 在真实平稳整数流中的 Laurent 母函数。$F_v(-1)$ 直接读净荷的奇偶差。设
$$
      J(v)=\partial_v W(v,h)=\mathbb E q_0,\qquad
      V(v)=\operatorname{Var} q_0.
$$
$F_v$ 在 $\mathbb C\setminus\{0\}$ 全纯，零点全在负实轴。定义 $n(v,u)$ 为闭曲线 $F_v(e^{u+\mathrm i\phi})$，$0\le\phi\le 2\pi$，关于原点的绕数。若恰有零点，按增大 $u$ 一侧的极限定义。即使在正整数荷的范围内，$n$ 也要保留绕数的正负号。$v\mapsto n(v,u)$ 不减，其跃升测度记为 $d_v n(v,u)$。

## 结论

给定固定 $U>0$，取充分大的固定 $b$。在 $0\le v\le b/R$ 上对全部 $|u|\le U$，
$$
 \boxed{\quad
  R\int_0^{b/R} n(v,u)\,dv
       = R W(b/R,0)+O_U(\sqrt{D T}),\qquad
             R W(b/R,0)\asymp T .
 \quad}                                                             \tag{1}
$$
故在一个**实**反向缝上计算的绕数 $n(v,0)$ 已经可以读出此处零纵场的化学势增压主项。

存在同一个区间 $I_R\subset[0,b/R]$，所有 $v\in I_R$ 均有 $J(v)\asymp T$，且对每个 $|u|\le U$，
$$
                        \int_{I_R} d_v n(v,u)\ge c T.               \tag{2}
$$
每次跃升都发生在 $F_v(-e^u)=0$ 的位置。按 $v$ 变化时不计停留，只计穿过的净次数。事实上在给定 $u$ 的有界 $v$ 区间上只有有限个零点位置。

给定 $0<\epsilon<1$，可固定 $C_\epsilon$ 使除去 $[-U,U]$ 中长度至多 $2\epsilon U$ 的集合，余下每个 $u$ 都有
$$
    \boxed{\quad
          \int_{I_R}\mathbf1_{\{R m_1(v)\le C_\epsilon L\}}
                                \,d_v n(v,u)\ge c T/2 .
      \quad}                                                         \tag{3}
$$
即使许多荷根在同一位置越过，也有
$$
 \boxed{\qquad
  \sum_{\substack{v\in I_R:\ F_v(-e^u)=0}}
     \#\{k\ge1:R m_k(v)\le C'_\epsilon L\}
        \ \ge\ c'\frac{T}{1+\sqrt{D T}} .
  \qquad}                                                           \tag{4}
$$
和只取互不相同的 $v$，每一项读这一化学势下的全部非首能级。特别当 $t=1$ 时，右端至少为 $c' T^{(1-\theta)/2}$。式 (2) 包括 $u=0$，而 (3)、(4) 还没有定位到这个预定半径。

## 绕数的有限图比较

先用[有限割面稳定多项式](../../large-charge/interface.md)逼近，时间两端取自由。净荷律是某个固定整数 $d$ 加独立 Bernoulli 变量和的律。记成功概率为 $p_i$。则
$$
      n(v,u)=d+\sum_i\mathbf1_{\{p_i\ge(1+e^u)^{-1}\}}.
$$
确实每个因子 $1-p_i+p_i z$ 只有一枚非正实根。由[各割面实根的单调移动](../../large-charge/crossing.md#割面净荷的实根怎样随另一层偏移移动)，按序的 $p_i$ 随 $v$ 不减。给选定割面自己加 $v'-v$ 的偏移恰把根乘以 $e^{-(v'-v)}$，其余割面的增加只会使根继续向零移动，故
$$
  n(v',u)\ge n(v,u+v'-v)\qquad(v'>v).
$$
此处母函数的约定是正偏移偏向正荷。写 $w(u)=e^u/(1+e^u)^2$，直接逐因子求和还有
$$
 \begin{aligned}
 |n(v,u)-J(v)|&\le (1+e^{|u|})V(v),\\
 \int_\mathbb R w(u)[n(v',u)-n(v,u)]\,du&=J(v')-J(v).
 \end{aligned}                                                       \tag{5}
$$
第一式因 $|p-\mathbf1_{p\ge (1+e^u)^{-1}}|\le(1+e^{|u|})p(1-p)$。

先去稳定逼近，再增时间长度，固定横截面。由时间卷积 Fourier 系数的阶乘尾和首投影收敛，$F_v$ 在穿孔平面的复紧集上一致收敛，所有固定实指数矩均收敛。零点位置性质由 Hurwitz 得到。对无零点圆周，绕数在充分近的逼近中相等。对给定端点 $v,v'$，可先在不逢根的 $u$ 使用比较，再从上方取极限，故绕数单调及 (5) 第一式保留。第二式只取非负增量，用 Fatou 即有
$$
       \boxed{\quad \int_{-U}^U w(u)\,d_v n(v,u)\,du
                                  \le J'(v)\,dv .\quad}            \tag{6}
$$
这里先在任意紧 $v$ 区间作端点差，端点处恰逢根的 $u$ 是零测集，再取区间所生成的测度。

为说明 (6) 左侧的计数意义，考虑固定 $v$ 处半径 $e^u$ 上重数为 $d_0$ 的零点。附近小环带内恰保留 $d_0$ 枚根，这是 $v$ 连续变化下的辐角原理，首向量的连续性由正场下首值单重得到。由 $n(v',u)\ge n(v,u+v'-v)$，对该 $v$ 两侧的足够近点，这一组根的绕数增量恰为 $d_0$，没有根能在原半径停留。无零点处绕数局部不变。于是给定 $u$ 后在紧 $v$ 区间上只有有限次跃升，并且在跃升处
$$
                    d_0 w(u)\le V(v).                              \tag{7}
$$
最后一步由逼近中邻近负实根对应的 $p_i(1-p_i)$ 趋于 $w(u)$。

## 读回压强

由[倾斜磁窗与平均荷](tilt.md)，在任意固定 $b$ 下
$$
  0\le J(v)\le C_b T,\quad
  0\le S(v):=h\partial_h W(v,h)\le C_b D/R ,\qquad
  0\le W(v,h)-W(v,0)\le S(v).
$$
由[精确谱矩](../../large-charge/speed.md#精确谱矩)，有
$$
        m_1(v)^2 J'(v)\le S(v),\qquad
                        2 V(v)^2\le S(v) J'(v).                    \tag{8}
$$
后式是 Cauchy，使用
$4\sinh^2(E/2)\coth^2(E/2)=4\cosh^2(E/2)\ge 4$，常数二已足够。因此
$$
            \int_0^{b/R} V(v)^2\,dv\le C_b D T/R .
$$
将 (5) 第一式积分，误差至多 $C_{b,U}\sqrt{D T}/R$。用 $W(0,0)=0$ 及场增压至多 $C_b D/R$ 得 (1)。对所有充分大的 $b$ 有 $R W(b/R,0)\asymp T$，是由[原截面线性荷能量](../../lee/spectrum.md)和[联合增压上界](tilt.md)得到。

固定 $a$ 使 $W(a/R,0)\ge c T/R$。$W(v,h)-W(0,h)$ 随 $h$ 不减，故 $J(a/R)\ge c T/a$，而 $J(2a/R)\le C_a T$。按上述[平均荷取谱](tilt.md#平均荷与能隙)选充分大的固定 $b$，使 $J(b/(2R))\ge(C_a+1)T$。在 $[a/R,2a/R]$ 和 $[b/(2R),b/R]$ 各取一点使 $V\le C_b\sqrt{D T}$，两点之间作为 $I_R$。两处的 $J$ 差至少 $T$，故 (5) 与 $D=o(T)$ 给出 (2)。

## 越过小能隙的根数

把 (6) 乘以 $(R m_1)^2$，用 (8)，有
$$
   \int_{-U}^U w(u) \int_{I_R}(R m_1(v))^2\,d_v n(v,u)\,du
           \le R^2\int_{I_R} S(v)\,dv \le C_b D .
$$
$w$ 在固定区间上严格离开零，故由 Markov 不等式可得 (3)。

固定 (3) 所计的一次重数 $d_0$ 的跃升。置 $B=1+\sqrt{D T}$。当 $d_0\le C_1 B$，已知第一能隙足够小，该点就有至少 $d_0/(C_1 B)$ 个满足要求的激发。若 $d_0>C_1 B$，由 (7) 得 $V\ge c_U d_0$，用[线性能级上界 (1)](../../large-charge/grid.md#结论)，对 $1\le k\le c_U' d_0/B$ 有
$$
            1-e^{-m_k(v)}\le C k S/V\le C_U D/(R B)\le C_U L/R .
$$
选 $C_1$ 充分大，计入整数取整仍保留至少 $c_U''d_0/B$ 个。各处相加即为 (4)。

这些过零条件是有限柱上的必要后果。尚未从二点标度或整带磁窗界得到过零次数的反向上界。
