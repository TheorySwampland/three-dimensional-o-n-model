# 首根上冲区间内的全部终点预报

**研究推导，待复核。** 接[额外首根与终点在总变差中对齐](align.md)，固定有限整数 $N\ge2$，再假设各点边强之和有统一上界，初始平方半径至多一。仍可取任意弱起端。在 $a_t$ 有正下界时，不仅预报受同一份测度控制，在以下时钟的有界区间内，全部预报在总变差中几乎不变。

## 结论

用 $P_t(g)=V_{q_t}(g,f)$，$M_t(g)=\mathbb E[V_{q_*}(g,f)\mid\mathcal H_t]$，
$L_t(g)=\mathbb E[g_b/f_b\mid\mathcal H_t]$，实色 $X=\sqrt2 s$。初态 $V_{\mathbf1}(f,f)=1$（若初态半径不一则用该初态），初始同窗四点亏损趋零。记
$$
     \Theta_t=\int_0^{t\wedge\zeta}
                   \frac{V_{q_s}(I_s,f)}{q_s(I_s)^{3/2}}\,ds ,
$$
$\zeta$ 为寿命。取任意物理前缀停时 $u$，固定 $C<\infty,\ \delta>0$。从 $u$ 到 $\Theta_t-\Theta_u=C$、$a_t\le\delta$、读完三者中最早的时刻 $v$，若在 $u$ 已满足任一条件则 $v=u$。则
$$
 \boxed{\quad
  \sup_{u\le t\le v}
      \left(\|L_t-L_u\|_f+\|M_t-M_u\|_f\right)
                           \xrightarrow{\mathbb P}0 .
      \quad}                                                       \tag{1}
$$

$\|\cdot\|_f$ 取 $|g|\le f$ 的上确界。因而
$$
  \sup_{u\le t\le v}
   \|P_t-P_u-(a_t-a_u)L_u\|_f \xrightarrow{\mathbb P}0.             \tag{2}
