# 任意位置的横色重叠与两个矩阵范数

**有限图推导，待复核。** 采用[纵向记录后横色重叠](stable.md)的同一条件模型及 $K,S$，置 $M=\|K\|_{\rm op}$。若有负权仍以逐点取模的系数计算 $K$。存在绝对常数 $c,C>0$，使
$$
      \boxed{\quad M S^2\le c
              \quad\Longrightarrow\quad
         \log E e^{\,U\cdot U'}\le C S^2 .\quad}                    \tag{1}
$$
这允许 $S$ 本身趋于无穷，位置无需分层。若 $K$ 是 $n$ 个同阶谱值的标量阵，(1) 在谱值为小固定倍 $n^{-1/3}$ 时仍适用。若另有几何上可和的分带比较，可用[分带上盖](../aperture/bands.md)。本页未由 $M$ 小这一条条件推出同一结论。

## 单列到整个矩阵

沿用上游[两份样本与交换矩阵](stable.md#只看一条迹) $B,D(t),\tau(t)$。取
$$
                     s(t)=\|D(t)\|_{\rm HS},\qquad
                     m(t)=\|D(t)\|_{\rm op}.
$$
$D$ 逐项非负且半正定。初值是 $s(0)=\sqrt2 S,\ m(0)=M,\ \tau(0)=0$。用下标 $\bar a$ 表与 $a$ 在另一副本的配对指标，$t_a=D_{a\bar a}\ge0$，其中 $a$ 可遍历两份全表，因此 $\sum_a t_a=2\tau$。

保留[四方向根号界 (2)](stable.md#四枚横色)全部一次项。对非负的 $p,q,r$，有
$$
       (\sqrt p+\sqrt q+\sqrt r)^2-p
                  \le2(q+r)+2\sqrt{p q}+2\sqrt{p r}.
$$
在求协方差导数时，第一种配对 $p=D_{ij}D_{a\bar a}$ 正好扣去。于是
$$
       D'_{ij}\le C (D B D)_{ij}+C R_{ij},
          \qquad R_{ij}=
              \sum_a\sqrt{t_a D_{ij}D_{ia}D_{j\bar a}} .            \tag{2}
$$
特别
$$
    \sum_i R_{i\bar i}
      =\sum_{i,a}\sqrt{t_i t_a}\,D_{ia}
                        \le2m\tau                                   \tag{3}
$$
因两副本可交换，$D_{\bar i\bar a}=D_{ia}$。为控制整张 $R$ 的平方和，对 $a,b$ 写 $v_{ab}(i)=\sqrt{D_{ia}D_{ib}}$。则
$$
 \begin{aligned}
   \|R\|_{\rm HS}^2
       &=\sum_{a,b}\sqrt{t_a t_b}\ v_{ab}^{\mathsf T}
                                      D v_{\bar a\bar b}\\
       &\le m\sum_{a,b}\sqrt{t_a t_b}(D^2)_{ab}
           \le 2m^3\tau .
 \end{aligned}                                                       \tag{4}
$$
第一步把两次求和全部展开，第二步使用
$\|v_{ab}\|^2=\|v_{\bar a\bar b}\|^2=(D^2)_{ab}$。

## 闭合

由 (2)–(4) 及非负矩阵乘法，
$$
 \begin{aligned}
       \tau'&\le C(s^2+m\tau),\\
       s(t)&\le s(0)+C\int_0^t(m s+m^{3/2}\sqrt\tau)\,du,\\
       m(t)&\le M+C\int_0^t(m^2+m^{3/2}\sqrt\tau)\,du .
 \end{aligned}                                                       \tag{5}
$$
后两式先逐项积分 (2)，再对两个非负矩阵用范数的逐项单调性；不需要 $D'$ 逐项非负。第一式用
$\operatorname{Tr}(B D B D)\le s^2$。
可设 $M>0$。只要 $m\le2M$ 于 $[0,t]$，且 $t\le1$，就有
$\tau(u)\le C_1\sup_{[0,u]}s^2$，因为 $M^3\le M S^2\le c$。第二式再给 $\sup_{[0,t]} s\le C_2 S$，
$\sup_{[0,t]}\tau\le C_3 S^2$。由末式得
$$
           \sup_{[0,t]}m
                   \le M\big(1+C_4(M+\sqrt M S)\big).
$$
统一取小 $c$ 使括号至多为 $3/2$，由连续性到达 $t=1$。对 $\tau$ 积分，得 (1)。同[正负密度矩](stable.md#两类输出)对每个预定的幂也成立，只须将 $c$ 再依次数缩小。特别 $S$ 发散时，额外条件相当于 $M\lesssim S^{-2}$，常数须充分小。

## 分块的另一种算子条件

将 $K$ 的指标任意分块为 $I_a$，定义实对称逐项非负矩阵
$$
                 H_{ab}=\sqrt{\|K_{I_a,I_b}\|_{\rm HS}}.
$$
这里是把每个块的 Hilbert–Schmidt 范数再开平方。还有
$$
 \boxed{\quad \|H\|_{\rm op}\le c_1
       \quad\Longrightarrow\quad
                 \log E e^{U\cdot U'}\le C_1\|K\|_{\rm HS}^2 ,
       \quad}                                                       \tag{6}
$$
$c_1,C_1$ 为绝对常数。左端不一定与 (1) 的门槛可比。右端保留所有**实际**的块范数，不按块数乘最大块估计。

设 $h=\|H\|_{\rm op}>0$，构造逐项非负矩阵
$$
       W=\sum_{k\ge1}\frac{(H/(4h))^k}{k^2}.
$$
则 $\|W\|_{\rm op}\le1/3$ 且 $W^2\le C W$ 逐项成立，因
$\sum_{i=1}^{k-1}i^{-2}(k-i)^{-2}\le C k^{-2}$。添单位阵 $V=I+W$ 仍有 $V^2\le C'V$。取
$$
                  P_{ab}=\frac{V_{ab}^2}{V_{aa}V_{bb}} .
$$
因为 $1\le V_{aa}\le4/3$，$P_{aa}=1$，且
$\sum_j\sqrt{P_{aj}P_{jb}}\le C'\sqrt{P_{ab}}$，同时
$\|K_{I_a,I_b}\|_{\rm HS}\le C_2 h^2 P_{ab}$。故可用[分带估计](../aperture/bands.md)的逐块证明，其微分比较在整个 $0\le t\le1$ 给出合并两个副本同一块后的
$$
                      \|D(t)_{ab}\|_{\rm HS}\le C_3 h^2 P_{ab}
$$
只须取 $c_1$ 足够小。由 $\sum_j P_{aj}\le C'$，各块先取二阶向量范数再用标量矩阵行和，得到 $m(t)\le C_4 h^2$。现在回到本页 (5) 的前两式，按 $t\in[0,1]$ 积分给 $\sup s(t)\le C S$ 及 $\sup\tau(t)\le C S^2$。这就证明 (6)。$h=0$ 时自明。

例如可对每个块指定 $v_a>0$，条件
$\sum_b H_{ab}v_b\le c_1 v_a$ 即可。也可先给全部纵向记录，用所见 $H$ 选择横向增益。令 $r_a=\max(1,\sum_b H_{ab})$，把第 $a$ 块的信号整体乘 $\varepsilon/r_a$。新的根号矩阵为
$\varepsilon H_{ab}/\sqrt{r_a r_b}$，取 $v_a=\sqrt{r_a}$，可见 $\varepsilon\le c_1$ 即适用。此时 (6) 右侧为
$$
             C_1\varepsilon^4
              \sum_{a,b}\frac{\|K_{I_a,I_b}\|_{\rm HS}^2}
                             {r_a^2 r_b^2}.
$$
这是给定记录后的增益选择，不断言随机增益关于外部设计参数求导时保持不变。
