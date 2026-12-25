# 在一份白噪声中同时报告各色时的对数似然

**研究推导，待复核。** 给定所有实轴的绝对值后，可在同一份白噪声中报告各轴的和。熵与逐轴报告的熵之和只相差一个由异色二点乘积控制的非负量。对数似然的误差还能乘固定次数的普通磁窗。在三维牛顿平台上，这使一个等系数报告同时具有两种性质。它能恢复每根轴的磁场，但相对纯噪声的对数似然与任意无迹磁二次型的协方差可以趋零。后一结论与[只报一根轴](../plateau/unread.md#给定全部振幅的原图公式)的响应不同。

## 在任意有限图上加入一个信号

设 $U_i=c_i\sigma_i$，$c_i\ge0$，$\sigma$ 为任意有限铁磁 Ising 表，允许实场以及零系数，记 $C^U$ 为去掉实场以后的 $U$ 的协方差矩阵。$V$ 独立于 $U$，由另外任意固定数目的此类独立表相加得到，$C^V$ 是相应零场协方差之和。允许只在部分位置作报告。取独立标准正态向量 $W$，置
$$
       O=W+U+V,\qquad O_U=W+U,\qquad O_V=W+V .
$$
记 $\mathcal F(U)=D(\operatorname{Law}(O_U)\Vert\operatorname{Law}(W))$，对数密度比为
$$
       \Psi_U(y)=\log\mathbb E\exp(y\cdot U-|U|^2/2).
$$
则
$$
     \boxed{\qquad
       I(U;V\mid O)\le\tfrac12\operatorname{tr}(C^U C^V) .
             \qquad}                                                \tag{1}
$$
并且 $\mathcal F(U+V)-\mathcal F(U)-\mathcal F(V)$ 恰为 $I(U;V\mid O)+\mathbb E U\cdot\mathbb E V$。

先减去两表的均值，不改条件互信息。平移以后的表仍记作 $U,V$。由独立性，
$$
       I(U;V\mid O)=I(U;O_U)-I(U;O).
$$
在 $I(U;O)$ 中，用接收 $O_U$ 时的后验核代替接收 $O$ 时的后验核，仍在真实 $O$ 处代入。扣去一份后验相对熵，得到下界。由
$\log(dP_{U\mid O_U=y}/dP_U)=y\cdot U-|U|^2/2-\Psi_U(y)$，
上述互信息差至多为
$$
                \mathbb E[\Psi_U(O_U+V)-\Psi_U(O_U)] ,
$$
因为 $\mathbb E U\cdot V=0$。

$\Psi_U$ 的 Hessian 是后验协方差。固定 $y$ 时，对原符号的似然只增加实场。这里即使用了中心化，$-|U|^2/2$ 在每个符号上仍是常数加一次项。由铁磁性和 [Ding、Song、Sun 定理 1.1](https://arxiv.org/pdf/2107.09243#page=2)，
$$
          0\le\partial_i\partial_j\Psi_U(y)\le C^U_{ij}.
$$
这是逐元比较。对任意光滑 $g$，
$$
       \big|\mathbb E[V_i g(V)]\big|
               \le\sum_j C^V_{ij}\sup|\partial_j g|.
$$
事实上先只用一张符号表，把 $i$ 处钉为正与负。给其它号取单调耦合，函数值之差至多为各点坐标差乘相应的导数上界再求和。两种条件均值之差乘回第 $i$ 点的二值协方差系数，右边即为真实协方差的加权和，再去实场。多张表时对每一份用此法并相加。

给定 $O_U$，令 $g(V)=\partial_i\Psi_U(O_U+sV)$。由以上两式，
$$
      \frac{d}{ds}\mathbb E\Psi_U(O_U+sV)
                        \le s\sum_{ij}C^U_{ij} C^V_{ij}.
$$
从零积到一即得 (1)。最后对任意独立信号有
$\mathcal F(U)=\mathbb E|U|^2/2-I(U;O_U)$，
再用互信息链式法则，得到所述熵差等式。

## 对数似然的误差

以下 $P$ 是零场各表和共同报告 $O$ 的联合律，令
$$
       R=P_O P_{U\mid O}P_{V\mid O},\qquad
                  L=\log(dP/dR).
$$
可把 $U,V$ 保留为各自整套符号，密度比相同。令
$J=\tfrac12\operatorname{tr}(C^U C^V)$。有
$$
   \boxed{\begin{aligned}
       \Psi_{U+V}(O)
          &=\Psi_U(O_U)+\Psi_V(O_V)+U\cdot V+L,\\
       \mathbb E_P L&=I_P(U;V\mid O)\le J,\qquad
                     \mathbb E_P|L|\le J+\sqrt{2J}.
   \end{aligned}}                                                    \tag{2}
$$
首式把密度比写为 $\varphi(W)p_O(O)/(p_{O_U}(O_U)p_{O_V}(O_V))$ 即得，$\varphi$ 为标准正态密度。第二式使用一般估计
$$
        \mathbb E_\nu|\log(d\nu/d\rho)|
                   \le D(\nu\Vert\rho)+\sqrt{2D(\nu\Vert\rho)} .
$$
确实负部的一次积分至多为全变差，因 $-r\log r\le1-r$ 在 $0\le r\le1$ 成立，再用 Pinsker 不等式。

只改变各张符号表的实外场，报告机制不变，得到 $P^*$。令 $D_*=D(P^*\Vert P)$。即使 $L$ 仍用原来的零场对数比，也有
$$
        \boxed{\qquad
              \mathbb E_{P^*}|L|\le C(1+J+D_*).
                  \qquad}                                          \tag{3}
$$
由链式法则，
$$
  \begin{aligned}
   D(P^*\Vert R)={}&D(P^*_O\Vert P_O)+I_{P^*}(U;V\mid O)\\
      &+\mathbb E_{P^*_O}\left[
       D(P^*_{U\mid O}\Vert P_{U\mid O})+
       D(P^*_{V\mid O}\Vert P_{V\mid O})\right]\le J+3D_* .
  \end{aligned}
$$
这里三个相对熵各由原联合相对熵控制，互信息则用 (1)。将 $L$ 写成 $P^*$ 对 $R$ 和对 $P$ 的两个对数比之差，应用 (2) 后的一般估计即得。

## 磁窗加权

取三维最近邻球面、任意固定有限 $N\ge3$、[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$、W 和[纯牛顿平台](../plateau/selector.md)，用可积二荷纪录。先取偶周期热力学极限，再送格距，或按该次序选取有限图。记 $n=R^3$，$s_i^j$ 为实际单位自旋的第 $j$ 个实坐标。给出全图所有轴的绝对值表 $\mathcal A$，此时各轴符号是独立的零场铁磁 Ising 表。取固定开盒 $B$，在 $i/R\in B$ 作共同报告，
$$
       U_{j,i}=\sqrt{2t/(n g_R)}\,c_j s_i^j,\qquad
       O=W+\sum_{j=1}^N U_j,\qquad O_j=W+U_j,\qquad
                    c_j\ge0,\quad\sum_j c_j^2=1.
$$
给定 $\mathcal A$ 以后，$\Psi$ 是 $O$ 相对纯噪声的对数密度，$\Psi_j$ 是 $O_j$ 的相应对数密度。置
$$
      \theta=t b_R/g_R,\qquad
          \mathcal D=\Psi(O)-\sum_j\Psi_j(O_j).
$$
取任意固定个普通磁窗
$$
            M_j(f)=\frac{\sqrt2}{n\sqrt{g_R}}
                                \sum_i f(i/R)s_i^j ,
                    \qquad f\in C_c^\infty ,
$$
令 $P$ 是这些读数的任一固定次数至多 $k$ 的多项式。则当 $0<\theta\le1$ 时，
$$
    \boxed{\qquad
            \mathbb E[|P|\,|\mathcal D|]
                   \le C_P\theta(1+|\log\theta|^k) .
                \qquad}                                            \tag{4}
$$
常数可依赖 $N$、各窗及 $B$，不依赖 $c_j$。当 $\theta$ 只要求有界时，左端一致有界。

确实逐张加入 $U_j$，在 (2) 取 $U=U_j,\ V=\sum_{k<j}U_k$。全部 $O_j$ 共用实际同一份 $W$。此时 $2J$ 是给定 $\mathcal A$ 后 $U\cdot V$ 的二阶矩，各交叉项为零。无条件下 $U\cdot V$ 是有限个跨色张量读数乘 $O(\theta)$ 的和，在每个固定阶平均范数内皆为 $O(\theta)$。这是由[无迹张量的固定阶矩](../frequency/residual.md#等式)及定标直接得到，盒指标可以用光滑非负包络和条件符号的非负偶矩放大。由 (2) 于是有 $\mathbb E|\mathcal D|\lesssim\theta+\theta^2$。

现在用这些磁窗任意固定实线性组合的指数 $e^T$ 倾斜全图。所有这些指数的固定次矩一致有界，可将窗分成各轴的正负部后用 Hölder 和[实色的磁矩界](../../continuity/real-wick.md)。全图相对熵一致有界。给定 $\mathcal A$ 后每张表添的是确定实场，故可用 (3)，其中 $D_*$ 在倾斜后振幅边缘下的平均由全图相对熵上控。$J$ 在该边缘下的平均由未倾斜的张量四阶矩和 Cauchy 仍为 $O_T(\theta^2)$。故 $\mathbb E e^T|\mathcal D|\le C_T(1+\theta^2)$。

令 $T_0$ 为全部磁窗读数绝对值之和，$e^{T_0}$ 被有限个上述指数之和上控。在 $T_0\le 2|\log\theta|$ 时用未倾斜的一次界，在余下区域用 $(1+T_0^k)\mathbf1_{\{T_0>2|\log\theta|\}}\le C_k\theta e^{T_0}$，得到 (4)。

还有一个不带磁窗的版本，可以仅在实际收到的 $O$ 处计算所有对数密度。
$$
         \mathbb E\left|\Psi(O)-\sum_j\Psi_j(O)\right|
                                       \lesssim\theta+\theta^2 .
                                                                    \tag{5}
$$
对每个 $j$ 取 $U=U_j,\ V=\sum_{k\ne j}U_k$，在 $O_U$ 处展开 $\Psi_U(O_U+V)$。一次项 $\nabla\Psi_U(O_U)\cdot V$ 在固定绝对值后均值为零，二阶矩不超过 $2J$，因为梯度正是 $U$ 的后验均值，其协方差按半正定序不超过 $C^U$，且与 $V$ 独立。余项非负，由 (1) 证明中对平移的估计，均值至多为 $J$。与未倾斜的 (4) 相加即可。

## 等系数报告的两个性质

取 $c_j=1/\sqrt N$。对任意实对称无迹 $N$ 阶矩阵 $Q$ 及光滑紧支实窗 $f,g$，有
$$
  \boxed{\quad
      |\mathbb E[(M(f)^{\mathsf T}Q M(g))\Psi(O)]|
                            \lesssim_{Q,f,g}\theta(1+|\log\theta|^2)
                          \quad(0<\theta\le1).
               \quad}                                              \tag{6}
$$
对角项由置换对称相消。非对角项在 $\Psi_j(O_j)$ 上分别为零，因为可以把没有单独报告的一根轴反号。故 (4) 给出 (6)。若 $c_j$ 不全相同，非对角项仍然适用。等系数时，$\Psi$ 换成给定 $\mathcal A$ 后的相对熵，则 (6) 左边恰为零，由反号及置换即可。

同时，可选 $t=t_R\downarrow0$ 足够慢，使仅由 $\mathcal A,O$ 就能在二阶平均下预测任意固定组 $\operatorname{supp}f\subset B$ 的全部 $M_j(f)$，误差趋零。实际只需每根轴给出一张稀疏集合。确实用[一根轴的选择](mask.md#抽签或高斯报告)，在构造第 $j$ 张集合 $D_j$ 时取正块为该轴，梯度体积端值取零。于是
$$
  \mathbb E |D_j|/n\to0,\qquad
      M_j(f\mathbf1_{D_j})=M_j(f)+o_{L^2}(1),\qquad
      M_k(f\mathbf1_{D_j})=o_{L^2}(1)\quad(k\ne j).
$$
末式用[普通磁腿的斜率 (1)](../arrival/oneaxis.md#权和结论)，在 $D_j$ 上正块斜率大于 $1/2$，而其它轴的目标斜率为零。故可用
$$
              \sqrt{N/(t_R n)}
                     \sum_{i\in D_j} f(i/R) O_i
$$
作预测，只需 $\max_j\mathbb E|D_j|/n=o(t_R)$。因 $b_R/g_R$ 有界，此时 (6) 的右边趋零。还允许固定给定任意严格正的 $c_j$，把预测公式中的 $\sqrt N$ 换成 $1/c_j$。

作为对比，在 $c_1=1$ 且其余系数为零时，对非负非零 $f$ 且 $G(f,f)=1$，每个固定 $t>0$ 都有
$$
      \liminf_R\mathbb E[(M_1(f)^2-M_2(f)^2)\Psi(O)]=+\infty .
$$
确实将对数似然换成给定 $\mathcal A$ 后的熵，已由[任意剂量的发散 (5)](mask.md#每个固定正剂量的熵都发散)得到。另多的条件协方差 $\operatorname{Cov}(M_1(f)^2,\Psi(O)\mid\mathcal A)$ 非负。固定噪声后 $\Psi(O)$ 作为第一色符号函数超模，见[高斯报告的符号比较](gaussian.md#符号图的超模序)。用第一色的任一对号积作边作用向上扰动，固定测试的期望不减，故相应协方差非负，按 $M_1(f)^2$ 展开即可。可对单轴和等系数报告同时取一列充分慢的 $t_R\downarrow0$，使单轴仍发散。

式 (6) 只控制无迹磁二次型。等系数报告可能与 $|M(f)|^2$ 有很大的协方差，也未说明给出绝对值后的**总熵**有界。
