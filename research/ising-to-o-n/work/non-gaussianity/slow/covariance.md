# 稀疏泊松报告后的振幅协方差算子

**研究推导，待复核。** 三维最近邻铁磁球面模型，$N=3,4$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$。记 $m_s=s^3 b_s$，$p=\limsup_j j^{-1}\log_2 m_{2^j}<2$，不要求磁场 Wick。用 [A 块振幅的泊松报告](../twoplane/poisson.md#每点一个计数)，两块 $A,B$ 各一或二维。记 $a_i=|s_i^A|^2$，$\mathbb E_t$ 表读到时刻 $t$ 后的真实物理条件均值，$C_{ij}(t)=\operatorname{Cov}_t(a_i,a_j)$。下面以 $O_M(R^{-M})$ 表任意指定的负幂费用，$M$ 可在选取充分大周期图以前给定。所有报告概率先在真空律下计算。

## 报告与尺度

给定大参数 $R$，在至多多项式个预定格点上，以确定的非负速率 $v_i(t)a_i$ 连续读泊松计数 $K_i(t)$，$0\le t\le1$。令 $V_i(t)=\int_0^t v_i(u)\,du$。假设对某个固定 $\sigma>0$ 有
$$
                         \max_i V_i(1)\le R^{-\sigma}.             \tag{1}
$$
允许分批读取，只用累计速率上界。再给至多多项式个盒 $D$，各有整数半径 $S\le R$，中心可不同。以 $C_D(t)$ 表限制在盒内的主子阵，$Y_S=\sum_{x\in Q_S}\langle z_0^2\bar z_x^2\rangle$ 用原无限体积值，$z$ 为平面复坐标。取
$$
      0<\alpha<\beta<\sigma/3,\qquad
      0<\omega<\min\{\sigma-3\beta,\,\alpha(2-p)/2\}.
$$
则同时对全部这样的 $D$，除概率 $O_M(R^{-M})$ 外，
$$
 \boxed{\quad
        \sup_t\|C_D(t)\|_{\rm op}
               \lesssim_M R^{3\alpha}
                          +R^{-\omega/3} \sqrt{S^3 Y_S}.
        \quad}                                                     \tag{2}
$$
特别在 $m_S\ge R^\sigma$，且 $Y_S\lesssim S^3 b_S^2$ 时，(2) 比 $m_S$ 小一固定幂。后一个条件例如由 $b_l\le C(S/l)^\rho b_S$、$\rho<3/2$ 直接得到。也允许第二项有足够小的幂次损失后仍比 $m_S$ 小一幂。

## 小盒中的任意外部

取 $L=\lfloor R^\alpha\rfloor$ 或 $\lfloor R^\beta\rfloor$。除概率 $O_M(R^{-M})$ 外，在任何所需的 $i+Q_{2L}$ 内，报告计数的总和在全部时刻都不超过常数 $k_M$。确实给定真自旋，终端总和由均值至多 $C R^{3\beta-\sigma}$ 的泊松变量支配。对多项式多个点取并即可。以下固定这样的报告数上界。

在 $i+Q_{2L}$ 内仍是原图，在外部可有任意零场铁磁图及任意确定平方半径，或给定任意一组外部的两块振幅。内外可乘任意已有的报告权 $\prod_j a_j^{K_j(t)}e^{-V_j(t)a_j}$。内盒外不要求稀疏。若该盒内没有计数，则
$$
            \left|\langle a_i\rangle-\frac{\dim A}N\right|
                       \lesssim_M R^{-\omega}.                     \tag{3}
$$
这里只固定外振幅而不固定外角，给定外振幅时模型各块角度耦合非负。

事实上在 $[L,3L/2]$ 内可选整数半径 $l$，使 $i+Q_l$ 内所有有报告的点离边界至少 $c_M L$，只须在至多 $k_M$ 个半径之间取一个空档。用[振幅的两种极端边界](../twoplane/quiet.md#一处振幅的两种极端边界)，均值介于外邻全锁到 $A$ 轴和全锁到 $B$ 轴的读数之间，保留内盒权。该处的比较也适用于任意有限外图，先给定其所有所需振幅即可。两个极端下，不加报告的振幅表可按偏序耦合。在 $i$ 及各有报告的内点，平均差至多 $C_M R^{-\omega}$，由[对齐边界 (1)](boundary.md#对齐边界)及盒嵌套得出。

写 $W=\prod_{j\in i+Q_l}a_j^{K_j(t)}$，有 $0\le W\le1$，忽略 $e^{-V a}$ 的相对误差为 $O(R^{3\beta-\sigma})$。在两个极端及原零场上 $\mathbb E W\ge c_M$，因为给定其它自旋时单点振幅密度相对 Beta 先验有固定正下界，用到的点与次数都不超过 $k_M$。两极端上 $W$ 和 $a_i W$ 的期望差均为 $O_M(R^{-\omega})$，用上述耦合及逐坐标 Lipschitz 即可。有计数时共同的内点权仍可把 $a_i$ 推离 $\dim A/N$。精确地，记
$$
              h_{i,l}(K)=
                \frac{\mathbb E_\pi[a_i W]}{\mathbb E_\pi W},
$$
其中 $\pi$ 为原无限体积零场。一般结论为
$$
        \boxed{\quad|\langle a_i\rangle-h_{i,l}(K)|
                            \lesssim_M R^{-\omega} .\quad}          \tag{4}
$$
原零场的振幅在两个极端之间，所以上述两份乘积比较也适用于它与任一极端。(3) 只在所选内盒没有计数时使用，(4) 允许点 $i$ 自己也有计数。以后比较两份内盒及计数都相同的律，用的是 (4)。

## 远对与总和

对 $C_{ij}$，若 $|i-j|_\infty>2\lfloor R^\alpha\rfloor$，以 $L=\lfloor R^\alpha\rfloor$ 取 (4)，有无条件于 $a_j$ 的两份均值都在同一参照值附近。因此
$$
              0\le C_{ij}(t)\lesssim_M R^{-\omega}.
$$
非负性由后验振幅 FKG。近对逐行和至多 $C R^{3\alpha}$。在每个盒 $D$ 中令 $A_D=\sum_{i\in D}(a_i-\dim A/N)$。由[二荷自身的矩 (1)](../../large-charge/tensorhardy.md#结论)及内部旋转，对每个固定 $d\ge2$ 有 $\|A_D\|_d\lesssim_d\sqrt{S^3Y_S}$。可先固定 $R$ 及指定的矩阶再取充分大周期图。故由 Doob 及 Markov，除概率 $O_M(R^{-M})$ 外，
$$
           \sup_t\sum_{i,j\in D} C_{ij}(t)
             \le\sup_t \mathbb E_t A_D^2
             \le R^{\omega/3} S^3 Y_S .
$$
对所需各盒取并只要把 $d$ 预先取大即可。远对部分的 Hilbert–Schmidt 范数平方至多是此上界乘 $C_M R^{-\omega}$，与近对合并即得 (2)。
