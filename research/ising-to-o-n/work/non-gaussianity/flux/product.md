# 只保留协方差的有限次有序积

**研究推导，待复核。** 采用[振幅创新](innovation.md#试验和结论)的全部设定。这里去掉有序指数和协方差的指数矩。截断产生的末项仍然含有后段的全部创新导数，先用正性留取每一列的长度，再给定到该列所在的时刻。这样只需有限个有序积的二次矩。

## 结论

三维最近邻零场球面，$N=3,4$，先在 $\beta_*$ 取偶周期热力学极限。取 $1<\rho<3/2$ 的二荷纪录和[初值](innovation.md#试验和结论)，仍用
$$
        Q_i=q_i/(\sqrt n\, b_R),\qquad
        dY_s=Q\,ds+dW_s,\qquad C_s=\operatorname{Cov}(Q,Q\mid Y_s)
$$
及该处的 $J,c_s,D,\delta,t_0,C_0$。固定任意整数 $k\ge1$，令
$$
 \begin{gathered}
       P_0(t)=I,\qquad P_{j+1}(t)=\int_0^t C_s P_j(s)\,ds,\\
       L_k(t)=\sum_{0\le j<k}(\mathbb E\|P_j(t)\|_{\rm op}^2)^{1/2},
       \qquad
       R_k(t)=\int_0^t\mathbb E\|C_s P_{k-1}(s)\|_{\rm HS}^2\,ds .
 \end{gathered}
$$
则对 $2C_0\delta\le a\le t_0$、$a>0$，
$$
 \boxed{\qquad
       c\log(1/a)\le L_k(a)^2+aR_k(a).
       \qquad}                                                     \tag{1}
$$
从而只要在任一固定正剂量处 $L_k,R_k$ 均一致有界，磁四阶亏损就有严格正下界。在 $L_k$ 中始终取算子范数，只有最后一级要付一份 Hilbert–Schmidt 范数。

更便于逐时检验的结果是
$$
 \boxed{\qquad
    a\int_0^a \left(\mathbb E\operatorname{tr}C_s^{2k}\right)^{1/k}ds
                  \ \ge\ c_k\left(\log(1/a)\right)^{1/k}
       \qquad(2 C_0\delta\le a\le t_k,\ a>0).
       \qquad}                                                     \tag{2}
$$
$t_k>0$ 可依赖 $k$。特别沿亏损消失列，左边的积分在任一固定正剂量内必须发散，且对任一固定 $k$ 都要如此。取 $2k(3-2\rho)>3$ 时，对实心盒，$s=0$ 处被积函数却有一致上界。这里没有把该点的界延拓到固定剂量。

## 只在未展开的末端使用正性

令 $Z_t=\mathbb E[J\mid Y_t]$，$V(t)=\mathbb E Z_t^2$，$D_{u,t}=D_u^B Z_t$ 是相对于创新布朗运动的导数，向量按列写。由[两种导数 (3)](innovation.md#两种导数)有
$$
       D_{u,t}=c_t+\int_u^t C_s D_{s,t}\,ds,\qquad
       D_{s,t}\ge0,\qquad \mathbb E[D_{s,t}\mid Y_{\le s}]=c_s .
                                                                    \tag{3}
$$
第一式用有序指数对下端点的导数。最后一式也可直接由
$dc_t=\sum_j K_t^j\,dB_{t,j}-C_t c_t\,dt$
看出，这里 $K_t^j$ 为 $Q,J,Q_j$ 的向量条件三阶累积量。$A_{s,t}^{\top}c_t$ 中的漂移恰相消。

记 $P_j(u,t)$ 为 $P_j(t)$ 的时间积分下限由零改成 $u$ 的版本，$P_0(u,t)=I$。由 (3) 迭代得到
$$
 D_{u,t}
   =\sum_{j<k}P_j(u,t)^\top c_t
      +\int_u^t P_{k-1}(u,s)^\top C_s D_{s,t}\,ds .
$$
逐项非负使每份 $P_j(u,v)$ 可直接以 $P_j(v)$ 上控。前 $k$ 项先取 $u$ 的二阶范数再取期望，合计至多 $\sqrt{t V'(t)}L_k(t)$，用 $\mathbb E|c_t|^2=V'(t)$。末项先用三角不等式，将 $u$ 的二阶长度放大到 $\sqrt t$。写 $e_i$ 为标准单位列，随后用
$$
 \begin{aligned}
    \mathbb E\|P_{k-1}(s)^\top C_s D_{s,t}\|
        &\le\mathbb E\sum_i
           \|P_{k-1}(s)^\top C_s e_i\|\, (D_{s,t})_i\\
        &=\mathbb E\sum_i
           \|P_{k-1}(s)^\top C_s e_i\|\, (c_s)_i .
 \end{aligned}
$$
第二步正是 (3)。对位置、时间和概率一起用 Cauchy，因 $\int_0^t\mathbb E|c_s|^2ds=V(t)$，得到
$$
        \mathbb E\|D_{\cdot,t}\|_{L^2[0,t]}
              \le \sqrt{tV'(t)}L_k(t)+\sqrt{t V(t)R_k(t)} .
                                                                    \tag{4}
$$
左侧在 $t\ge C_0\delta$、$0<t\le t_0$ 时由[一次投影和旋转积分](innovation.md#从小的一阶投影取回导数下界)至少为 $c\sqrt{\log(1/t)}$。在 $a/2\le t\le a$ 可选一点满足 $tV'(t)\le C$，因 $V$ 有界。$L_k,R_k$ 均不减，前者用正矩阵算子范数的逐项单调性，这就得到 (1)。

## 同一时刻的迹

记 $h(s)=(\mathbb E\operatorname{tr} C_s^{2k})^{1/(2k)}$。由 Schatten Hölder、概率空间 Hölder 及 Minkowski，
$$
 \begin{aligned}
      (\mathbb E\|P_j(t)\|_{\rm op}^2)^{1/2}
          &\le \left(\int_0^t h\right)^j/j! \qquad(j<k),\\
      (\mathbb E\|C_sP_{k-1}(s)\|_{\rm HS}^2)^{1/2}
          &\le h(s)\left(\int_0^s h\right)^{k-1}/(k-1)! .
 \end{aligned}
$$
第一行也可直接用逐因子算子范数，第二行需保留 $k$ 份 $2k$ 阶 Schatten 范数。因此 (1) 右侧至多
$$
             C_k\left(1+a\int_0^a h(s)^2ds\right)^k .
$$
缩小 $t_k$ 即得 (2)。

最后说明实心盒的初值。用 $R^{-3}$ 倍计数测度，$C_0$ 在此段表示初始矩阵，其核由二荷纪录控制在
$C(R/(1+|i-j|_\infty))^{2\rho}$。写 $p=2k/(2k-1)$。若 $2k(3-2\rho)>3$，则截在固定倍数盒径内的这个卷积上界有一致 $p$ 阶范数。沿 $2k$ 圈逐边卷积，Young 不等式给一致的无穷阶界，最后一个位置的总体积有界。因此 $\operatorname{tr} C_0^{2k}\le C_k$。
