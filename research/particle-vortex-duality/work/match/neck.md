# 缩小内球之后的外场

**分析引理，研究推导待复核。** 采用[一般磁密度的有限部分](part.md)及[内球的余场上限](cuff.md)。只需前一页的假设，$A$ 无须在零点有已知幂次。这里须把外壁已定的问题接到任意强度的极小内球。球内任意复杂的通量分布，在球外留下的费用可以逐点扣掉，余下的极限费用不含这份分布。

## 小半径接合

先处理一枚荷，移至零。$b\ne0,\ g=b\omega/(4\pi r^2)$，$B_p=\{r<p\}$。取 $0<\sigma<1$，$M\ge1$，$\sigma^2 M\le M_0$。在 $B_\sigma$ 上给 $w_0$，无散且 $|w_0|\le M$。取 $\sigma<d\le 1$，在 $B_d$ 内要求
$$
       \operatorname{div}w=0,\quad |w|\le M,\quad
                               w=w_0\ \text{于 }B_\sigma .
$$
定义
$$
       m_d^\circ(w_0)=\min_w\int_{\sigma<r<d}
                                     [A(g+w)-A(g)]\,dy .
$$
允许空出的外壁法向迹，极小值存在且非负。用 $m_d^0$ 表额外要求 $w$ 在外壁的某一邻域为零所得下确界。

对固定的 $b,M_0$ 有 $\alpha>1$ 及常数 $C_1,C_2$，使 $d>C_1\sigma$ 时
$$
      0\le m_1^\circ-m_d^\circ\le m_d^0-m_d^\circ
          \le C_2 \left(d+d^{-\alpha}\sigma^{\alpha-1}\right).
                                                                    \tag{1}
$$
更一般地，若试场在 $\sigma<r<d$ 的超额不超过 $m_d^\circ+H$，$H\ge0$，则
$$
             \int_{B_d}|g+w|\le C_2(d+d^{3/2}\sqrt H).               \tag{2}
