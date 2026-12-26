# 指数二附近的普通桥停后时间

**原格推导，待复核。** 使用[一访和磁盒平方](quotient.md)的三维最近邻临界自由 XY 及记号。结论只在一个指定的外半径 $R$ 要求
$$
          b_l\le C_0(R/l)^{2+\delta} b_R\qquad (1\le l\le R).
                                                                    \tag{1}
$$
这里 $R$ 二进，$\delta>0$ 为下文的固定小常数，$C_0$ 任意固定。由[普通增长的反向传递](../../non-gaussianity/twoplane/regular.md)仅需使用 $X_l/X_R\lesssim (l/R)^{1-\delta}$。没有假设普通超一次历史或四点 Wick。因而在[组成薄层的内端](plate.md#在整个长区间选取内端)以及[未删图的一致正时间](flat.md)所覆盖的所有外半径上都可用。

## 在本地两种距离中择一

有某个 $0<\chi<1$ 使
$$
           \boxed{\qquad
            \min_{1\le h\le s}t_h\lesssim q_R (R/s)^\chi
                                     \qquad(1\le s\le R).
           \qquad}                                                  \tag{2}
$$
取[严格幂 (2)](quotient.md#结论)的 $0<\eta\le1/2$，令 $\delta=\eta/100$，$\chi=1-\eta/32$。只须证二进 $s$。用 $5/2$ 的指数，在二进 $k\le s$ 上最大化 $k^{5/2}b_k$。那么 $k,R$ 都是指数 $5/2$ 的近纪录。[无限臂的一访 (1)、(3)](../../embedding/association/residence-power.md#结论)给
$$
             P_s\lesssim(k/s)^{5/2} b_k,\qquad t_k\asymp q_k .
$$
在 $s$ 处用 $g_R/g_s\lesssim s/R$，在 $k$ 处用严格幂。分别有
$$
 \begin{aligned}
      t_s/q_R &\lesssim (R/s)^{1+\delta}(k/s)^{1/2-\delta},\\
      (t_k/q_R)^2 &\lesssim
          (g_R/g_k)^2(b_k/b_R)^2
          \lesssim (k/R)^\eta b_k/b_R
          \lesssim (R/k)^{2+\delta-\eta}.
 \end{aligned}
$$
若 $k/s\le(s/R)^{\eta/8}$ 则第一式够用。否则取第二式即可，因为
$$
       (1+\eta/8)(1+(\delta-\eta)/2)\le\chi .
$$
两处可见指数二的等号并不造成对数损失。这一步不用任何中间半径也满足 (1)。

## 两端固定或允许外端任意弱

记 $m_R=R^3 b_R$。在固定倍数盒里取一条普通桥，从给定端出发，在任意到达步停止，尚未读该次停留及是否终止。可用已读步列、时间和外加随机数。令 $\mathcal P$ 是含停点的前缀，$T^+$ 是从停点起的实际余时间。选一份停止时可测的点集 $\mathcal A\subset D$，未停时按空集计。以下两种情形中都有某个 $\gamma>0$，
$$
  \boxed{\quad
        \mathbb E T^+(\mathcal A)/m_R
                  \lesssim(\mathbb E|\mathcal A|/R^3+1/R)^\gamma .
        \quad}                                                      \tag{3}
$$

* 全格两端距离 $\asymp R$，按普通二点归一，$D$ 为以起点为心的固定倍率盒。可在充分大自由盒取上极限。此时还有
  $$
   \mathbb E T^+\{x\in D:\operatorname{dist}(x,\mathcal P)\le d\}/m_R
               \lesssim ((1+d)/R)^\gamma\qquad (0\le d\le R).
  $$
  这是[宽指数的体积界](../../non-gaussianity/ratio/wide.md#结论)在 (1)–(2) 下无 Wick 假设的部分。
* 有限削弱图在 $Q_{LR}$ 内保留全部原边，$w$ 是其外的起点，$D=Q_{\lfloor C_1R\rfloor}$，$C_1$ 固定，$L$ 充分大。取 $\sum_{t\in D}\mu_{wt}$ 除以自身总质量 $H>0$，停止时不能使用真实终点。常数独立于 $H$。这一项按下节证明。

## 弱端的代入

记 $\rho=2+\delta$，$N=R^3$，给定 $1/R\le d\ll1$，取 $s\asymp dR$ 并按 (2) 取 $h\le s$。在 $x\in D$ 要求局部腿 $x,x+h e_1$ 在余图的二点至少为 $c g_h$，两腿带实际半径。令 $\mathcal B$ 为违反者。[真实余图的交叉配对 (3)–(4)](../virial/dipole.md#两根交叉配对保留为同号四点)给
$$
                  \mathbb E|\mathcal B|/N\lesssim g_R/g_h\lesssim d .
$$
该处 (4) 只需要[固定倍数的准备](../../non-gaussianity/radius/bound.md#固定倍率的准备)。这些准备在 (1) 下均成立，包括完整内盒的二点下界、加厚后外腿行和至多 $C H$ 及各阶总时间矩。

对于停时选出的 $\mathcal D\subset D\setminus\mathcal B$，设 $\mathbb E|\mathcal D|\le C N d$。取
$$
       \zeta=(1+\chi)/2,\quad
       0<\theta<(\zeta-\chi)/(4\rho),\qquad l=\lfloor R d^\theta\rfloor .
$$
删去 $|\mathcal D|>N d^\zeta$ 的记录，由总时间二次矩，一阶费用至多 $C d^{(1-\zeta)/2}$。取充分大的固定偶数 $m$，在 $m$ 次矩中去掉距离彼此或距终点小于 $l$ 的时间标记，由[最大胞时间 (5)](../../non-gaussianity/radius/bound.md#小胞最大时间)费用为 $O_m(d^{\theta(3-\rho)/2})$。在分离标记上取
$$
            Q=q_R(R/s)^\chi,\quad A=g_R(R/l)^{2\rho},\quad M=g_h .
$$
有 $A/M\lesssim d^{1-2\rho\theta}$。故用[多枚偶极 (5)](../../non-gaussianity/radius/adaptive.md#相干的多枚小偶极)及该页的[体积求和](../../non-gaussianity/radius/adaptive.md#体积损失与辅助腿损失的平衡)，除以 $H m_R^m$ 后至多为
$$
                 C_m (Q/q_R)^m(A/g_R)^m
                         (d^\zeta)^{m-2}
       \lesssim_m d^{\zeta(m-2)-\chi m-2\rho\theta m}.
$$
这里原证明中的 Wick 用途是选 $h$。带一枚本地腿的三点用 $t_h\lesssim Q$，带两枚本地腿的反射用同一界及 (1)，见[变更本地腿](../../non-gaussianity/ratio/wide.md#变更本地腿)。在真正含 $w$ 的最后一项上沿用[宏观辅助盒 (6)](../../non-gaussianity/radius/bound.md#外腿接一枚短辅助端)，其余因子只需大盒一次矩。因而没有把弱端当作固定倍率的原格远点。若 $d\asymp1/R$，由 (2) 在 $s=1$ 给 $1/q_R\lesssim R^\chi$，可对所有剩余点取无偶极版本。

取 $m$ 足够大使末个指数严格正，得到一阶费用 $O(d^{\gamma_0})$，某个 $\gamma_0>0$。从 $d\asymp\mathbb E|\mathcal A|/N+1/R$ 开始逐次减半，每级只取余下点中局部腿好的部分。第一级的期望体积满足条件，其后只需上一级的坏点界。末级用无偶极版本，几何求和即得 (3)。这里没有由同一桥在若干不同终点上的平均比较推出逐个弱端的行和。
