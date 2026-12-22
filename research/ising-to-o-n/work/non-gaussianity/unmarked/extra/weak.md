# 一个同窗四点亏损控制任意弱外腿后的末图

**研究推导，待复核。** 任意有限零场铁磁球面图，整数 $N\ge2$。只用[槽路拼接](join.md)的有限图代数，不要求磁高斯极限。以下所有误差均以外腿的实际响应为单位，该响应可任意小。不要求普通键或异轴自旋满足相关不等式。

## 结论

实色 $X=\sqrt2 s$，$V(g,h)=\langle X^1(g)X^1(h)\rangle$。取非负 $f,w$，
$$
    V(f,f)=1,\qquad W=V(w,f)>0,\qquad d=1-\langle X^1(f)^4\rangle/3.
$$
令 $P$ 是 $k\ge1$ 条指定普通桥的端表，首条起端为 $w$，另 $2k-1$ 枚端窗任取于 $[0,f]$。沿[实际时间](../../traceaxis/active.md#普通链的绝对时间)读完，记 $d\nu_P=d\Pi_P/W$，这是质量至多一的测度。平方半径末态为 $q$，其磁窗为 $Y$，协方差为 $V_q$，未归一四点亏损为 $d_q(f)=V_q(f,f)^2-\langle Y^1(f)^4\rangle_q/3$。

对任意 $0<\epsilon<1/4$，$|g|,|h|\le f$，有
$$
 \boxed{\quad
   \int\left[(V_q(g,h)-V(g,h))^2+d_q(f)\right]d\nu_P
                \le C_{k,\epsilon}d^{1/4-\epsilon}.
       \quad}                                                       \tag{1}
$$
特别在 $k=1$、首条终端为 $f$ 时，$\nu_P$ 就是按 $w\to f$ 读的无场桥概率。这给出[末态方差上冲和实场桥换场](../../spur/entropy.md)的充分条件。$2\le N\le4$ 时由[首根缺口](../../spur/lock.md)还得到同窗亏损、方差及受控双探针在所有前缀上的恢复。一般 $N$ 的前缀可以直接接[至多一枚额外根](../../spur/single.md)，这里没有用末态结论替代当前图的读数。

给 $l$ 条额外指定配对 $B$，各端在 $[0,f]$，记 $\Pi_B^q$ 为从平方半径 $q$ 开始的测度，则
$$
 \boxed{\qquad
     \int\left|\|\Pi_B^q\|-\prod_{(a,b)\in B} V(a,b)\right|d\nu_P
               \le C_{k,l,\epsilon}d^{1/8-\epsilon}.
       \qquad}                                                      \tag{2}
$$
因而在任意这些末图上，各根轴所用窗允许不同，全部固定阶磁矩在平均绝对误差下趋于原图二点给的高斯 Wick 矩。也得到带弱腿的逐配对估计
$$
     \left|\|\Pi_P\|-\prod_{(a,b)\in P}V(a,b)\right|
                  \le C_{k,\epsilon} W d^{1/8-\epsilon}.             \tag{3}
$$
这些结论允许各个受控探针随图改变。误差没有除以首条实际终端为较小子窗时的响应。

## 同窗磁矩

先取 $P=P_k=((w,f),(f,f)^{k-1})$，写 $\nu_k=\nu_{P_k}$，$\rho_j=\|\nu_{j+1}\|$，$Y=Y^1(f)$。由[一根弱腿的交错界 (1)](../../amplitude/tilt.md#一根外腿的高阶相对估计)和同窗端的配对等权，
$$
 \begin{aligned}
      1-j\sqrt d-\binom j2d
        &\le\rho_j
        =\frac{\langle X^1(w) X^1(f)^{2j+1}\rangle}{(2j+1)!!W}
                                                                   \le1,\\
    \int\langle Y^{2j}\rangle_q\,d\nu_k
        &=(2j-1)!!\,\rho_{k-1+j}.
 \end{aligned}                                                      \tag{4}
$$
于是 $\nu_P\le\nu_k$ 时也可使用同窗矩上界，这里支配指同一批路径、停留时间和端点上的权。给 $t,\delta\ge0$，记
$$
    M_q=M_q(t,\delta)=\langle e^{tY+\delta Y^2/2}\rangle_q,\quad
    J_k=\int M_q\,d\nu_k,\qquad
    Z=(1-\delta)^{-1/2}\exp\!\left(\frac{t^2}{2(1-\delta)}\right).
$$
撇号表示 $t$ 微分。在 $0\le t\le1,\ 0\le\delta\le1/4$ 上，
$$
        |J_k^{(j)}-Z^{(j)}|\le C_j(1+k)^2\sqrt d
                                      \qquad(0\le j\le 4).           \tag{5}
$$
将 $M_q$ 展开，逐项用 (4)，多出的次数平方由稍大的高斯平方指数吸收。同样记原图的单色改边配分比为 $J_0=\langle e^{tX^1(f)+\delta X^1(f)^2/2}\rangle$。它也满足 (5)，可在 (4) 取 $w=f$，用 $j-1$ 对应原图 $2j$ 阶矩。特别 $1\le J_0\le Z$。

## 带相对误差的槽路拼接

在原图加上述 $t,\delta$，现在 $0<t\le1$，$0<\delta\le1/4$。令 $A(w,f)$ 为两枚第一色腿直接接合、可经过新长边的权，归一到当前配分。令 $m_w$ 为第一色 $w$ 磁化。按源腿接合及 (4)，
$$
       A(w,f)=m_w/t,\qquad
       m_w/W=\partial_t J_*(t,\delta)/J_0(t,\delta),
$$
其中 $J_*$ 用如下方式定义。把 $Z$ 展成高斯偶矩的级数，$2j$ 阶矩乘 $\rho_{j-1}$（$j\ge1$），常数矩取一。确实对 $t$ 求导后，$e^{tX^1(f)+\delta X^1(f)^2/2}$ 的每个 $2j-1$ 次幂项前多一根 $X^1(w)$，按 (4) 正是 $(2j-1)!! W\rho_{j-1}$。故 $J_*$ 也满足 (5)。高斯值 $Z'/Z=t/(1-\delta)$，由偶性和至多四阶导数界，
$$
        0\le A(w,f)-\operatorname{Cov}_{t,\delta}(X^1(w),X^1(f))
            =m_w/t-m'_w\le C W t^2\sqrt d.                         \tag{6}
$$
事实上 $m_w/W-t/(1-\delta)$ 是奇函数，三阶导数 $O(\sqrt d)$，其一次项在差里相消。非负性用[实向量 Wick 比较](../../../continuity/real-wick.md)。

用[槽路拼接 (6)–(11)](join.md#同一份自适应-wick-泛函)的记号。下文固定有限图先送槽数 $m\to\infty$，为免混淆，该文 $d=1-\delta f^\top C f$ 在此记为 $d_0$，$\eta=\delta/d_0$。最初全槽的两个微分方向取 $f,w$，让自适应泛函按 $f$ 选，另一根只作混合导数。由[两份张量匹配 (8)](../../../dimer-hit/color-wick.md#两份张量匹配)，该文 (8) 仍成立，改成长路一端 $Vw$，另一端 $Vf$，总差上界为 (6)。本段 $V$ 作矩阵乘法时专指该文的正则化标量核 $C+\eta(Cf)(Cf)^\top$。可将 $w$ 端反读到第一段的起点。因 $Vw\ge Cw$，在逐项非负的差里保留 $(Cw)_{\rm 起}$ 即可。**剩余槽上的方向仍两次都是 $f$**，不需要任何带 $w$ 的二阶矩上界。

量化撤去相位时可直接用 $z=(1+\omega)/2,\ |\omega|\le1$。对 $|b_*|\le a_*$，
$$
        a_*-\operatorname{Re} b_*
             \le 2^r(a_*-\operatorname{Re}(z^r b_*)),
$$
因为 $z^r$ 是 $1,\omega,\ldots,\omega^r$ 的凸组合，第一项系数 $2^{-r}$。令 $W_{P_k}$ 为该文 (4) 的基础槽路权。按[两次拼接](join.md#两次拼接)，在 $m\to\infty$ 的上极限有
$$
 \begin{aligned}
    \frac1H\mathbb E_\lambda\sum_\Gamma W_{P_k} D_\Gamma
      &\le C_k W\,\delta^{1-k} t^2\sqrt d,\\
    \left|\text{该文 (10) 两边之差}\right|
      &\le C_k W\,\delta^{-k}t^2\sqrt d .
 \end{aligned}                                                       \tag{7}
$$
第一行只切 $k-1$ 枚拼接边，基础路权的公共因子为 $d_0^{-1}\eta^{k-1}$，已将 $w$ 端改为 $Cw$。第二行只切前 $k$ 枚拼接边，公共因子为 $\eta^k$。分辨后的剩余路 $\sigma$ 仍允许继续用新边。

## 槽数读出实际余量

在 (11) 的配方中允许 $2a_0=b(q^{(m)})-E'$，$q^{(m)}_i$ 是格点 $i$ 上剩余槽数除以 $m$，$b$ 为固定图上连续有界的实函数。需要的极限是[槽积分 (4)](join.md#槽路的物理读法)再乘 $b(q^{(m)})$ 后传成 $b(q)$，也适用于固定阶磁源微分。

为核对这一点，先按正则化前的真实半径平方 $r_i$ 和各条基础路的实际时间积分。写 $T_i$ 为已用总时间，$q_i=r_i-T_i$。将初始 Gamma 密度乘[链的实际时间密度](../../traceaxis/active.md#普通链的绝对时间)，路径上配分望远镜消去，余图带全部新增作用。除去归一常数、格步权和余图的 $H_N(q)$（含新增作用）后，留下
$$
          \prod_i(q_i+T_i)^m e^{-m(q_i+T_i)} .
$$
把第 $i$ 点的 $m$ 个括号逐一标为取 $q_i$ 或取 $T_i$。后者再标到一份停留里的一个时刻，按路径次序排列。每份停留被切成的各段积分给 $1/m$，相邻格步给 $J/2$，合并两个槽之间的任意步数恰为 $C=(mI-J/2)^{-1}$，外端到首末槽也相同。不被标到停留的槽保留 $q_i$，方向积分后正是剩余槽上的高斯积分。因此条件在原始 $r$ 和路径上，剩余槽数为独立的 $\operatorname{Bin}(m,q_i/r_i)$。固定图送 $m\to\infty$，$r_i\to1$，所以 $q^{(m)}$ 可换成实际 $q$。可把 $b$ 先在 $[0,1]$ 外逐点截到最近端点。归一之前的收敛用固定图 Gamma 半径指数支配，或在时间单形上先将每点的时间按 $r_i$ 缩放再用同一支配。未经过任何槽的整条路径的质量趋零，保留或丢弃均可。所得论证只在每张固定图上进行，不要求 $b$ 关于图一致有界或等度连续。


## 定心在各份末图的实际均值

取 $b(q)=M'_q/M_q$，固定格图上为连续有界实函数。在[反向配方 (11)](join.md#在剩余槽上反向估计)的最后一行，误差可写成
$$
         C\sqrt{D_\Gamma}
                 \big(\|W_T\|+|a_0|\|U_T\|\big)
$$
且 $C$ 为绝对常数。由相同的高斯等距和非负系数论证，在 $m\to\infty$ 的上极限，
$$
     \frac1H\mathbb E_\lambda\sum_\Gamma W_{P_k}
                   (\|W_T\|^2+a_0^2\|U_T\|^2)\le C W .
$$
确实第一项由 $W J_k^{(4)}/J_0$ 上控。第二项中 $E'\to0$，乘 $b(q^{(m)})^2$ 后的二阶导数上界由上一节传成 $W\int b(q)^2 M''_q\,d\nu_k/J_0$ 的常数倍，且 $b^2 M''_q\le (M''_q)^2/M_q\le M_q^{(4)}$。故 (7) 第一行和 Cauchy 给配方误差 $C_k W\delta^{(1-k)/2} t d^{1/4}$。

这次在所引文 (10) 左端要保留 $\sigma$ 中经过的**全部**新边。在单位球面极限，把 $\sigma$ 用的 $j-1$ 条新边拆开，就是多 $j$ 条 $(f,f)$ 基础桥，每条新步沿路有向读一次，因子为 $\delta$。对应的点积权 $f_i f_j$ 已分到两条基础桥的端头。包括两端同点的新边。因而该端的和乘 $J_0/W$ 后恰为 $\sum_{j\ge1}\delta^{j-1}J_{k+j}$。可在固定图按路的格步展开，或先按 (3) 的槽读法传到单位球面再按新边次数分组。实作用均非负展开，(4) 给求和支配。

将 (7) 两个误差、配方和上述计数合并，得到
$$
  \sum_{j\ge1}\delta^{j-1}J_{k+j}\le
        \int\left(M''_q-\frac{(M'_q)^2}{M_q}\right)d\nu_k
            +C_k\left(\delta^{-k}t^2\sqrt d
                        +\delta^{(1-k)/2}t d^{1/4}\right).
$$
以公共常数 $b_0=t/(1-\delta)$ 定心，定心二阶矩为 $J''_k-2b_0J'_k+b_0^2J_k$。由 (5)，它和左端的级数都等于 $Z/(1-\delta)+O_k(\sqrt d)$。因此
$$
 \boxed{\quad
    \int\frac{|(1-\delta)M'_q-t M_q|^2}{M_q}\,d\nu_k
       \le C_k\left(\sqrt d+\delta^{-k}t^2\sqrt d
                            +\delta^{(1-k)/2}t d^{1/4}\right).
        \quad}                                                      \tag{8}
$$
所有中间总差都有因子 $W$，此处才约去 $W$。外端响应很小时也没有用相对于绝对格距的误差率。

## 回到零场并读出任意指定配对

令 $\psi_q(s)=(1-s)M'_q(s,s)-s M_q(s,s)$。由无场对称性，
$$
                      \psi_q(0)=0,\qquad
                      \psi'_q(0)=V_q(f,f)-1 .
$$
对每一固定阶 $r$，在 $s\in[0,c]$ 上 $\psi_q$ 至 $r+1$ 阶导数在 $L^2(\nu_k)$ 中一致有界，充分小的绝对常数 $c$ 即可。由 Jensen 只需在 (4) 中多取同窗任意固定次幂乘小平方指数。类似地，对固定 $0<\theta<1$，缩至 $s\le c_\theta$ 即有
$$
  \int|\psi_q(s)|^2d\nu_k
     \le \left(\int\frac{|\psi_q(s)|^2}{M_q(s,s)}d\nu_k\right)^{1-\theta}
         \left(\int|\psi_q(s)|^2 M_q(s,s)^{(1-\theta)/\theta}
                                               d\nu_k\right)^\theta,
$$
第二个括号有统一上界。取步长 $a=d^\xi$，在 $0,a,\ldots,ra$ 用对 $r$ 次多项式精确的一阶前向差分。各系数为 $O_r(a^{-1})$，余项的 $L^2$ 范数为 $O_r(a^r)$。对充分小的 $d$，(8) 给
$$
     \int (V_q(f,f)-1)^2 d\nu_k
        \le C_{k,r,\theta}
            \big(d^{(1/4-k\xi)(1-\theta)-2\xi}+d^{2r\xi}\big).
$$
取 $\theta=\epsilon$，$\xi=\epsilon/(2(k+2))$，再取 $2r\xi\ge1/4$，即得 (1) 的同窗项。其余 $d$ 用 (4) 的常数界。若 $d=0$ 可用任意正的亏损上界再送到零。另由 (4)，
$$
      \int d_q(f)d\nu_k
       =\int (V_q(f,f)-1)^2d\nu_k
                         +2\rho_k-\rho_{k-1}-\rho_{k+1}.
$$
最后三项之和是 $O_k(\sqrt d)$，且各末图 $d_q(f)\ge0$。

对 $f\le u\le 3f$，$1\le V(u,u)\le9$，$W\le V(w,u)\le3W$，由[受控子窗](../../spur/mixed.md#受控子窗)知 $d(u)\le 3^4d$。将 $u$ 按自身方差正规化使用刚得的结论，再乘回归一因子。因 $\Pi_P$ 受 $\Pi_{(w,u),(u,u)^{k-1}}$ 支配，便可在 $\nu_P$ 下控制所有这类 $u$ 的二点差平方。取 $u=f,f+g,f+h,f+g+h$ 作二次差即得非负 $g,h$ 的 (1)，有号窗先拆正负。

最后在 $\|\Pi_B^q\|$ 中从末条往前逐条把剩余二点换成 $V$。每次在取绝对值后积分，所付费用至多为在 $\nu_{P+B'}$ 下该二点差的绝对均值，$B'$ 为当前尚未换掉的更早各条。由 (1)、Cauchy 和 $\|\nu_{P+B'}\|\le1$ 即得 (2)。将 $P$ 只取首条并用它的准确质量得到 (3)。末图的任意固定阶磁矩按实轴相容的指定配对求和，即得其平均绝对误差结论。全程均没有把数条指定路当成给定图上彼此独立的样本。
