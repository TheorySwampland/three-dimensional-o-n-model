# 已经在零场两份样本上出现的远对

**研究推导，待复核。** 用[无序对密度](twinmark.md)中三维 $N=3,4$、原温度偶周期极限、$\rho=1+\eta$ 的二荷纪录。下式只对两个独立零场样本计算，不用求解任何报告历史。另给出一份确定的逐点精度，仍足以检出所需的大值。

## 原图上的正测度

置 $U=(q+q')/\sqrt 2,\ V=(q-q')/\sqrt2$。令 $\mu$ 为 $U$ 在全格的分布。对固定 $j,k$，定义
$$
  \nu_{jk}(A)=\mathbb E[V_j V_k\mathbf1_{\{U\in A\}}],\qquad
      R^*_{jk}=\frac{d\nu_{jk}}{d\mu}.
$$
$\nu_{jk}$ 是**正测度**，总质量为原图 $C_{jk}(0)$。事实上对每个有限坐标集，按[真实和](../reconnect/twin.md#给定真实的和)条件化就有非负性。也可先在有限图给所有坐标的无序对，按排序符号的格条件证明，再以连续非负柱函数传到极限。逐步增大坐标集得全格陈述。后文可取平移协变版本。

取 $s=2\tau/Y$，在 $I$ 每个格点独立加标准正态噪声 $Z_v$，令
$$
        H_v=\sqrt s\,U_v+Z_v,\quad
        R^H_{jk}=\mathbb E[V_j V_k\mid H]=\mathbb E[R^*_{jk}\mid H].
$$
$H$ 不分时段，不依赖所选的点对。记 $Q^*_{jk}=R^*_{jk}x_{jk}^{2\rho}/b^2$，$Q^H$ 同样归一。$x_{jk}=|j'-k'|_\infty/R$ 只量横向距离。用[段平均](stripmass.md#结论) $\mathcal M_{t,r}$。若 $D/\tau\to0,\ \tau\to0$，某档
$$
      t\lesssim_\eta \tau^{1/(12\eta)},\qquad
         \tfrac12 t^{1/2+14\eta}\le r\le C,\qquad
                       T=t^{-1+54\eta}
$$
必须有
$$
    \boxed{\quad
     \min_{L=*,H}\mathcal M_{t,r}
       \big(Q^L_{jk}\mathbf1_{\{Q^L_{jk}> T/2\}}\big)
                   \gtrsim_\eta\tau^{-1/2} t^{6\eta}.\quad}           \tag{1}
$$
特别，$L=*$ 时，把位置求和改作对位移 $u$ 的均匀平均也成立。确切地可用
$$
   \frac1{(Rt)(Rr)^2}
   \sum_{|u_1|\le Rt,\ Rr\le |u'|_\infty<2Rr}\mathbb E f(Q^*_{0u})
         \gtrsim\mathcal M_{t,r}\big(f(Q^*_{jk})\big)
$$
对每个 $f\ge0$，因为每个给定位移至多有 $C n$ 个起点。$Rr\to\infty$，且 $|u_1|/|u'|\to0$。

## 证明

在[逐列和报告](twinscan.md)的每段 $B$ 末 $d$，令 $Q^d_{jk}$ 为 $R_{jk}(d)$ 作同样归一后的量。由[同一段的两位置](twinmark.md#搬到同一段的两个实际位置)，在一对 $t,r$ 上，(1) 以 $Q^d$ 取代 $Q^L$、$T$ 取代 $T/2$ 时成立。$Q^d$ 是 $Q^*$ 给定历史的条件均值。它还是 $Q^H$ 在一份耦合下给定历史的条件均值。

确实，每点活跃的单位段预取流 $dA_v=\sqrt s\, U_v\,du+dB_v$，$B_v$ 为相互独立的标准布朗运动。它的终点就是 $H_v$，额外的布朗桥可独立抽取。另取独立的标准布朗运动 $B'_v$，按过去报告决定 $\lambda_v$，作
$$
       dO_v=\frac{\lambda_v}{\sqrt s}dA_v+
                 \sqrt{\lambda_v(1-\lambda_v/s)}\,dB'_v.
$$
因 $0<\lambda_v\le s/2$，每个固定尺度的方程有强解。给定原双样本，漂移是 $\lambda_v U_v$，噪声的瞬时协方差是以 $\lambda_v$ 为对角元的对角阵。故得到的恰是原实验，且 $O$ 只借助 $H$ 和独立噪声产生。于是对 $L=*,H$ 均有
$$
  \mathbb E[Q^d\mathbf1_{Q^d>T}]
         \le 2\mathbb E(Q^d-T/2)_+
         \le 2\mathbb E(Q^L-T/2)_+ .
$$
这证明 (1)。特别任何 $\epsilon>0$ 都有
$$
       \mathcal M_{t,r}((Q^H)^{1+\epsilon})
           \gtrsim_{\eta,\epsilon}\tau^{-1/2}
                       t^{6\eta-(1-54\eta)\epsilon}.                 \tag{2}
$$
只须在确定精度的实验排除 (2)。以下还可[每点只取零至三枚二值读数](twinbit.md)。

## 原图截断的费用

在 (1) 中 $L=*$ 时，可以将门槛 $T/2$ 提高到
$\max(T/2,c_\eta\tau^{-3/2}t^{6\eta} T)$。确实固定一对，记 $X=Q^*$，$A=\{Q^d>T\}$，$h=\mathbb E X\mathbf1_A$。因 $\mathbb E X\lesssim1$ 且 $\mathbb P(A)\le h/T$，对任意 $K>0$，将 $X\mathbf1_{X\le K}$ 的条件期望用[全部时程的方差界 (3)](twinscan.md#不同时刻的一份交叉费用)控制，得
$$
   h\le \mathbb E X\mathbf1_{X>K}+C h/T
                +C\sqrt{\tau K h/T}
      \le \mathbb E X\mathbf1_{X>K}+h/2+C'\tau K/T .
$$
平均后取 $K=c_\eta\tau^{-3/2}t^{6\eta}T$ 即得。此处使用的是原逐列时钟的方差界，不能直接把它赋予确定精度的 $H$。
