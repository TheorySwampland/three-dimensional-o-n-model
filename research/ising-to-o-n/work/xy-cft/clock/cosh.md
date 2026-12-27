# 两色簇号的逐次倾斜和转角

**有限图推导，待复核。** 为[方环接线紧性](shell.md#真图中的一项尾)作一次平滑转角。以下矩阵估计不受大簇接触许多小簇的单向求和影响。要在三维原格上完成紧性，还需对带方向的系数和作估计。

## 按顶点次序计算

取独立公平号 $\epsilon_1,\ldots,\epsilon_m$。对 $i<j$ 取任意实系数 $a_{ij},c_{ij}$，零项也允许，记
$$
  b_j=\sum_{i<j}|a_{ij}|,\qquad
  I=\sum_{i<j}a_{ij}\epsilon_i\epsilon_j,\qquad
  D=\sum_{i<j}c_{ij}\epsilon_i\epsilon_j.
$$
有
$$
 \boxed{\begin{aligned}
 \log E e^{I-D}
    &\ge \tfrac12\sum_{i<j}a_{ij}^2-\mathcal E,\\
 \mathcal E
    &=\tfrac1{12}\sum_j b_j^4
       +\sum_{k<i<j}|a_{ij}a_{kj}|\min(1,b_i)
       +\sum_{i<j}|c_{ij}|\min(1,b_j).
 \end{aligned}}                                                     \tag{1}
$$
首项也可将 $b_j^4/12$ 换为它同 $b_j^2/2$ 的最小值。需要小余项时，可将一个与许多小顶点相接的大顶点放在它们之前。比如一张只有中心至叶子的星形图且 $D=0$，误差只收各边的四次幂之和。

取试验律 $Q$，按次序让第 $j$ 个符号给定过去时用场
$$
                       h_j=\sum_{i<j}a_{ij}\epsilon_i .
$$
即其两概率为 $\exp(\pm h_j)/(2\cosh h_j)$。故 $dQ/dP=\exp(I-\sum_j\log\cosh h_j)$，$P$ 是独立公平律。由 Jensen，
$$
       \log E_P e^{I-D}\ge \sum_j E_Q\log\cosh h_j-E_QD .
$$
对任意 $k<i$ 有 $|E_Q\epsilon_k\epsilon_i|\le\min(1,b_i)$，因为给定过去时第 $i$ 个号的均值为 $\tanh h_i$。使用
$$
  E_Q h_j^2=\sum_{i<j}a_{ij}^2+2\sum_{k<i<j}a_{ij}a_{kj}E_Q\epsilon_k\epsilon_i
$$
及 $\log\cosh h\ge h^2/2-\min(h^4/12,h^2/2)$ 即得 (1)。后一个不等式由 $1-(\log\cosh h)''=\tanh^2 h\le h^2$ 积两次及非负性得到。这个证明也允许在给出全部系数后再排次序。

## 固定振幅的两端变号

取有限零场铁磁 XY 图，两组端 $U,V$ 都固定至 $X+$，其余点自由。记 $\mu$ 为该条件律，$d_i=X_i^2$，$j(d)$ 为给出 $d$ 后两端在 $X$ 号图中分别接线的有效耦合。具体地，两端改成 $X+,X-$ 时，固定 $d$ 的两色符号配分之比为 $e^{-2j(d)}$。这里 $Y$ 号配分未变。取函数 $\chi$ 在 $U,V$ 分别为 $0,\pi$，其余任意。逐点将角由 $\theta_i$ 变到 $\theta_i+\chi_i$。写 $\alpha_{ij}=\chi_j-\chi_i$，对每条无向边选一顺序。令
$$
 \begin{aligned}
   I&=\sum_{ij}J_{ij}\sin\alpha_{ij}(X_jY_i-X_iY_j),\\
   D_{\rm all}&=\sum_{ij}J_{ij}(1-\cos\alpha_{ij})(X_iX_j+Y_iY_j),\\
   I_1&=\sum_{ij}J_{ij}\alpha_{ij}(X_jY_i-X_iY_j),\qquad
   D_2=\tfrac12\sum_{ij}J_{ij}\alpha_{ij}^2(X_iX_j+Y_iY_j).
 \end{aligned}
$$
$e^{I-D_{\rm all}}$ 是在原自旋上计算的权之比。**一般不等于**逐份固定振幅后的变号配分比，因为旋转改变内部点的振幅。可以使用的是对任意非负振幅函数 $g$ 的精确恒等式
$$
       E_\mu[g(d)e^{-2j(d)}]
          = E_\mu[g(d^\chi)e^{I-D_{\rm all}}],
                 \qquad d_i^\chi=\cos^2(\theta_i+\chi_i).           \tag{2}
$$
特别，直接把 $g(d)$ 留在右端会丢掉一项。

## 以半转角为对称轴

有一种条件比较适用于不被中间旋转改变的记录。记 $\rho_+$ 是 $\mu$ 的振幅边缘，$\rho_-$ 是两端 $X+,X-$ 时的振幅概率律。对任意仅用 $\chi_i\in\pi\mathbb Z$ 的点上振幅的事件域 $\mathcal A$，有
$$
 \begin{aligned}
   E_\mu\!\left[-\log E_\mu[e^{-2j(d)}\mid\mathcal A]\right]
                &\le E_\mu D_{\rm all}-\tfrac12 E_\mu I^2+E_\mu\mathcal E ,\\
 D_{\rm KL}((\rho_+)_{\mathcal A}\Vert(\rho_-)_{\mathcal A})
                &\le E_\mu D_{\rm all}-\tfrac12 E_\mu I^2+E_\mu\mathcal E .
 \end{aligned}                                                       \tag{3}
$$
这里 $\mathcal E$ 用下述系数。给全部振幅和两色 FK 开闭，不读簇号。把所有接到 $U$ 或 $V$ 的 $X$ 簇合成一枚顶点。其号本为正，但可以把这枚号也取成独立公平号，因为所有自旋同时反号不改变 $I,D_{\rm all}$。其它每枚簇各给一位。$I$ 的系数恰由每条边的两项取相应振幅之积和带方向的 $\sin\alpha_{ij}$，按所属异色簇对合并。$D_{\rm all}$ 的同色同簇项给常数 $D_0$，其余按所属同色簇对合并，给出 (1) 中的 $D$。因此在所给资料下 $E[I^2\mid d,\mathrm{FK}]=\sum a_{ij}^2$，$E[D_{\rm all}\mid d,\mathrm{FK}]=D_0$。由 (2) 及所取 $\mathcal A$ 的不变性，左侧的条件期望也等于 $E_\mu[e^{I-D_{\rm all}}\mid\mathcal A]$。对更精细的振幅和开闭资料使用 $-\log$ 的条件 Jensen，再代入 (1) 即得首式。相对熵在首式左侧之外只多一项 $\log E_\mu e^{-2j(d)}\le0$。

在三维固定倍数立方环上取 $|\alpha_{ij}|\le C/R$，只有 $O(R^3)$ 条活动边。转动速度 $\chi$ 的 Ward 恒等式给
$$
              2 E_\mu D_2-E_\mu I_1^2=\pi^2\mathcal T(U,V).
$$
这是把转角先乘同一参数，在零点对配分对数求二阶导数。单位速度取两端相对角，故系数为 $\pi^2$。于是 $E_\mu I_1^2\le C R$。同样对任意实边相位 $v$，零点是相位配分的最大点，由 Bessel 展开逐项取绝对值即知，故对应电流二阶矩至多 $\sum_e J_ev_e^2$，电流均值由反射为零。取 $v_e=\sin\alpha_e-\alpha_e$ 得 $\|I-I_1\|_2\le C R^{-3/2}$。再用 $|D_{\rm all}-D_2|\le C/R$，由[全尺度曲率](../cofinal/bound.md)得
$$
               E_\mu D_{\rm all}-\tfrac12 E_\mu I^2\le C .
$$

(3) 的首式若能对**整份**振幅成立且 $E_\mu\mathcal E$ 有界，就能用[退火振幅的支配](../channel/sign.md#退火时可给定小带外振幅)控制普通律的 $j(d)$。目前既未控制该四次余项，也不能直接从 (2) 读出整份振幅的比较。这里保留了有限图的矩阵下界及其在未转动区上的熵推论。
