# 仅用普通二点的超一次增长控制停后小集

**研究推导，待复核。** 取[短偶极的联合费用](dipole.md)的模型、有限图及符号，只在外尺度 $R$ 要求
$$
             X_l/X_R\le C_0(l/R)^{1+\eta}\quad(1\le l\le R),
                   \qquad 0<\eta\le1/2 .                             \tag{1}
$$
令 $m_R=R^3 b_R$。在总质量为 $H$ 的 $w$ 到 $D$ 的终点混合中取概率，允许在任意到达步停止，在判定时未读本次时间、终止与否及真实终点，规则可用已经读到的步列、时间与独立随机数。在停止时挑出 $\mathcal A\subset D$，未停取空。$T_x^+$ 为从本次到达起的绝对时间。则某个 $\gamma>0$ 一致给出
$$
 \boxed{\qquad
   \mathbb E\sum_{x\in\mathcal A} T_x^+/m_R
            \le C (\mathbb E|\mathcal A|/N+1/R)^\gamma .
 \qquad}                                                           \tag{2}
$$
不预设远处的单臂历史量有界，不预设任何尺度的磁场高斯。先证完整区倍率 $L$ 足够大，末节解释如何只按几何固定它。

## 单个距离

仍取 $3-\eta<\rho<3$，$B(R)\lesssim b_R$。给定二进 $h\le c_* R$，简记
$$
       d=h/R,\qquad M=g_h,\quad Q=Q(h)=\max(1,B(h)/(q_Rg_h)).
$$
则
$$
           g_R/M\lesssim d,\qquad Q\lesssim d^{1-\rho},
            \qquad Q(h)\le 2^\rho Q(2h) .                             \tag{3}
$$
前式来自轴值比较，第二式用 $B(h)\le d^{-\rho}B(R)$。设停止后选出的集合 $S$ 与 $\mathcal B_h$ 不交，$\mathbb E|S|/N\le C d^\eta/Q$。则
$$
                     \mathbb E\sum_{x\in S} T_x^+/m_R\le C d^c        \tag{4}
$$
某个 $c>0$。在 $h=1$ 可将 $S$ 与 $\mathcal B_1$ 的不交要求撤去。

