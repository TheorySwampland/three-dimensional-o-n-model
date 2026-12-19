# 重访削弱与全格单层磁化率

取三维最近邻铁磁 XY，$\beta=\beta_\chi$，全部有限盒采用自由边界，全格量按自由穷竭定义。使用[正场单点删减](deletion.md)的记号，指数中加 $h\sum_x\cos\theta_x$，$0<h\le1$。令
$$
 M=\langle\cos\theta_0\rangle_h,\quad
 K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h,\quad
 \chi=M/h,\quad
 m=\sup\{s\ge0:\sum_x e^{s|x_1|} K_h(x)<\infty\},\quad A=1+\chi m .
$$
零场点积二点函数记为 $G(x)$，$g(r)=G(r e_1)$，令
$$
 Y_R=\sum_{x_1=0,\ |x|_\infty\le R}G(x).
$$

## 结论

对每个 $p<8/21$，
$$
 \boxed{\displaystyle
    \limsup_{h\downarrow0} M(h)^p\,\chi_T(h)m_T(h)=+\infty.}                \tag{1}
$$
这是沿子列的幂次改进。[已有下界](deletion.md)在所有小场上给幂次 $1/3$ 并带有对数损失。本文不把 (1) 中的上极限换成下极限。

更一般地，假设 $0<\alpha\le1$，存在 $C_\alpha$ 使 $g(r)\le C_\alpha(1+r)^{-2+\alpha}$。当 $\alpha=1$，这由[临界滑动红外界](../infrared/scale.md)保证。对所有充分小的 $h$，若 $m\sqrt A\le 1/4$，则有
$$
 \boxed{\displaystyle
 Y_R\ \le\ C\left\{R^2M^2+
     A^{(3+\alpha)/2}\log(2+A+R)\right\}\qquad(R\ge1).}                  \tag{2}
$$
常数可依赖 $\alpha,C_\alpha,\beta_\chi$。这里是全格的 $Y_R$，没有小盒边界误差，无需 $R$ 和 $m^{-1}$ 的大小关系。证明在 $\alpha=1$ 时也不需要重访估计。这个初始情形将用来降低 $\alpha$。

## 当前出发点的剩余系数

在有限自由盒内运行[横向吸收过程](absorption.md)。出发时状态记作 $(a,z)$，参数 $a_v\in[0,1]$ 决定耦合 $\beta a_v a_w$ 和外场 $h a_v$，初值全一。记该状态的磁化为 $m_a$，横向核为 $K_a$，同耦合零场点积为 $G_a$。一次转移只把出发点 $a_z$ 乘 $\sqrt u$，所得记作 $a'$。全程终点为 $Z$。若 $\mathcal F$ 是本次转移前的全部信息，且已存活至本次出发，则
$$
 \Pr(Z=y\mid\mathcal F)=\frac{h a_y K_a(z,y)}{m_a(z)},\qquad
 m_a(z)\le C a_z M .                                                      \tag{3}
