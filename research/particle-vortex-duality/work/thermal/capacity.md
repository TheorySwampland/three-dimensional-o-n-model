# 全升温段的真实比热，远距热核没有漏掉的质量

**条件定理，研究推导待复核。** 在[远热平方积分](budget.md)的假设及同一格距列下工作。只需临界标准柱曲率一致有界和[热单标上盖](block.md)，不要求磁场尺度、正缩放质量或临界原格比热有限。归一压强 $P_R(t)=\mathfrak P_R(t,0)$，$P=\lim_R P_R$。原定义用[全格临界单胞方差](bulk.md#结论和减除) $q_R$，$b=b_R(t)=\beta_\chi-t/T_R$。每个正向键 $e$ 取中点 $w_e$，$C_b(e,f)=\operatorname{Cov}_b(E_e,E_f)$，$E_e=\cos\nabla_e\theta$。

固定 $e=(0,e_1)$，引入半开截断
$$
 \begin{aligned}
    c^b_{<D}&=\sum_{|w_f-w_e|_\infty<D} C_b(e,f),\\
    \ell_R(t)&=\frac{3 c^b_{< R}}{R^3p_R^2}-q_R,\\
    J_R(r,t)&=\frac1{R^3p_R^2}
           \sum_{rR\le |w_f-w_e|_\infty<2rR} C_b(e,f),\qquad
                                          r=1,2,4,\ldots .
 \end{aligned}
$$
第二键含三个方向。内层包括同键，$J_R(r,t)\ge0$。记 $\ell,J$ 为每一项沿同列的极限。则对于每个 $L<\infty$，
$$
 \boxed{\begin{aligned}
       P_R &\ \longrightarrow\ P
                       &&\text{强收敛于 }W^{2,1}([0,L]),\\
       P''(t)&=\ell(t)+3\sum_{r=1,2,4,\ldots} J(r,t)
                       &&\text{每个 }t\ge0\text{ 按扩展实值},\\
       \lim_{B\to\infty}\ \limsup_{R\to\infty}
                    \int_0^L\sum_{r\ge B} J_R(r,t)\,dt&=0 .
 \end{aligned}}                                                     \tag{1}
$$
第二行的意思是 $P'$ 处处有导数，允许为 $+\infty$，在零用右导数。它是实际差商的极限，且几乎处处有限。$P'$ 在整个紧段绝对连续，因此没有额外的奇异连续测度。每个 $J(r,t)$ 只用[实际分离热热核](actual.md#在热态识别分离能量)在固定环带的积分。先固定距离再求和给出完整的真空减除后的比热。此处对格点二阶导数给出 $L^1$ 收敛，未断言在所有参数逐点收敛。

## 原格及局部极限

格点上 $t>0$ 时
$$
              P_R''(t)=\ell_R(t)+3\sum_r J_R(r,t) .                \tag{2}
$$
可先在远离零的实段用[固定格距的真实热微分](smooth.md#单胞局部导数)。由[远热非负和 (3)](budget.md#远热核按环带分解)和压强一阶的连续性，积分至零也成立。故每个 $P_R'$ 都在全段绝对连续。

$P_R'\to P'$ 在实紧段上一致，由[真实压强斜率](actual.md#体压强的一阶导数)。每个固定 $r$ 的 $J_R$ 对移动参数同列收敛，故极限连续，收敛在实紧段上一致。$\ell_R$ 亦然。具体把 $q_R$ 先换成当温的同一起点胞方差 $q_R^b$。$q_R^b-q_R$ 来自[真实背景的局部热表](repeat.md#真实升温的同列极限)对数的二阶导数。余下 $3c_{< R}^b/(R^3 p_R^2)-q_R^b$ 只涉及穿过胞面和正比例远距的配对，近对角尾由[跨面求和](pressure.md#全格下界与跨面差)和[当温单标](actual.md#当温热标)一致消去。其余有分离核极限。故
$$
               B(t)=1+\sum_r J(r,t)\in L^1([0,L])
$$
由 (2) 的积分和 Fatou 得到。对每个有限截断及 $a<b$，
$$
         P'(b)-P'(a)\ \ge\
            \int_a^b\left[\ell(v)+3\sum_{r<s}J(r,v)\right]\,dv .   \tag{3}
$$
仅有此步尚可能在无穷远漏掉正测度。

## 一点上的自适应温标

固定 $t$，令 $H(r)=\limsup_R h_{b_R(t)}(rR)/p_R$。选
$\max(3/2,d_0)<d_1<2$ 和 $1<\alpha<\min(2\gamma_*,3/2)$，同[远热平方积分](budget.md)。置
$$
       P_s=\max\{s^{-d_1},\ \max_{r\le s}(r/s)^{d_1} H(r)\},
                          \qquad s=1,2,4,\ldots .
$$
这里 $P_s$ 只表示该点的预测上盖，不是压强。由[热单标向外幂](length.md#自由外壁和接线外壁)，
$$
       2^{3-d_1}\le \frac{(2s)^3 P_{2s}}{s^3 P_s}\le C,\qquad
                     1\le P_1\le C_L .                             \tag{4}
$$
称 $r$ 为记录，若 $H(r)=P_r$。前一页的[受检半径](budget.md#在足够大的预测半径上读到热核)及[温宽 (7)](budget.md#一枚受检半径附近的温宽)给
$$
       J(2r,v)\ge c_L r^3 P_r^2
              \quad(t\le v\le t+c_0/(r^3P_r),\ r\text{ 为记录}).
                                                                    \tag{5}
$$
$2r$ 出现是因为前页用 $[2r,4r)$。需要时固定 $L+1$ 上的同列，或只用重合的实段。对任意 $s$，由极大项回溯及单标分盒，
$$
 \begin{aligned}
      1+\sum_{r\le s}r^3P_r^2
          &\le C\left(1+\sum_{\substack{r\le s\\r\text{ 为记录}}}
                                                       r^3P_r^2\right),\\
              J(r,t)&\le C_L r^3P_r^2 .                             \tag{6}
 \end{aligned}
$$
第一式因为 $2d_1>3$，一个记录在全部更大半径上的贡献按几何级数求和。第二式在两枚互离的键上分别做半径 $c rR$ 的自由盒预测，按[分盒一阶估计](pair.md#用自由盒一阶范数预测多个标签)即可。$r$ 有界或预测半径小于 $R$ 时用[实际单标上盖](actual.md#当温热标)。尤其若 $B(t)<\infty$，则
$$
                       \sum_r r^3P_r^2<\infty                     \tag{7}
$$
由 (5) 在 $v=t$ 和 (6) 得到。上述各常数不依赖 $t,s$。

## 真实能量的一次差商

有统一的 $\kappa>0$，对于 $|u| s^3P_s\le\kappa$ 且 $t,t+u\in[0,L]$，
$$
       \left|P'(t+u)-P'(t)
                     -u\left[\ell(t)+3\sum_{r<s}J(r,t)\right]\right|
                                            \le C_L P_s .         \tag{8}
$$
证明时先固定 $t,s$。在尺度 $S=sR$ 取参照 $p=p_R P_s$，扩成
$$
                  p'_l=p
                 \begin{cases}
                    (S/l)^{d_1},& l\le S,\\
                    (S/l)^\alpha,& l>S .
                 \end{cases}
$$
对所有充分大的 $R$，$h_b(l)\le C_L p'_l$。这是[受检尺度的上盖 (6)](budget.md#在足够大的预测半径上读到热核)的同一理由，在这里不需 $H(s)$ 自己达到记录。只用有限多个 $r\le s$ 的上极限定义，对于 $l\le R$ 还用 $P_s\ge s^{-d_1}$。格距起点可以依赖 $s,t$，但上盖常数统一。$b'=b_R(t+u)$ 满足 $|b'-b|S^3p\le\kappa$。故[以当温为基准的能量一阶式](regularity.md#体压强的斜率)给
$$
       |\bar E_{b'}-\bar E_b-(b'-b)c^b_{< S}|\le C_L p .
$$
该式允许温差两种符号。所比较的真实温度均不超过 $\beta_\chi$，环面增量的归一成本仍由临界柱上盖给出。闭截断改成半开截断时，最外一层至多 $C S^2p^2$ 的协方差和，乘温差后是 $O(p/S)$。代入[格点压强斜率](actual.md#体压强的一阶导数)，半开截断恰等于半径 $1$ 以内加 $r<s$ 的全部环带。最后送格距极限即得 (8)。

给充分小的 $|u|>0$，取 (8) 允许的**最大**二幂 $s$。由 (4)，
$$
                  c\le |u|s^3P_s\le\kappa,\qquad
                  P_s/|u|\le C s^3 P_s^2 .                        \tag{9}
$$
随 $u\to0$ 有 $s\to\infty$。若 $B(t)<\infty$，用 (7) 知 (9) 右端趋零，(8) 除以 $u$ 后得 (1) 中的二阶导数等式。若 $B(t)=\infty$，则由 (3) 及每个有限和的连续性，正、负差商下极限均至少为任意有限截断的值，故趋于 $+\infty$。这证明了逐点部分。

## 排除无穷远产生的奇异连续项

逐点导数尚不能替代全段基本定理。对 $u>0$，在 (8)–(9) 先令 $\kappa\le c_0$。则
$$
 \begin{aligned}
     |P'(t+u)-P'(t)|
          &\le C_L u\left(1+\sum_{r\le s}r^3 P_r^2\right)\\
          &\le C_L'\int_t^{t+u}\left(1+\sum_{r\le s}J(2r,v)\right)\,dv\\
          &\le C_L'\int_t^{t+u} B(v)\,dv .
 \end{aligned}                                                       \tag{10}
$$
第一步用 (6)、(8)、(9)。第二步先把和改到记录，再用 (4)，对每个记录 $r\le s$ 都有 $u r^3P_r\le\kappa$。因此 (5) 在整个积分段上一致有效。这个同时性使一个实段内的真能量差由**确实出现于有限物理距离的热核**支付。$u$ 的起始小常数仅由 (4) 中的 $P_1$ 上界确定，较长实段可分割。由 $B\in L^1$ 得 $P'$ 绝对连续，结合逐点部分即无漏项。

最后对 (2) 在 $[0,L]$ 上积分，送 $R\to\infty$。左边由端点斜率收敛，$\ell_R\to\ell$ 一致，极限由 (1) 的第二行及绝对连续性恰为所有极限环带的总和。扣掉任意有限个环带再送环带上限趋于无穷，由每项非负得到 (1) 的末行。有限和一致收敛与两侧 $L^1$ 尾相加，即得强收敛。该结论不把真实的未减比热和重整后的二阶导数混用。