给出[任意多个相干偶极 (5)](../../non-gaussianity/radius/adaptive.md#相干的多枚小偶极)的代入细节。取 $l=\lfloor R d^\theta\rfloor$，$0<\theta<\eta/(16\rho)$ 固定，$A=g_R(R/l)^{2\rho}$。对固定偶数 $m$，$d$ 充分小时 $h\ll l$、$A/M\ll1$。用 $q_R Q$ 作该文的 $Q$。本地位移为 $h e_1$。全格普通无限臂在此位移的一访比满足
$$
                 t_h\lesssim B(h)/M\le q_R Q ,
$$
其中首步用[平滑一访上界 (1)](../../embedding/association/residence-power.md#结论)。故一根本地腿的三点至多 $C q_R Q M A$，两腿都跨中心的三点至多 $C q_R Q A^2$，带两枚辅助腿的一对二荷至多 $C (q_R Q M)^2 A$，按[近腿、跨中心和反射](../../non-gaussianity/ratio/wide.md#变更本地腿)的证明即可。含任意弱外端的最后一个因子按[大端再补一腿 (6)](../../non-gaussianity/radius/bound.md#外腿接一枚短辅助端)求和，所需输入为刚才的 $t_h$ 及大盒一次矩。这些论证只用 $B(R)\lesssim b_R$ 及 $\rho<3$。$h=1$ 时 $q_R Q\gtrsim1$，故可用无偶极的普通配对版。

写 $n=\lceil N d^{\eta/2}/Q\rceil$。由 (3) 有 $N d^{\eta/2}/Q\gtrsim R^{4-\rho-\eta/2}$，故取整只付常数。删去 $|S|>n$ 的记录，概率 $O(d^{\eta/2})$，由[总时间二次矩](../../non-gaussianity/interiorbox/envelope.md#任意阶相对矩的全尺度平滑版)付 $O(d^{\eta/4})$。在余下记录上放 $m$ 个停后时间标记。去掉彼此或距终点小于 $l$ 的部分，由[最大胞时间 (5)](../../non-gaussianity/radius/bound.md#小胞最大时间)，在 $m$ 次矩中费用 $O_m(d^{\theta(3-\rho)/2})$。这里可先取任意高固定阶，再降到 $m$ 阶。

对分离部分，在上述相干偶极式中取 $S$，用[切口的交替号求和](../../non-gaussianity/ratio/volume.md#体积与空隙的付费)，除以 $H m_R^m$，得上界
$$
  C_m Q^m(R/l)^{2\rho m}(n/N)^{m-2}
     \lesssim_m
       d^{(\eta/2-2\rho\theta)m-\eta-2(\rho-1)} .                   \tag{5}
$$
于是先固定大偶数 $m$ 使幂为正，开 $m$ 次根即得 (4)。有限的较大 $d$ 直接用总时间。此处关键是允许原始体积门槛随 $Q$ 变化。只剩两个 $Q$ 因子需用 (3)，不必有 $Q\le C d^{-\chi}$、$\chi<1$。

## 选择第一层及末层

令 $\delta=\mathbb E|\mathcal A|/N+1/R$，先取 $\delta$ 足够小。选二进 $h_0$ 使 $h_0/R\asymp\delta^{1/4}$。根据 (3)，
$$
                  Q(h_0)\delta\lesssim(h_0/R)^\eta .
$$
取 $h_0$ 层仍有好偶极的点，满足 (4)。接着每次将 $h$ 减半，在剩下的点中取当前偶极良好的部分，$h=1$ 时取全部余点。第 $h$ 层开始时，余点包含在 $\mathcal B_{2h}$ 中。由[坏点与一访乘积 (2)](dipole.md#弱外端的结论)及 (3)，其期望体积除以 $N$ 至多 $C d^\eta/Q(h)$。故均可用 (4)，几何求和给 (2)。这里不要求各层坏集嵌套。$\delta$ 远离零时仍用总时间即可。

## 完整倍率可先选定

上述证明在完整倍率趋于无穷的用途已经足够。若需固定倍率只依赖当前窗口的几何，可将[短段](dipole.md#保留一枚真二荷的短段)的两座辅助盒缩小到半径 $S$，并将中心内区分成边长 $\asymp S$ 的格胞，各胞各用两座盒。说明常数的次序。

取 $0<c<1$，在 $s\le c R$ 的二进数中最大化 $X_s/s^{1+\eta/2}$，实现点为 $S$。由 (1) 和固定倍率比较，$S\gtrsim_{C_0,\eta,c}R$。在 $S$ 上 (1) 的 $\eta/2$ 版可用绝对常数，甚至把指数降到固定的 $1$ 来取得普通二点的固定倍率比较。故 $g_S\asymp a_S$ 的常数可取为绝对常数，六面截断在 $S$ 上的费用亦只需按几何选择。在[式 (8)](dipole.md#保留一枚真二荷的短段)的平移平均中，外端距 $\asymp S$，只须 $g_S$ 的固定倍率比较。内尺度 $k$ 的实际时间二矩常数可依赖 $\rho$。故按 $\eta,\rho$ 固定该步所需的局部完整倍率，再将 $c$ 取足够小，使所有局部完整盒均在给定的宏观完整区内，且允许平移 $k$。$c$ 只改变最后估计中的常数。

在 $h\ll S$ 时，(7) 所用外端 $t$ 上界仍为 $C_{C_0,\eta,c} q_R$，因为 $S/R$ 有固定正底，外端一访至多 $C B(S)$，而 $g_S\gtrsim g_R$。故按此常数增大 (5) 中的 $C_*$ 即可。未满足该式时仍付普通配对。在分段中仅对每个起点胞选局部 $V,V'$，所有段端均在该胞的固定加厚内。求和时固定起点胞，宏观系数 $|V|,|V'|,g_S$ 仍与 $N,N,g_R$ 可比，常数现在容许依赖上述参数。胞数有限。$h$ 与 $S$ 同阶或更大时，直接由 (3) 调整最终常数。除去这一步所用的六面截断，其余局部二点下界和真实端权的比较只要求内区有固定几何余量。故 (2) 在预先按几何取定的大完整倍率亦成立。