$$
第二式由吸收递推中的磁化公式 (3) 以及 $m_{a'}\le M$ 得出，其中 $\chi=M/h\ge1$ 对充分小的 $h$ 成立。每步吸收概率至少 $\delta=(1+6\beta\chi)^{-1}$。

有只依赖 $\beta$ 的 $q<1$ 使
$$
 \mathbb E[\mathbf1_{\{\text{本步转移}\}}\sqrt u\mid\mathcal F]\le q .       \tag{4}
$$
确实，转移到邻点 $w$ 时标记 $u$ 的未条件于转移的密度为
$$
 \frac{\beta a_z a_w}2\frac{Z_{a'}}{Z_a}\frac{m_{a'}(w)}{m_a(z)} ,
$$
$Z_a$ 在此表示配分函数。将纵场接到同一自由幽灵自旋 $v$，则 $m_a(z)$ 是扩图中 $z,v$ 的点积。由[三点乘积不等式 (1)](../infrared/charged.md)取零背景和单边下界，
$$
 m_a(z)\ge\langle s_z\cdot s_w\rangle_{a,h}m_a(w)
       \ge c a_z a_w m_a(w).
$$
因 $Z_{a'}/Z_a\le1$ 且 $m_{a'}(w)\le m_a(w)$，上述密度对邻点求和后至多常数 $C$。选 $\epsilon>0$ 使 $C\epsilon\le1/2$，则 (4) 可取 $q=(1+\sqrt{1-\epsilon})/2$。

记 $T_v(n)$ 为第 $n$ 次访问 $v$ 的时刻，从一开始编号。由 (4) 和两次访问之间 $a_v$ 不变，逐次条件化得
$$
 \mathbb E\!\left[
  \mathbf1_{\{T_v(n)<\infty\}}a_v^{T_v(n)}\right]
 \le q^{n-1}\Pr(T_v(1)<\infty).                                          \tag{5}
$$
上标表示该步决定是否吸收之前的参数。这里没有假设条件于后来重访的标记分布仍满足 (4)。

## 控制全部历史

固定 $h$ 和 $R$，令 $J=\lfloor1/m\rfloor$。记
$$
 H(l)=\chi^{-1}\sum_{x_1\ge l}K_h(x).
$$
由[平面反射谱及尾比](thin.md)，$H(l+1)/H(l)\uparrow e^{-m}$，且 $H(l)^{1/l}\to e^{-m}$。所以存在 $l_0=l_0(h)$，使所有 $l\ge l_0$ 满足尾比至少为 $e^{-2m}$ 且 $H(l)\ge e^{-2ml}$。取整数 $t>4(l_0+J)$，写 $H=H(t)$。在有限盒运行上述过程，从原点出发，首达第 $s$ 层的时刻记为 $\tau_s$。取 $E$ 为抵达第 $t$ 层且首达点 $i$ 距盒壁充分远的事件。所需裕量可以预先任意指定。由几何步数尾，固定 $h,t$ 后可先将首达位置截在一个固定盒内，丢弃的概率至多 $H/8$。再让自由盒足够大，使从 $l_0$ 到 $t+1$ 的全部终点尾概率与全格尾函数相差至多 $mH/10$，且上述首达位置都满足指定裕量。这由 (3) 的初始状态公式和一致几何尾保证。于是
$$
 \Pr(E)\ge H/2,\qquad
 \Pr(Z_1=t-k)\le C m e^{2mk} H
 \quad(0\le k\le t-l_0).
$$
若 $V_l$ 是全程在第 $l$ 层的访问数，每次访问立即吸收概率至少 $\delta$，故
$$
 \mathbb E V_{t-k}\le C A e^{2mk}H\quad(0\le k\le t-l_0).                 \tag{6}
$$

对首达 $t$ 之前每个存活步骤 $n$，写 $z_n$ 为位置，$a^n$ 为参数，$k_n=t-(z_n)_1\ge1$，$b=\lceil\sqrt A\rceil$。在 $E$ 上将证明下列确定性界可以同时成立于一个概率至少 $H/4$ 的子事件，
$$
 \sum_{n<\tau_t} a^n_{z_n}(1+|z_n-i|_\infty)^{-2+\alpha}
       \le C A^{(1+\alpha)/2}\log(2+A+R)                                 \tag{7}
$$
当 $\alpha<1$ 时如上。若 $\alpha=1$，左侧只取 $k_n\le R^2$，其余步另外满足
$$
 \sum_{n<\tau_t,\ k_n>R^2}\frac{R^2}{k_n^2}
 \le C A\log(2+A+R).                                                       \tag{8}
$$
关键是 (7) 中包含未来的 $i$，不能将其直接作为早先步骤的可预测权。下文的估计也会给出不依赖未来 $i$ 的可预测处理。

**远于 $J$ 的返回。** 对 $B=2^jJ,\ j=0,1,\dots$，取 $\sigma_B$ 为首次抵达第 $t-2B$ 层，若 $t-2B\le0$ 则置 $\sigma_B=0$。每一次 $k_n\in(B,2B]$ 的访问都发生在 $\sigma_B$ 以后或该时刻。由 (6)，
$$
 \Pr(\sigma_B<\infty)\le C A e^{C mB}H .
$$
若 $t-2B<l_0$，直接用 $H\ge e^{-2mt}$ 和 $t\le 4B$ 也有此式。由 $\sigma_B$ 后剩余步数的条件几何尾，除去总概率不超过 $H/32$ 的事件后，各带内访问数同时至多
$$
 C\chi\,[mB+\log(2+A)+j].                                                  \tag{9}
$$
事实上将常数取大，每个带的坏概率至多 $2^{-j}H/64$，再求和即可。

当 $\alpha<1$，以 $B^{-2+\alpha}$ 乘 (9) 并求和，至多
$C A J^{-1+\alpha}\log(2+A)$，而 $J\ge b$。当 $\alpha=1$，对 $B\le R^2$ 以 $1/B$ 乘 (9) 并求和，至多 $C A\log(2+A+R)$。对 $B>R^2$ 以 $R^2/B^2$ 乘 (9) 并求和，仍有同一上界。横跨阈值的带可对两部分都用 $1/B$ 的上界。

**距 $t$ 不超过 $J$ 的层。** 若 $\alpha=1$，用 (6) 求和及 Markov 不等式，即可把 $k_n\le R^2$ 的 $1/k_n$ 总和及 $k_n>R^2$ 的 $R^2/k_n^2$ 总和均截在 $C A\log(2+R)$，丢弃事件概率至多 $H/32$。若 $\alpha<1$，对 $b<k_n\le J$ 用同样方法，$k_n^{-2+\alpha}$ 总和可截在 $C A b^{-1+\alpha}$。在 $k_n\le b$，先丢弃每点最初 $N=\lceil C_1\log(2+A)\rceil$ 次以后的访问所带来的额外参数和。具体地由 (5)、(6)，
$$
 \mathbb E\sum_{v:\,1\le t-v_1\le b}
       \sum_{l>N}\mathbf1_{\{T_v(l)<\infty\}}a_v^{T_v(l)}
 \le C q^N A b H .
$$
故可将此额外参数和截在一，代价至多 $H/32$。这些层的总访问数亦可截在 $C A b$，代价至多 $H/32$。对剩余各点的前 $N$ 次访问，距 $i$ 不超过 $b$ 时按格点数求和得
$$
 C N\sum_{r\le b}(1+r)^2(1+r)^{-2+\alpha}
 \le C N b^{1+\alpha}.
$$
距 $i$ 更远的访问则至多贡献 $C A b\cdot b^{-2+\alpha}$。这就给出了 (7)、(8)。把 $E$ 中满足这些总和约束的样本记作 $E'$，其概率至少 $H/4$。

## 对条件终点概率取最大值

从初始时刻一直到首达第 $t$ 层考察有界非负鞅
$$
 P_n=\Pr(Z_1=t\mid\mathcal F_n).
$$
过程结束后令信息停在吸收后的记录。由非负鞅最大不等式与 (6) 前的单层概率界，取足够大的常数 $C$，有
$$
 \Pr(\sup_n P_n>Cm)\le \Pr(Z_1=t)/(Cm)\le H/8 .
$$
因此可以在 $E'$ 中选到一条记录，使得**每一步**的 $P_n\le Cm$。这样使用 (7) 的随机中心无须可预测性。先取定这个阈值再选记录，不能先条件于未来的首达点来计算 $P_n$。

令贴片 $S$ 为第 $t$ 层中距 $i$ 不超过 $R$ 的点。由于 (7) 的计费从轨迹最初开始，此时的核是完整大盒正场核。为给出初始读数，前面选取离壁裕量时，可由零场自由穷竭使该处零场贴片和至少为 $Y_R-1$。由[零场与横向核比较](../lee/phase/stop.md)，
$$
 Y_R-1\le 2\sum_{y\in S}K_{\mathbf1}(i,y)+C R^2M^2 .
$$
首达前第 $t$ 层的参数仍为一，故由 (3) 对所有相关步骤，包括在 $i$ 首次抵达的一步，
$$
 \sum_{y\in S} K_{a^n}(z_n,y)
   \le C a^n_{z_n}\chi P_n\le C a^n_{z_n} A .
$$
按[单点删减 (3)](deletion.md)将贴片读数从初始图望远镜到 $\tau_t$ 的状态。每步损失至多
$$
 C G_{a^n}(z_n,i)\sum_{y\in S} K_{a^n}(z_n,y)
 \le C A a^n_{z_n}(1+|z_n-i|_\infty)^{-2+\alpha}.
$$
当 $\alpha=1$ 时，对 $k_n>R^2$ 改用 $K_{a^n}\le G_{a^n}/2$ 给出的上界 $C R^2/k_n^2$。这里零场核均可由 Ginibre 单调性升到临界全格。于是 (7)、(8) 及首达时的贴片读数上界给出 (2)。

## 指数迭代

反设有某个 $0<p<8/21$ 使所有小场上 $A\le C M^{-p}$。因[临界磁化下界](../lee/transverse.md)给 $\chi\ge c M^{-2}$，有 $m\sqrt A\le C M^{2-3p/2}\to0$。正场下的 $M(h)$ 连续，趋零时 $M\to0$，故可自由选取充分小的 $M$。连续性也可用 $M$ 不减且 $M/h$ 不增得到。

从 $\alpha_0=1$ 开始，若已有 $g(r)\le C(1+r)^{-2+\alpha}$，记
$$
 d=\frac{p(3+\alpha)}2,\qquad F(\alpha)=\frac{2d}{2+d}.
$$
在 (2) 中选 $M=R^{-2/(2+d)}$，得到 $Y_R\le C R^{F(\alpha)}\log(2R)$。又由[逐坐标反射比较](../infrared/scale.md)，$Y_R\ge c R^2 g(R)$。因此每个 $\alpha'>F(\alpha)$ 都可作为下一步的上界指数。

在区间 $[1/2,1]$ 上，$F(\alpha)<\alpha$ 等价于
$$
 p<\frac{4\alpha}{(2-\alpha)(3+\alpha)} .
$$
右侧递增，在 $1/2$ 处等于 $8/21$。所以可在有限步内从一到达严格小于 $1/2$ 的指数，每步只需取当前指数和 $F(\alpha)$ 的算术平均，因二者之差在该紧区间上有正下界。这与[临界全格单层下界](../os/reflection.md) $Y_R\ge c\sqrt R$ 矛盾。此下界也由[参照图下界 (3)](history.md)直接增边得到。于是 (1) 对 $0<p<8/21$ 成立，对 $p\le0$ 由同一结论推出。

临界性用于无源二点的红外上界、镜面折叠下界及磁化消失。尚未将沿子列的幂次提升为全尺度的同阶下界，也未获得三次压强需要的 $\chi m\gtrsim(\chi M)^{2/3}$。
