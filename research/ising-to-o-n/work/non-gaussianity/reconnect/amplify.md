# 交替两根轴的平方读数可放大同一枚二荷

**研究推导，待复核。** 在[三类斜率](../arrival/gradient.md)的假设下，每一份斜率在两种混色分量上作一次正收缩。用两种不对易的收缩，在分开的尺度上逐次保留斜率或其补，再把有利的读数相加，可用绝对值不超过一的标量同时放大两种混色分量，放大倍数任意大。这里给出所需的极限次序及一条必要的全变差发散条件，尚未得到相反的上界。

## 结论

在三维最近邻模型的[偶周期磁化率端点](../../continuity/endpoint.md)，固定有限 $N\ge3$，假设 W 和[纯牛顿平台](../plateau/selector.md)。采用[磁极点](../arrival/polemode.md)的有限图、增边与两组非负权 $F_i,H_i$，写 $M=\sum_i F_i s_i$。取三根正交实轴 $X,Y,Z$，令
$$
   Q_i=X_i\binom{Y_i}{Z_i},\qquad
   Q_M=M_X\binom{M_Y}{M_Z},\qquad
   \mathcal D=\sigma\big(Z_i^2,(Y_i-Z_i)^2:i\in V\big).
$$
给定任意 $K>1$，可以取该有限图列和逐点 $\mathcal D$ 可测的实权 $U_i$，使
$$
   \boxed{\qquad
       |U_i|\le1,\qquad
       \left\|\sum_i H_i U_i Q_i-KQ_M\right\|_p\longrightarrow0
                        \quad (1\le p<\infty).
            \qquad}                                                 \tag{1}
$$
对任意预先指定的可数多个固定 $K$，可沿同一列实现，权按 $K$ 分别选择。特别地，若先取 $K$ 逐渐增大，再选对角列，则有
$$
 \begin{aligned}
   &\sum_i H_i\,\mathbb E\left|
            \mathbb E[X_iY_i M_X M_Y\mid\mathcal D]\right|
                                 \longrightarrow\infty ,\\
   &\sum_i H_i\,\mathbb E\left|
            \mathbb E[Q_i^{\mathsf T}Q_M\mid\mathcal D]\right|
                                 \longrightarrow\infty .
 \end{aligned}                                                       \tag{2}
$$
同时，取 $W_i=1-U_i/K$ 能使 $\max_i|W_i-1|\to0$ 确定地成立，而 $\sum_i H_i W_i Q_i\to0$ 于各固定次平均范数。式 (2) 用 (1) 乘相应的磁平方分量，和 $M$ 的高矩收敛即可。最后一条用了 $\sum_i H_i Q_i-Q_M\to0$。这些必要条件只涉及混色二荷，未要求任何同一真点四荷的归一化。

## 一组尺度

在 $Y,Z$ 平面中写
$$
   w_\phi=(\cos\phi,\sin\phi)^{\mathsf T},\qquad
   v_\phi=(-\sin\phi,\cos\phi)^{\mathsf T},\qquad
   P_\phi=w_\phi w_\phi^{\mathsf T}.
$$
取第二块为 $v_\phi$ 张成的一维空间，第一块为其正交补。由于格点自旋长度一，第一块的输入为
$$
                 r_i^\phi=1-(-\sin\phi\, Y_i+\cos\phi\, Z_i)^2 .
