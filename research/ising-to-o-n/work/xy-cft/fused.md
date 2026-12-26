# 任意带荷内盒在长距离的统一一维近似

**条件定理，研究推导待复核。** 取三维零场最近邻自由 XY 在 $\beta_\chi$，假设与[真格点谐波](harmonic.md)相同，即非零全格距磁极限、分离磁核共形、标准柱曲率 H 一致界及单盒磁分箱恢复 (P)。固定整数 $k\ge1$。负荷取共轭。用[两张角表](wire.md)的 $m_s(X)$ 表示四倍自由盒中的第 $s$ 层预测绝对一阶矩，写
$$
    U=z_0^k,\qquad u(s)=\sqrt{E[U\bar z_{se_1}^k]},\qquad
    g=\inf\sigma(D|_{\mathcal H_k\ominus\mathbb C\Omega_k})-L_k.
$$
这里 $\Omega_k$ 是磁径向空间中的单位荷底，$L=L_k$ 是其能量。由[能带有限维](stress/volume.md)、[单重性](pole/atom.md)及 $\Omega_k$ 的一次平移后裔，有 $0<g\le1$。

对每个有界复 Borel 读数 $X$，支于 $Q_r$，按共同转角带第 $k$ 荷，存在唯一的复数 $\lambda(X)$，对一切 $1\le r\le n$ 和 $0<\eta<g$ 都有
$$
 \boxed{\quad
 \begin{aligned}
       |\lambda(X)|u(r)&\le C\,m_r(X),\\
       m_n\big(X-\lambda(X)U\big)&\le
         C_\eta\,(r/n)^\eta\,{u(n)\over u(r)}\,m_r(X).
 \end{aligned}\quad}                                                \tag{1}
$$
系数是线性的，$\lambda(U)=1$，与包含支撑的半径无关。可直接取
$$
      \lambda(X)=\lim_{n\to\infty}\ell_n(X),
      \qquad \ell_n(X)=\frac{E[X\bar z_{ne_1}^k]}{u(n)^2}.           \tag{2}
$$
常数与读数、支撑和原格上确界无关。以下同时证明 (2) 的误差不超过 $C_\eta (r/n)^\eta m_r(X)/u(r)$，只需 $n\ge64r$。

## 任意读数的低次极限

取 $\eta<\kappa<g$，$p=L+\kappa$。考虑任意第 $k$ 荷序列 $Z_n$，支撑半径为 $o(n)$，且
$$
              \limsup_n m_{\lfloor tn\rfloor}(Z_n)
                    \le C t^{-p},\qquad 0<t\le1 .                  \tag{3}
$$
不要求存在点核极限。可再取子列和常数 $c$ 使
$$
       m_{\lfloor tn\rfloor}\big(Z_n-cU/u(n)\big)\to0
                        \qquad\text{对每一固定 } t>0 .             \tag{4}
$$

