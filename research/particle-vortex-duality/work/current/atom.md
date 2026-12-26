# 严格分离的两流匹配与磁二点的原点质量

**研究推导，待复核。** 三维全格自由 XY，$R\to\infty$，$0<\beta_R\le\beta_\chi$ 可变。下面只比较支撑相隔**严格正距离**的两流。用[磁盒比的幂次下界](../bound/ratio.md)排除无磁接触列上的有界电荷尺度。这里不假设任何重叠流窗的方差上界，也不需要紧支沿一面相切的[平坦测试](../match/flat.md)。

## 结论

写 $G_R$ 为点积二点，$g_R(l)=G_R(l e_0)$，按同温的自由态取
$$
    X_R(m)=\sum_{|x|_\infty\le m}G_R(x),\qquad
    \nu_R=R^{-3}z_R^2\sum_xG_R(x)\delta_{x/R}.
$$
磁场用 $R^{-3}z_R$ 乘自旋求和。设逐紧盒磁二阶矩有界，并有一对非负同色磁测试，支撑相隔正距离且协方差下极限严格为正。可在任意一份使 $\nu_R$ 局部弱收敛至 $\nu$ 的列上工作，写
$$
       V(t)=\nu([-t,t]^3),\qquad v_0=\nu(\{0\}) .
$$
取[固定法向镜像](../match/flat.md#一组固定形状的法向窗)中的 $B_r=r^{-1}B(\cdot/r)$、$P_R(B_r)$，$r_j=2^{-j}$，以及
$$
                         w_j=\liminf_R P_R(B_{r_j}).
$$
每个 $j$ 固定时是两片相隔正距离的流，无需对 $j$ 一致地取格距极限。给定**任意** $p>6$，有模型与形状常数 $C,\Lambda>0$ 使
$$
 \boxed{\quad
       \frac{V(2\Lambda r_j)-V(\Lambda r_j)}{V(\Lambda r_j)}
                           \le C w_j^{1/p} .
 \quad}                                                             \tag{1}
$$
允许右端无穷。于是
$$
   \sum_{j\ge1} w_j^{1/p}<\infty
     \quad\Longrightarrow\quad
         v_0>0,\qquad
         \log\frac{V(\Lambda r_j)}{v_0}
                         \le C\sum_{k>j}w_k^{1/p} .                 \tag{2}
$$
若 $v_0=0$，即便只用每个分离窗读数的下极限，亦不可能在所有短距有任何统一正幂衰减。

特别设单位磁通规范律按[观察长度 $L_l$](../match/scale.md#短距窗口)与这组读数逐个匹配，允许两边添加任意局部二点接触项。若在一条再取列上 $e_l^2 L_l$ 有界，则**那条列的每份磁二点聚点**对任意 $p>6$ 都满足
$$
 \boxed{\quad
                  v_0>0,\qquad
           V(t)-v_0\le C'v_0\,t^{1/p}\qquad(0<t\le1).
 \quad}                                                             \tag{3}
$$
所以当全部磁聚点无原点质量，或没有一份聚点满足 (3)，必须 $e_l^2L_l\to\infty$。若已选择一条无原点质量的磁列，这条必要条件就在所选列上成立。结合[一次磁增长](band.md#同一条磁列上的读法)，若再比较所需的移动镜像并有相应的规范侧反射隙下界 $M_l$，还有 $M_l L_l=O(1)$。仍未排除 (3) 所述带接触列。式 (3) 是关于**磁场二点**的条件，不是对流二点选取减除的规定。

## 量词和证明

用[磁盒比下界 (1)](../bound/ratio.md#定理)，取其中 $B=1$、$\epsilon=p-6$。存在固定 $c>0$、$0<d<1$、$S_0$，使每个整数 $S\ge S_0$、每个上述温度，只要
$$
                 K_R(S)=2+X_R(S)/(S^3g_R(S))\le S ,
$$
就有
$$
          l^4N_R(l)\ge c K_R(S)^{-p}
                           \qquad(dS/2\le l\le dS),                 \tag{4}
$$
其中 $N_R$ 为实角流的法向负相关。

由[磁见证换算](rectangle.md#只用一次分离磁协方差选取短尺度)和[轴向对数凸性](../match/pair.md#单键估计传入极限)，任一固定 $t>0$ 有
$$
          \liminf_R z_R^2g_R(\lfloor tR\rfloor)>0,\qquad
          \sup_R R^{-3}z_R^2 X_R(\lfloor tR\rfloor)<\infty .
$$
第二式在更大磁盒的二阶矩中保留内盒即可。故测度局部相对紧。由 $G_R(x)\le g_R(|x|_\infty)$ 及该轴向换算的上界，原点以外每个紧集上的点质量至多 $C R^{-3}$。极限在这些紧集上绝对连续，任意固定正半径的盒边界均无质量，$0<V(t)<\infty$。因此盒半径允许 $O(1)$ 个格步误差。

取 $\Lambda=3/(2d)$，在 (4) 取 $S=\lfloor\Lambda r_j R\rfloor$，$l=\lfloor r_j R\rfloor$。对每个固定 $j$，$K_R(S)$ 有界，允许界依赖 $j$，所以充分大 $R$ 后可用 (4)。由[法向窗的正谱读法 (3)](../match/flat.md#转移谱怎样读这组窗)，
$$
  P_R(B_{r_j})\ge c (r_jR)^4N_R(l)\ge c' K_R(S)^{-p}.
$$
又 $X_R(2S)-X_R(S)\le C S^3g_R(S)$，$X_R(S)\ge c S^3g_R(S)$，后者保留一范数小球。故该增量除以 $X_R(S)$ 至多 $C/K_R(S)$，取下极限得 (1)。对 $k>j$ 的盒比取对数相加，$V(\Lambda r_k)\downarrow v_0$，即得 (2)。

最后规范侧用[磁通次高斯的二阶界](../gauge/source.md#极限和全阶界)及 Cauchy，给 $P_R(B_{r_j})$ 的匹配值上界
$$
           \limsup_l\frac{e_l^2 L_l}{4\pi^2}\,r_j\|B\|_2^2 .
$$
在所述再取列上代入 (2)，尾和为 $O(r_j^{1/p})$。用单调性填满相邻半径即得 (3)。这一步只需固定形状的可数多个镜像对。