$$
故只用 $\phi=0,\pi/4$ 时均只读 $\mathcal D$。取[梯度构造 (5)–(6)](../arrival/gradient.md#路径上的平方与格点两腿)的 $S_i^\phi$。在 $X,w_\phi$ 的乘积上其乘子趋于一，在 $X,v_\phi$ 的乘积上趋于 $c=1/N$。于是这一组尺度给出
$$
      T_\phi=P_\phi+c(I-P_\phi)
$$
作用在列向量 $Q$ 上。这里需要在任意固定光滑测试下使用这一结论，说明如下。

在增边以前的连续极限上，记 $\mathcal Q$ 为 $Q_i$ 按 $1/(R^3 b_R)$ 定标后的向量场，故在三根牛顿高斯场上，它是相应两份混色乘积乘共同的 $\alpha/2$。固定张量原窗 $h$，另取非负光滑紧支窗 $v$，使 $v=1$ 于 $\operatorname{supp}h$ 的邻域。用 $v$ 作梯度构造的最外约束，取 $S^\phi=V_g/v$，零点延为零。按[有限正和的选择](../arrival/rectify.md#层的次序与窗的约束)，$V_g$ 支在 $\{v>0\}$ 的紧子集，$0\le S^\phi\le1$。每次选好一份柱函数后，$S^\phi$ 是有限个确定光滑窗乘有界随机系数的和。

对于支在 $\{v=1\}$ 内部的任意固定光滑测试 $u$，可同时对有限多个 $u$ 得
$$
          \mathcal Q(u S^\phi)-T_\phi\mathcal Q(u)
                        \longrightarrow0\quad\text{于二阶均方} .     \tag{3}
$$
确实先让连续位置积分最内一层的半径趋零。在该层把输入 $\mathcal Q$ 改成 $u\mathcal Q$，则 $u$ 可移到平滑核的中心。误差要在固定窗下趋零，需略作估计。取[近似单位](../arrival/rectify.md#一层的系数变换) $\eta$ 为偶函数，半径 $l$ 的逐点误差为
$$
      g(lD(\eta_{l,x}))\
                   \mathcal Q((u-u(x))\eta_{l,x}).
$$
它均值为零，由某一混色反号即可。二阶矩一致有界，因为 $|u-u(x)|\le C l$ 而 $\mathcal Q$ 的协方差为常数乘牛顿核的平方。对于两个固定不同中心，协方差趋零，由[双球交叉算子的范数](../arrival/rectify.md#两个小球)为 $O(l/|x-y|)$ 即得，故在固定窗下积分时二阶均方趋零。如此逐层，每次 $u$ 都作为固定光滑乘子保留下来。最后直接按原构造作有限和逼近，同时保留这有限个测试即可。最外层取略小于 $v$ 的窗并令其趋近 $v$，乘 $u$ 后趋近 $u$。

对固定的磁极点余量 $\delta$，上述逼近乘 $\delta/c_h$ 后在增边律下也可用于任意固定阶平均范数。依概率转移与[梯度构造](../arrival/gradient.md#路径上的平方与格点两腿)相同。高矩可先在格点上对固定柱函数统一控制，按旋转后的正交基给定绝对值和各轴开边。此时 $u S^\phi$ 读数的块符号多项式各项系数的绝对值不超过用确定窗 $\|u\|_\infty v$ 时的系数，故任意偶次矩均受相应全窗控制。该全窗有固定阶高矩界。固定柱函数又是有限个确定窗乘有界系数的和，可从格点传到连续极限。

## 依次使用多组尺度

给定有限个角度 $\phi_1,\ldots,\phi_m$，每一组用不同的尺度，各组独立选择确定的柱函数，输入均用原场相应的 $r^{\phi_j}$。在有限图上可同时实现对任意子集 $J\subset\{1,\ldots,m\}$，
$$
       \sum_i H_i Q_i\prod_{j\in J}S_i^{\phi_j}
              -\left(\prod_{j\in J}^{\longrightarrow}
                         T_{\phi_j}\right)Q_M\ \longrightarrow0     \tag{4}
$$
于任意固定阶平均范数，矩阵从左到右按下标增序。

为证，固定 $\delta$，先取格距极限，再按下标从小到大取各组极限。第一组以外各组固定时，它们的乘积乘 $h$ 是有限个支在 $\operatorname{supp}h$ 内的光滑测试乘有界随机系数的和。因此 (3) 可移出第一组的矩阵，下一组同理。具体选择先定最外一组，再向内依次满足所有已定测试的精度。无需给不同角度的混合权同时给定一套符号开边，取每一组的极限时只用该组自己的正交基。最后令 $\delta\downarrow0$，使用磁极点的无迹二次型极限，即得 (4)。

将同一角度的相邻 $d$ 组斜率乘起来，记结果为 $B_i$，则 $0\le B_i\le1$，对应矩阵为 $P_\phi+c^d(I-P_\phi)$。其补 $1-B_i$ 对应矩阵为 $(1-c^d)(I-P_\phi)$。选有限多个互不重叠的这样的组段，在各段选 $B_i$ 或 $1-B_i$，将乘积展开后对每项用 (4)。再令 $d\to\infty$，即可在每段分别得到 $P_\phi$ 或 $I-P_\phi$。这里重复同一角度时用不同半径的柱函数。

## 两种选择的展开

取奇数 $k\ge3$ 段，各段角度按 $0,\pi/4,0,\pi/4,\ldots,0$ 交替。对 $\omega\in\{0,1\}^k$ 写
$$
 \begin{aligned}
     u_\omega(i)&=\prod_{j=1}^k
           B_{j,i}^{\omega_j}(1-B_{j,i})^{1-\omega_j},\\
     T_\omega&=\prod_{j=1}^k
            \big(\omega_j P_{\phi_j}
                         +(1-\omega_j)(I-P_{\phi_j})\big) .
 \end{aligned}
$$
位置权非负，逐点对 $\omega$ 求和恰为一。取
$$
          U_i^*=\sum_\omega
                  \operatorname{sgn}(\operatorname{tr}T_\omega)\,
                           u_\omega(i),\qquad \operatorname{sgn}(0)=0 .
$$
于是 $|U_i^*|\le1$。每两个相邻投影的单位向量内积绝对值均是 $2^{-1/2}$。首尾投影不同的项迹为零。首尾相同时，$T_\omega$ 是该首投影乘 $\pm2^{-(k-1)/2}$，每种首投影有 $2^{k-2}$ 份。故
$$
       \sum_\omega\operatorname{sgn}(\operatorname{tr}T_\omega)
                       T_\omega=2^{(k-3)/2}I .
$$
当右侧系数不小于 $K$ 时，将 $U_i^*$ 乘 $K\,2^{-(k-3)/2}$，由 (4) 及有限项展开即得 (1)。

## 条件符号的限制

对单独一种角度，若按该组的正交基给定全部绝对值，则 $X_i M_X$ 和同一基中另一根实轴的对应量的乘积有非负条件均值，总质量受磁极点控制。两种输入一起读时，这个论证不再适用。即便再给出全部坐标绝对值，第二种平方一般还给出 $Y_i Z_i$，从而保留的是 $Y,Z$ 同时反号的自由度。若在各点取这两坐标的一个代表 $a_i\in\mathbb R^2$，则余下符号的边强为 $J'_{ij} a_i^{\mathsf T}a_j$，其中 $J'$ 是增边后的实际耦合。它可有负号。因而要用 (2) 排除 W，还需另证有号条件均值的控制。