事实上 $\kappa<1<\nu/2$，故[带荷尾界 (7)](wire.md#预测的有效次数)可取某个 $b>2$。对每个足够小的二进 $t$，在全格取 $P_{n,t}=P_{\lfloor tn\rfloor}(Z_n)$ 和 $Q_{2t}$ 内的全部磁窗。由紧性取共同子列，得到 $P_{n,t}$ 与磁窗的联合弱极限。这里仅须取可数稠密的光滑窗族及其在可数稠密转角下的像。记极限中第一变量为 $\widetilde P_t$，用其条件均值
$$
           f_t=E[\widetilde P_t\mid\mathcal M(Q_{2t})].
$$
由固定阈值尾界及 $b>2$，$\|\widetilde P_t\|_2\le C' t^{-p}$。于是 $f_t$ 也有这一界，且由共同转角不变性带荷 $k$。这里未对格点变量使用二阶一致可积性。

若 $G$ 为 $Q_{3t}$ 外的任意有限磁窗连续性分箱指标，则
$$
            E[Z_n G_n]=E[P_{n,t}G_n]\ \longrightarrow\ E[f_t G].
                                                                    \tag{5}
$$
先按模在 $M t^{-p}$ 截断 $P_{n,t}$，取径向连续截断。由[单镜到闭壳](screen/inside.md)与[分离密度的一阶强收敛](pressure/kernel.md#结论)，内端截断可换成 $Q_{2t}$ 内足够细的有限磁分箱条件均值，配对误差上极限任意小。确切地，真实边缘乘积下把分离密度用两侧有限分箱矩形函数逼近，替换恰消去矩形函数项，余项只付两倍截断高度。对每张固定表用联合弱收敛，零质量箱可舍弃。送分箱精度至无限，由鞅收敛即得截断的条件均值。再用尾界送 $M\to\infty$ 就是 (5)。

如[谐波的径向表示](harmonic.md#同时进入磁场径向空间)，在半径 $4t$ 截面把 $f_t$ 写成单位球坐标的径向态 $w_t$。由 (5)，与球外全部有界磁读数配对不依赖更小的截面。反演正性和稠密性给
$$
         V=(4t)^D w_t\quad\text{与 }t\text{ 无关},\qquad
                  \|w_t\|\le C't^{-p}.
$$
故 $V$ 的能量不超过 $p$，于是 $V=c\Omega_k$。相同操作对 $U/u(n)$ 恰给 $\Omega_k$，其预测甚至由[全正端比较](winding/crown.md)一致控制在 $C t^{-L}$ 内，这里取固定 $t$ 的上极限。

因此对余项 $Z_n-cU/u(n)$，(5) 在半径 $4t$ 球外的右端恒为零。按[完整原格测试的恢复](screen/low.md#对完整原格测试恢复)可将球外固定磁分箱换成 $Q_{5t}$ 外任意模一的真角读数，收敛对后者一致。该步骤只需内端的一阶尾和 (5)，这次由分离密度的逼近在外端取条件均值。故在任何固定更大比例的壳上，全格律下余项的预测依概率趋零。用[反向自由盒比较](smoothing/box.md)和四倍自由盒的同一尾界即可得 (4)。二进 $t$ 可任意小，故此结论同时适用于全部固定正比例。

## 用一枚真负荷读取系数

对任意 $s\ge r$ 有
$$
    m_s(X)\le C m_r(X),\qquad m_s(U)\le C u(s).
$$
第一式用塔性，再切 $Q_{4r}$ 换到四倍自由盒，第二式用全正端。取 $n\ge64r$，在 $0,ne_1$ 同时用半径 $l=\lfloor n/32\rfloor$ 的壳预测，外端谐波的预测上界为 $C u(n)$。内端用[固定比例删边](stress/volume.md#一张切口的代价)取绝对一阶矩即得
$$
   |\ell_n(X)|\le C\,m_l(X)/u(n),\qquad \ell_n(U)=1 .               \tag{6}
$$
特别地，$m_r(U)\asymp u(r)$，下界用 $n=64r$ 即可。若 (4) 成立，则 $u(n)\ell_n(Z_n)\to c$。

对 $n\ge r$ 定义
$$
  N_n(X)=\max_{r\le l\le n}(l/n)^\kappa {m_l(X)\over u(l)} .
$$
有 $N_n(U)\le C$，且当 $n\ge64r$ 时 $|\ell_n(X)|\le C N_n(X)$。固定整数 $A\ge2$，则
$$
   \max_{n\le s\le An}{m_s(X-\ell_n(X)U)\over u(s)}
                       \le \omega_A(n/r)N_n(X),\qquad
                         \lim_{v\to\infty}\omega_A(v)=0.             \tag{7}
$$
若否，取 $n/r\to\infty$ 和相应的 $X$，令 $Z_n=X/(u(n)N_n(X))$。分母为零时 (7) 自动成立，可排除。由[真谐波的正规变化](harmonic.md)，对每个固定 $0<t\le1$ 有
$$
       \limsup_n m_{\lfloor tn\rfloor}(Z_n)\le t^{-\kappa-L}.
$$
故有子列满足 (4)。再由 (6)，$\ell_n(X)/N_n(X)\to c$，于是
$m_n(X-\ell_n(X)U)=o(u(n)N_n(X))$。由 $m_s\le C m_n$ 及固定倍率可比得 (7)。

## 扣掉这一维后的收缩

置
$$
       d_n(X)=\inf_{a\in\mathbb C}N_n(X-aU).
$$
对 $n\ge64r$，$N_n(X-\ell_n(X)U)\le C d_n(X)$，因为这一映射消去 $U$ 且一致有界。对 $X-aU$ 使用 (7) 再取下确界，对 $r\le s\le n$ 直接扣 $\ell_n(X)U$，得到
$$
      d_{An}(X)\le
          \max\{C A^{-\kappa},\omega_A(n/r)\}\ d_n(X).             \tag{8}
$$
第一项的 $C$ 与 $A$ 无关。先取固定大 $A$ 使第一项不超过 $A^{-\eta}$，再取固定 $N\ge64$ 使 $n/r\ge N$ 时第二项也不超过 $A^{-\eta}$。

令 $n_j=A^j N r$。初值 $N_{n_0}(X)\le C_N m_r(X)/u(r)$。因此
$$
     d_{n_j}(X)\le C_N A^{-j\eta}m_r(X)/u(r),\qquad
     |\ell_s(X)-\ell_{n_j}(X)|\le C_A d_{n_j}(X)
                        \quad(n_j\le s\le n_{j+1}).
$$
第二式在 (6) 中用 $X-\ell_{n_j}(X)U$，当 $\lfloor s/32\rfloor>n_j$ 时将预测退到 $n_j$。故有 (2) 和所述误差，且
$$
       N_{n_j}(X-\lambda(X)U)
                    \le C_\eta A^{-j\eta}m_r(X)/u(r).
$$
填入中间的整数和起始有限倍率即得 (1)。由 $m_n(U)\gtrsim u(n)$ 有唯一性。第一式的常数只须取一次 $\eta=g/2$。