$$
单靠[总变差对齐 (1)](align.md#结论)还不能将两份鞅分开。下面用一个不读活动点的四阶量追踪 $L_t$。

## 一枚弱腿的四阶导数

暂在当前有限图，$i$ 为活动点，$r=\sqrt{q_i}$，$h=V(i,f)>0$，$0\le g\le f$，
$P(g)=V(g,f)$，$L(g)=V(i,g)/h$。在 $P(f)$ 有固定正的上下界时，令
$$
     K(g)=P(f)P(g)-\tfrac13
                        \langle X^1_g (X^1_f)^3\rangle .
$$
有
$$
 \boxed{\quad
       q_i|\partial_{q_i}K(g)|
                    \lesssim (h/r)\{P(g)+L(g)\}.
       \quad}                                                       \tag{3}
$$
本节常数可依赖 $N$、两界及边强和上界。先记两个局部估计。$h\lesssim r$ 由 Cauchy。对任意非负 $k$，
$$
             q_i\Big(k_i+\tfrac12\sum_j J_{ij}V(j,k)\Big)
                 \lesssim V(i,k).                                   \tag{4}
$$
事实上按[绝对时间 (4)](../traceaxis/active.md#普通链的绝对时间)先积起点停留，有
$$
       \partial_{q_i}\{H_N(q)V(i,k)\}
           =H_N(q)\Big(k_i+\tfrac12\sum_j J_{ij}V(j,k)\Big).
$$
因为初次停留的余量从零积到 $q_i$。$q_i|\partial_{q_i}\log H_N|$ 由星上边强和先验直接有界，$q_i|\partial_{q_i} V(i,k)|\lesssim V(i,k)$ 用[双窗漂移 (1)](drift.md#结论)取终窗 $k$、另窗 $\mathbf1_{\{i\}}$。零响应可先给窗增添小正量。

(3) 中的二点乘积用同一双窗界和 $\sqrt{P(g)L(g)}\le(P(g)+L(g))/2$。四点项的显式腿导数至多为
$$
  C\{g_i h+ f_i(V(i,g)+P(g)h)\}\lesssim(h/r)(P(g)+L(g))
$$
（已乘 $q_i$），用了 (4)、$f_i\lesssim 1/r$ 及四阶的普通逐对上界。本节只需如下估计。取 $z=(X^1+\mathrm iX^2)/\sqrt2$，$C(B)$ 为平衡正负腿的均值，则
$$
        C(B)\le C_m \sum_{\pi}\prod_{(a,b)\in\pi} V(a,b),
$$
$\pi$ 遍历**全部**异号配对。由[四标签交换](../../large-charge/labelexchange.md#三角不等式)同文的多标签抽对，或迭用其带真空的抽腿式即可。实色项按配对正性，选择使该项每对都异号的定向后放开其余配法。并不要求给定配对的质量仅由自身的磁边积支付。

余下考察 $X_i\cdot X_j$ 和四点项的协方差，按 $J_{ij}$ 求和。所有普通配对都用有编号腿。$i,j$ 各自与磁窗相连的项，可以令 $i,j$ 同号再放开，故由
$$
 C\{h V(j,g)+V(i,g)V(j,f)+h V(j,f)P(g)\}
$$
上控。由 (4) 及 $h\lesssim r$，求和后至多为 $C(h/r)(P(g)+L(g))$。

还需连同减去的均值处理 $i,j$ 互配的项。用 $B=(+f,-f)$，$E=(+i,-j)$，$A=(+g,-f)$。只须控制
$$
            C(B+E+A)-V(i,j)C(B+A) .                                \tag{5}
$$
确实单实色的四个窗中三根同为 $f$，故三种配对等权。$C(B+A)$ 留两种，实色留三种，$i,j$ 互配的六腿也有同一个比例，点积再乘 $N$。$C(B+E+A)$ 中的跨对另用刚才的同号法。

先将 $V(i,j)$ 换成 $C(B+E)/C(B)$。四标签三角给出换前后两量的平方根之差至多 $\sqrt{h V(j,f)/C(B)}$，两量本身至多常数，故乘 $C(B+A)\lesssim P(g)$ 再按 $J_{ij}$ 求和，误差至多 $C(h/r)P(g)$。再在同一背景 $B$ 上用四标签三角，得
$$
 \left|\sqrt{C(B+E+A)C(B)}
       -\sqrt{C(B+E) C(B+A)}\right|
      \le\sqrt{ C(B+i-f) C(B+g-j) } .
$$
窗也可逐根展开用三角，两边同时出现的单腿按其权取二范数。右端的平方至多
$C h(V(j,g)+P(g)V(j,f))$。记该上界为 $b_j$，则
$\sum_j J_{ij} b_j\lesssim(h/r)^2(L(g)+P(g))$。
转回未开根的误差只需付 $C(b_j+\sqrt{P(g)b_j})$。由 Cauchy 和 $h/r$ 有界，按 $J_{ij}$ 求和得 (3)。

## 磁测度上的共同上界

记 $H_t=P_t(f)-1$，$K_t$ 用当前图读。$a_t\ge\delta$ 时，由[首根投影](align.md#将首根留数写成后段缺口)，对全部 $0\le g\le f$ 同时有
$$
       K_t(g)=a_t(P_t(g)-M_t(g))+o_{\mathbb P}(1)
              =a_t^2 L_t(g)+o_{\mathbb P}(1).
$$
第一式使用 $K(g)=P(g)D_g(f)$。第二式用[总变差对齐](align.md#结论)。又 $H_t=a_t+o_{\mathbb P}(1)$，于是
$$
      \sup_{u\le t\le v}\|K_t/H_t^2-L_t\|_f
                       \xrightarrow{\mathbb P}0
$$
于非空段，分母在趋一概率下至少为 $\delta^2/4$。所有断言可在好事件上使用，空段不需定义商。$a_t$ 连续，因为 $q_t$ 连续，配分在复紧集上连续，首根由零点的局部连续性给出，全部根逃走时参数趋零。

在上述区间 $\Theta$ 增量至多 $C$，由[对齐 (5)](align.md#路段上的支配)，对一切 $0\le g\le f$，
$$
    P_t(g)+L_t(g)\le C_1(P_u(g)+\epsilon).
$$
用 $\epsilon=o_{\mathbb P}(1)$ 同时支配这里及上述全部总变差误差。由 (3) 以及同一二点导数界，在 $\Theta$ 上 $P_t(g), H_t, K_t(g)$ 的导数绝对值分别至多为
$$
      C_2(P_u(g)+\epsilon),\qquad C_2,\qquad C_2(P_u(g)+\epsilon).
$$
因 $0\le K_t(g)\le P_t(f)P_t(g)$，对商求导仍有第一项的界，常数改大即可。故每个子段 $[s,t]\subset[u,v]$ 上有
$$
   |L_t(g)-L_s(g)|+|M_t(g)-M_s(g)|
           \le C_3(\Theta_t-\Theta_s)P_u(g)+C_3\epsilon              \tag{6}
$$
同时成立。$M$ 一项用 $M_t=P_t-H_t L_t+o_{\mathbb P}(1)$。若只对每个固定格点分别用 (6)，格点数可能损失掉全部误差。

## 不付终点个数的鞅比较

令 $\mu$ 为 $L$ 或 $M$，写 $\mu_t(j)=\mu_t(f\mathbf1_{\{j\}})$。按 $\Theta$ 从 $u$ 作 $n$ 段网格，步长 $C/n$，不够时在 $v$ 停住，皆为停时。令
$$
           x_j=\mu_u(j)+\frac{P_u(f\mathbf1_{\{j\}})}{1+P_u(f)},
        \qquad \phi_x(p)=\frac{p^2}{p+x}\quad(x,p\ge0).
$$
$x=0$ 时取 $\phi_0(p)=p$。因 $x_j$ 在 $u$ 已知，可逐网格点对凸函数余项取条件平均。记
$$
 B_x(p,q)=\phi_x(p)-\phi_x(q)-\phi'_x(q)(p-q)
          =\frac{x^2(p-q)^2}{(p+x)(q+x)^2}
          \le\frac{(p-q)^2}{p+q+x}\le |p-q|.
$$
$x=0$ 时余项为零。第一个不等式来自
$x^2(p+q+x)\le(p+x)(q+x)^2$。$\phi_x'$ 有界，在相邻网格点 $s,t$ 有
$$
 \mathbb E\sum_j B_{x_j}(\mu_v(j),\mu_u(j))
   =\sum_{[s,t]}\mathbb E\sum_j B_{x_j}(\mu_t(j),\mu_s(j)).          \tag{7}
$$

在好事件用 (6)，$P_u(f)$ 有固定上界。对每段取 $\Delta_j=\mu_t(j)-\mu_s(j)$，选取
$|\Delta_j|>2C_4 x_j/n$ 的正、负两批标签分别代入 (6)，得这两批的绝对增量之和至多 $C_5\epsilon$。其余标签的余项至多 $4C_4^2 x_j/n^2$。$\sum_j x_j\le1+\mu_u(f)$，且全部停时的 $\mu_t(f)$ 一致二阶有界（$M$ 用末图二阶界）。因此先固定 $n$，坏事件用余项至多为两份总质量支付，(7) 右端的上极限至多 $C_6/n$。

左端因 $\mu_u(j)\le x_j$，在 $x_j>0$ 时每项至少为
$(\mu_v(j)-\mu_u(j))^2/[4(\mu_v(j)+x_j)]$。$x_j=0$ 时对应的鞅沿段必为零。用 Cauchy 后令 $n\to\infty$，得 $\mathbb E\|\mu_v-\mu_u\|_f\to0$。再用非负下鞅极大不等式得 (1)。(2) 由对齐即得。

本页仍未限制 $a_t$ 在这些时段上的振幅，也没有对任意多个起始停时同时求并。
