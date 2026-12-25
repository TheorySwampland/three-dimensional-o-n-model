# 周期压强超额的两道消边积分

**研究推导，待复核。** 在三维最近邻铁磁 XY 零场上取固定 $\beta>0$，目标取自由磁化率阈值 $\beta_\chi$。本页把[二进平均热迹](../entropy/mean.md)所需的量写成有限精度下两个相同混号场切口之间的预测方差。等式也适用于一般单位球面自旋及 Ising，不用临界输入。

## 有限表

取 $L\times B$ 周期柱 $G$，$B$ 是有限横截面，$L\ge4$ 为偶数。时间方向加倍得 $\widetilde G$。在 $\widetilde G$ 的第 $0,L$ 两道时间割上，同一横向位置 $i\in B$ 的边各有一个向量
$$
 S_i=\sqrt\beta(s_{0,i}+s_{1,i}),\qquad
 S'_i=\sqrt\beta(s_{L,i}+s_{L+1,i}).
$$
写 $S,S'$ 为整张表，$y$ 为同型实表，$0\le t\le1$。在无场 Boltzmann 权中乘
$$
  \exp\left\{ y\cdot(S+S')-\frac t2(|S|^2+|S'|^2) \right\} .           \tag{1}
$$
这是把两道全割的耦合都降到 $(1-t)\beta$，再给各端加场 $\sqrt\beta y_i$，并保留常数 $e^{-2t\beta |B|}$。记所得配分为 $A_t(y)$，协方差为 $C_t(y)=\operatorname{Cov}_{t,y}(S,S')$，两表的共同均值为 $\widehat m_t(y)$。在原柱只用一道割，乘 $\exp(y\cdot S-t|S|^2/2)$，配分和均值记为 $B_t(y)$ 与 $m_t(y)$。以 $\gamma_t$ 表示 $N(0,tI)$，取两种概率
$$
    d\widehat P_t=\frac{\sqrt{A_t(y)}\,d\gamma_t(y)}
                            {\int\sqrt{A_t}\,d\gamma_t},\qquad
    dP_t=\frac{B_t(y)}{Z_G}\,d\gamma_t(y).
$$
后者就是原周期柱上抽一次自旋，报告 $y=tS+\sqrt t\,N$，$N$ 为独立标准高斯。前者用双长柱配分的平方根。

令 $K$ 为普通层转移，$H(L;B)=\log\operatorname{Tr}(K/\|K\|)^L$，记
$$
  D(G)=2\log Z_G-\log Z_{\widetilde G}=2H(L;B)-H(2L;B).
$$
则 $C_t(y)\succeq0$，并且
$$
 \boxed{\begin{aligned}
 D(G)&=\int_0^1\widehat{\mathbb E}_t\operatorname{Tr} C_t\,dt\,,\\
 D(G)&=\int_0^1\mathbb E_t\big[\operatorname{Tr} C_t
                                   -|\widehat m_t-m_t|^2\big]dt .
 \end{aligned}}                                                     \tag{2}
$$
因此在真实报告上也有不带减项的上界。两行之间的期望各有指定的资料律。要把交叉协方差写成方差，须取**交换两道键的中垂面**。对偶 $L$，该面实际穿过第 $L/2,3L/2$ 道键。可把这两道键各用[高斯半边](../risk/cut.md#精确消边)拆开，取 $\mathcal M$ 为两张辅助高斯层。这样恰有
$$
       C_t(y)=\operatorname{Cov}_{t,y}
           \left(\mathbb E_{t,y}[S\mid\mathcal M]\right).           \tag{3}
$$
式 (3) 取高斯层的扩展律。一个坐标的 $(S_i,S'_i)$ 协方差就是两侧相同条件均值的方差。

## 积分证明

取原柱两个相邻时间层间的未扰动转移 $K$。用两端各一半的层内作用及完整层间作用。把其中一键层改为 $K_t(y)$，核上乘 $e^{y\cdot S-t|S|^2/2}$。它是对称正半定核，因为剩余层间核为 $\exp[(1-t)\beta\sum_i s_i\cdot s'_i]$，其幂级数逐项正半定。置
$$
       U_t=K^{(L-1)/2}K_t(y)K^{(L-1)/2}.
$$
则 $A_t=\operatorname{Tr}U_t^2$，$B_t=\operatorname{Tr}U_t$，均严格正。由于 $K_1(y)$ 为秩一，$\sqrt{A_1}=B_1$。这也可直接由完全删去两道割后两份长度 $L$ 的柱相互独立得到。又 $\int B_t\,d\gamma_t=Z_G$。因此
$$
  F(t):=\int \sqrt{A_t}\,d\gamma_t,
     \qquad F(0)=\sqrt{Z_{\widetilde G}},\qquad F(1)=Z_G .
$$

写 $\mathcal L=\partial_t+\Delta_y/2$，于是 $\mathcal L B_t=0$。由 (1) 的配方消去自项得
$$
  \frac{\mathcal L A_t}{A_t}=\langle S\cdot S'\rangle_{t,y}
     =|\widehat m_t|^2+\operatorname{Tr} C_t,\quad
  \nabla\log A_t=2\widehat m_t,\quad \nabla\log B_t=m_t .
$$
所以 $\mathcal L\sqrt{A_t}=\tfrac12\sqrt{A_t}\operatorname{Tr}C_t$，对 $2\log F(t)$ 积分给第一行。又
$$
  \frac{\mathcal L[B_t\log(A_t/B_t^2)]}{B_t}
     =\operatorname{Tr}C_t-|\widehat m_t-m_t|^2 ,
$$
在 $\gamma_t$ 下积分并除以 $Z_G$，左侧积分是 $\mathbb E_t\log(A_t/B_t^2)$ 的导数。此期望从 $-D(G)$ 到零，得到第二行。固定有限柱上自旋有界，全部微分的被积量受 $C e^{C|y|}$ 控制，允许高斯热方程积分并取端点。

等式也允许每一实分量各有单独的 $t_\alpha$，从全零沿任意单调分段光滑路径增至全一。积分相应换成 $\sum_\alpha\int (C_t)_{\alpha\alpha}\,dt_\alpha$，第二行减项逐坐标换成平方。可直接按积分核计算，(3) 的中切面保持原状。

## 三种形状与平均条件

在边长 $R=2^k$ 的立方体上依次加倍三个方向，每次用尚未加倍的一边作时间，令三次 (2) 的值为 $D_{k,j}$。设 $p_R$ 为周期每点对数配分，$p_\infty$ 为其体极限，$F_k^*=R^3(p_R-p_\infty)$。则
$$
   F_k^*=\sum_{l=0}^\infty 8^{-l}\sum_{j=1}^3 2^{-j}D_{k+l,j}.
$$
这是逐次加倍后单位体积的差再望远镜求和。于是 $\sup_k F_k^*<\infty$ 等价于 $\sup_{k,j}D_{k,j}<\infty$。对 $\mathcal A(f)=\sup_{n\ge2}n^{-1}\sum_{k=2}^n f_k$，同样有
$$
    \mathcal A(F^*)<\infty
    \quad\Longleftrightarrow\quad
     \max_{1\le j\le3}\mathcal A(D_{\cdot,j})<\infty .
$$
正向用首项，反向用 $\sum_{k\le n} D_{k+l,j}\le(n+l)\mathcal A(D_{\cdot,j})$。在一致有界的情形，[零绕数质量定理](../../ising-ii/winding.md)使 $D_{k,1}$ 单独即够，此时可只用 (2) 中一种形状。

这里仍须估计 (3) 的平均。仅由单点有界得到每个 $D_{k,j}=O(R^2)$，更强的 $o(R)$ 已可从[临界扭转](../../continuity/onset.md)及[周期贴片](../../continuity/winding.md)得到。困难在逐渐删边且两侧共享混号场时的预测，不能将协方差换成零场二点。
