# 两层间的整面角流只读两份似然梯度的乘积

**研究推导，待复核。** 用[中段熵预算](tube.md)的有限方形、真实墙和端面 $\sigma$、整色观测 $z$、参数 $a,b$、$h^\pm$ 和自由侧比较柱。记 $J$ 在一个固定内部平面转九十度，在正交补为零，按所有点同时使用。真实第 $k$ 道割上的总流为
$$
       \mathcal I_k=\beta\sum_{i\in D}(J S_{k,i})\cdot S_{k+1,i}.
$$
给定真实墙后不要求它关于转动不变。下面的核对不同的外界资料都相同。

## 比较柱上的实对称核

比较柱的记录律为
$$
       p(z)\,dz=\lambda^{-1}(P_a\psi)(P_b\psi)\,d\gamma(z).
$$
存在只用比较柱的实对称矩阵 $M(z)$，点指标，逐项非负，光滑，满足
$$
 \boxed{\begin{aligned}
      -\operatorname{div}\big(p (M\otimes J)\big)&=p J z,\\
      \int p(z) M_{ij}(z)\,dz
        &=\delta_{ij}+
           \sum_{u\in e_i,v\in e_j}w_u w_v
                           \langle X_u X_v\rangle_{\rm cyl}.
 \end{aligned}}                                                      \tag{1}
$$
$e_i$ 是在 $i$ 上作观测的纵边，$w$ 在起、终端分别为 $a,b$，$X$ 是任一实轴。散度按行计算。第一式确实能只用单实腿的裸普通路，即使观测包含**全部颜色**。这里不主张矩阵半正定或逐表范数由第二行控制。

先在有限长度的自由柱中，在中部的一道割上观测，$p$ 暂指有限柱记录律。以 $\mu_{uv}$ 表按普通实腿 $\langle X_u X_v\rangle$ 归一的标记路测度。给定路 $\gamma_0$，按删去实际占用后的半径在全图另抽一份自旋，仍用原有的 $a,b$ 作割面观测，用 $\widetilde p_{\gamma_0}$ 表其密度。取
$$
     p M_{ij}=p\delta_{ij}+\sum_{u\in e_i,v\in e_j}w_u w_v
                                   \int\widetilde p_{\gamma_0}\,d\mu_{uv}.
$$
和[两道割的旋转分部](../onset/seam.md#在两道割之间转一次角)同一公式，对任意光滑紧支向量测试 $B$，给出
$$
    \mathbb E (J z)\cdot B(z)
       =\int p(z) (M(z)\otimes J):\partial B(z)\,dz .
$$
确实噪声导数给恒等项，自旋腿选择一根同色测试导数，路和余图按实际时间积分。转置两端反读路说明 $M$ 对称。积分上式定义的 $pM$ 即得 (1) 次行。

固定横截面，让两端离割的距离都趋于无穷。普通记录和全部 $p M_{ij}$ 都是位移一致有界的正态混合，后者的总质量也一致有界。在两层剩余自旋表上先取这些有限正测度的一条公共弱收敛子列，得到所有密度的局部光滑收敛，任一固定阶导数有共同平移高斯尾。比较柱的普通局部自旋由首态确定，故 (1) 传到无限时间。同一子列可对所有 $t$ 取限。

## 乘积公式

对每份 $\sigma$、每道内部割和任意实 $t$ 有
$$
   \boxed{\qquad
     \mathbb E[\mathcal I_k\mid\sigma]=
         -\mathbb E\big[(h^-)^{\mathsf T}(M\otimes J)h^+
                                              \mid\sigma\big].
                  \qquad}                                          \tag{2}
$$
确实，给定 $\sigma$ 后 $z$ 的密度正比于 $\ell r p$，其中
$$
       \ell=(P_a L_k)/(P_a\psi),\qquad
                          r=(P_b R_{k+1})/(P_b\psi).
$$
比较柱的 $\psi$ 同时转动不变，故
$$
     (J z)\cdot h^-=(J z)\cdot\nabla\log P_a L_k
                   =a(J z)\cdot\mathbb E[S_k\mid z,\sigma].
$$
末步来自两侧给定记录后的独立性。对 $z$ 还原观测核，噪声均值为零，$ab=\beta$，余下恰是 $-\mathbb E[\mathcal I_k\mid\sigma]$。另一方面，对 $r\nabla\ell$ 用 (1) 分部，$\nabla^2\ell$ 与反对称矩阵的收缩为零，故只余两份对数梯度的乘积。固定有限横方、固定内段和参数，$\ell,r$ 及其有限阶导数有界，故可用高斯尾截断传递。整个等式也适用于直接从比较柱取样、仅固定两张端面。

令 $\mathcal I=\sum_{k=d}^{2d-1}\mathcal I_k$。在 (2) 的右边用 $|t|\le1$ 上的均匀平均。把 $M$ 以 $\|M\|_{\rm op}\le B$ 截断时，截断内对 $\mathbb E|\mathbb E[\mathcal I\mid\sigma]|$ 的贡献至多
$$
      C B\left(A\frac{\log^2(2d)}d+Ld\right)
$$
由[两边同时的熵预算 (1)](tube.md#半核)及 Cauchy。这一步未控制截断外的乘积，更不保证两根梯度和核相互独立。对自由柱直接读两张面时没有 $Ld$，且每道割左端相同，因为两割之间整体旋转不改变给定资料。这时每道割的条件均值就是两张端面联合密度关于相对角的得分，符号由端面次序决定。
