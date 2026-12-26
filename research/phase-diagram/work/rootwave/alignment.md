# 一张正权和实际能量的逐温度响应

研究推导，待复核。取[相对磁窗方向](direction.md)的模型、光滑权 $g$、$n_0,n_1$ 和 $v_g>0$。写 $D=\partial_\beta,\ d=(N-1)/2$。本页以一个**不显含磁化、刚度或温度**的非负权读取刚度热响应，且保留全部偶边长的全温区判据。

## 磁窗对齐

以球面概率测度作内积，记 $h_q$ 为 $q$ 次球谐空间的维数，$P_q=P_{q,N}$ 为取一处值一的纬向核。置
$$
 \begin{aligned}
     Q&=\lfloor\sqrt L\rfloor,\quad
     H_Q=\sum_{q=0}^Q h_q,\quad
     R_Q(x)=H_Q^{-1}\sum_{q=0}^Q h_q P_q(x),\\
     B_L&=R_Q(n_0\cdot n_1)^2,\qquad
     Z_L^\circ=\mathbb E B_L .
 \end{aligned}
$$
$0\le B_L\le1$ 且 $Z_L^\circ>0$。令 $X,X'$ 为 $\mathbb R^{N-1}$ 单位球**内部**的两个独立均匀点。定义
$$
        a(0)=0,\qquad
        a(s)=\mathbb E\exp\left(-\frac{v_g}{2s}|X-X'|^2\right)
                            \qquad(s>0).
$$
$a$ 连续、严格递增，$a(s)\asymp s^d$ 在 $s\downarrow0$ 成立，且 $s\,a'(s)/a(s)\to d$。事实上 $X-X'$ 在零点有连续严格正的密度，积分及其一次导数换元到 $\sqrt s$ 的尺度即可。

在任意正紧温区，沿全部偶边长一致有
$$
    \boxed{\qquad
          Z_L^\circ\to a(\rho),\qquad
          Z_L^\circ\le C_N\left(\frac{1+\mathbb E W^2}L\right)^{1/4}.
            \qquad}                                                 \tag{1}
$$
以 $\mathbb E_\circ$ 记按 $B_L$ 重新归一的正概率，$U$ 为所有真实近邻点积之和。沿二次幂边长，在有序集内部紧区间，对任意固定 $k\ge1$，
$$
   \boxed{\qquad
        \kappa_{k,\circ}(U)-\kappa_k(U)
            =D^k\log Z_L^\circ\ \longrightarrow\
                            D^k\log a(\rho) .
          \qquad}                                                   \tag{2}
$$
第一阶即两张正概率下的能量差，其极限等于
$$
                  \frac{\rho\,a'(\rho)}{a(\rho)}\,D\log\rho .
$$
在任一可能的有限右端，此乘子趋向严格正的 $d$。也可直接从一个有序点 $\alpha$ 积到任一较大的零磁化点 $\gamma$，由 (1) 沿全部偶边长，
$$
       \int_\alpha^\gamma [\mathbb E_\circ U-\mathbb E U]\,d\beta
                 \le -\frac14\log\frac L{1+\mathbb E_\gamma W^2}
                               +O_{\alpha,\gamma}(1)\to-\infty .
$$
因此排除重入只需控制这一对齐权下的能量亏量。该权只读两份分离磁窗的方向，无须比较两种盒长。尚未得到单侧控制。

## 有限球谐展开

写
$$
      R_Q(x)^2=\sum_{q=0}^{2Q} b_{q,Q} P_q(x).
$$
$b_{q,Q}\ge0$，和为一。事实上 $R_Q(n\cdot m)$ 为有限个球谐的 Gram 核，平方仍为 Gram 核。对 $q$ 次球谐空间上的积分算子，其本征值为 $b_{q,Q}/h_q$，由加法公式即得。并有
$$
     b_{q,Q}\le h_q\int R_Q(n\cdot m)^2\,d\sigma(m)
                             =h_q/H_Q .
$$
因 $h_q\asymp_N(1+q)^{N-2}$，按[增长次数上界 (1)](direction.md#结论)，
$$
  Z_L^\circ\le \frac1{H_Q}
       +\frac{C_N K^{1/4}}{H_Q}\sum_{q=1}^{2Q}h_q q^{-1/2}
     \le C_N\left(\frac{1+K}{L}\right)^{1/4},\qquad K=\mathbb E W^2 .
$$
特别在趋向零磁化点的温度列上 $Z_L^\circ\to0$。

## 展开系数的极限律

令 $\sigma_*$ 为 $N-1$ 维欧氏空间的单位球面概率测度。对固定 $u\ge0$，在 $0\le q\le2Q$ 有
$$
       P_q(\cos(u/Q))=
          \int e^{\mathrm i u(q/Q)\omega_1}\,d\sigma_*(\omega)+o(1)
$$
一致成立，直接用[球谐平均 (7)](direction.md#有序点的方向读数)，将 $\cos(u/Q)+\mathrm i\omega_1\sin(u/Q)$ 取 $q$ 次幂。按维数作 Riemann 求和，$R_Q(\cos(u/Q))$ 因而趋于 $\mathbb E e^{\mathrm i u X_1}$。所用径向密度为 $(N-1)t^{N-2}$，由 $h_q=\binom{q+N-1}{N-1}-\binom{q+N-3}{N-1}$ 得到，负次数按零处理。故取 $q/Q$ 服从权 $b_{q,Q}$，再乘独立均匀方向，所得向量的特征函数收敛至 $X-X'$ 的特征函数。也即
$$
                     \sum_q b_{q,Q}\delta_{q/Q}
                                  \Rightarrow\mathcal L(|X-X'|).
$$
在有序紧区间用[方向的热导数 (3)](direction.md#结论)按这一概率平均，得到 $D^k Z_L^\circ\to D^k a(\rho)$，$k=0$ 时只需该文零阶的全偶宽度证明，$q=0$ 的读数恒为一。所有极限函数对缩放次数在 $[0,2]$ 上等度连续。再用体刚度连续得到 (1)，正极限上对数求导得 (2)。