$$
常数一致于 $w_0,M$。对 $m_d^\circ$，径向延拓 $w$ 的法向分量即可见非空，固定 $\sigma,M,d$ 的弱星紧性给存在性及 $m_d^\circ$ 对 $w_0$ 的弱星下半连续性，正如[未定测度的抵消](gate.md)。单调性是[逐球壳非负](part.md#非负的球壳增量)，外壁已纯径向时延长到半径一不增加费用。

**严格收缩。** [平方接续 (4)](cuff.md#少于整份径向平方能的接续)按 $d$ 放缩。给定半径 $p\le p_0 d$，法向迹为 $f$，其延拓至 $d$ 前归零，仍满足同一上限，代价为
$$
                \int_{p<r<d}|W|^2\le\theta p^3\|f\|_2^2,
                              \qquad 0<\theta<1 .
$$
这一截断只用 $Q=\nabla_{S^2}\Delta^{-1}_{S^2}$ 的 $L^\infty,L^2$ 界和法向均值零。令 $E(p)=\int_{p<r<d}|w|^2$。比较所给试场和在 $p$ 处改用 $W$ 的场，两边均用[球壳二次逼近 (4)](part.md#非负的球壳增量)。先选 $\eta>0$ 使 $\alpha=(1-\eta)/((1+\eta)\theta)>1$，得到
$$
       E(p)\le \alpha^{-1}p^3\|f\|_2^2+C_3(d+H)
                        \le -\alpha^{-1}p E'(p)+C_3(d+H)
$$
对几乎处处的 $\sigma<p<p_0d$ 成立。第一式在 $p=\sigma$ 取弱星法向迹也成立，此时 $\sigma^3\|f\|_2^2\le C/\sigma$。乘积分因子后得到
$$
      E(p)\le C_4(d+H+\sigma^{\alpha-1}p^{-\alpha}),
                           \qquad \sigma\le p\le d .                 \tag{3}
$$
$p\ge p_0d$ 用单调性并增大常数。特别 $E(p)\le C_5(H+1/p)$，逐个二进环用 Cauchy，加上 $B_\sigma$ 内的 $\sigma^3 M\le C\sigma$ 和 $\int_{B_d}|g|=|b|d$，得 (2)。

取 $H=0$，在 $p_0d/2<p<p_0d$ 以 (3) 选一道切面，使 $p^3\|f\|_2^2\le C_6(d+\sigma^{\alpha-1}d^{-\alpha})$。以 $W$ 代替外段，原来外段超额非负，新外段按同一个球壳二次逼近至多为 (1) 的右端。取 $C_1>2/p_0$ 即得 (1)。这里若只知道 $A(z)/Q(z)\to1$ 则二次逼近可能损失 $o(1/p)$，不足以在这一步送 $d\to0$。

## 依赖边界的常数

对[有限部分](part.md)的多点数据取 $\sigma\downarrow0,\ M\to\infty,\ \sigma^2 M\le M_0$。各点都有任意允许数据 $w_i$。定义
$$
              d_i(w_i)=W_i(\sigma,1)+m_1^\circ(w_i) .               \tag{4}
$$
第二项在各自的单点坐标里计算，即使半径一的球相交也只用本点。给定包含诸点的开立方 $\mathcal Q$。该盒内的 $v$ 满足 $\operatorname{div}v=\rho$，且在各 $B_i(d_0)$ 有 $|v-g_i|\le M$，在 $B_i(\sigma)$ 有 $v=g_i+w_i$，$d_0\in(0,1)$ 足够小而固定。外壁无条件。写
$$
   I_{\sigma,\mathcal Q}(v)=
            \int_{\mathcal Q\setminus\cup_i B_i(\sigma)} A(v)
                                      -\sum_i d_i(w_i).
$$
若 $F$ 为紧支光滑实窗，则
$$
 \limsup_{\mathcal Q\uparrow\mathbb R^3}\limsup_{\sigma\downarrow0}
        \sup_{v,w_i}\left\{\int_{\mathcal Q}F\cdot v
                    - I_{\sigma,\mathcal Q}(v)\right\}
                            \le \mathcal L_\rho(F).                \tag{5}
$$
外立方可取任意向四周穷尽的列。固定盒上若只需常数上界，则对支撑在同一紧集、模有界的 $F$ 一致。

反向，给定[离点光滑、紧支的径向端试场](part.md#试场逼近) $v$，支撑严格在盒内。对各份 $w_i$ 可选满足以上要求的 $v_\sigma$，也紧支在同一盒内，且
$$
    v_\sigma\longrightarrow v\ \text{于 }L^1,\qquad
               I_{\sigma,\mathcal Q}(v_\sigma)
                                      \to\mathcal I_\rho(v) .       \tag{6}
$$
收敛对数据一致。$v_\sigma$ 在各球外有模界 $M+C_b\sigma^{-2}+O_v(1)$。证明取 $d=\sigma^\beta$，$0<\beta<1-1/\alpha$，有限多个点用共同的较小指数，在 $B_i(d)$ 中放置 (1) 的纯径向壁近极小场，外面保留 $v$。则费用由 (1) 和 (4) 给出，积分收敛由 (2) 给出。

## 外壁自由的上界

取 $0<d<d_0$，记各 $\sigma<r_i<d$ 所花的超额再减 $m_d^\circ(w_i)$ 为 $H_i(d)\ge0$。精确地，
$$
 \begin{aligned}
   I_{\sigma,\mathcal Q}(v)
     &=\int_{\mathcal Q\setminus\cup_i B_i(d)} A(v)-\sum_i W_i(d,1)\\
     &\quad +\sum_i\{H_i(d)-(m_1^\circ(w_i)-m_d^\circ(w_i))\}.
 \end{aligned}                                                     \tag{7}
$$
先固定 $d=d_0/2$。由 (2) 和球外的二次下界，源项至多为
$$
           C_F\left(1+\sum_i\sqrt{H_i(d)}
                        +\left(\int_{\mathcal Q\setminus\cup_i B_i(d)}
                                        A(v)\right)^{1/2}\right).
$$
结合 (1) 得到一致粗界。在 (5) 中只需考虑括号内表达式有固定下界的列，故该式的两种费用均一致有界。改取较小的固定 $d$ 时，由球壳非负及 (1)，
$$
      H_i(d)\le H_i(d_0/2)+m_1^\circ(w_i)-m_d^\circ(w_i)
                                    \le C+O(d)+o_\sigma(1) .
$$
逐个 $d\downarrow0$ 抽出球外的弱 $L^2$ 极限（盒外延零），得到离点场。由 (2) 小球上一阶质量的上极限为 $O(d)$，故延回全空间得局部可积场 $v_\infty$，所有紧支光滑读数收敛且散度保持 $\rho$。对 (7) 用弱下半连续性，
$$
        \liminf I_{\sigma,\mathcal Q}(v)
          \ge\int_{\mathbb R^3\setminus\cup_i B_i(d)} A(v_\infty)
                    -\sum_i W_i(d,1)-C d .
$$
取 $d\downarrow0$ 得[完整有限部分 (1)](part.md#单点减除)。这对任意同时扩大外壁、缩小内球的序列成立，故也证明 (5)。
