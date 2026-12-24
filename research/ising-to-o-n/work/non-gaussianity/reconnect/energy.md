# 把异侧 Laplace 的全部尺度放在同一转移能量内

**研究推导，待复核。** 采用[异侧两个 Laplace](../plateau/planar.md)的三维周期磁化率端点 $\beta_*$，固定有限 $N\ge2$，先取偶周期盒的热力学极限。这里不需要二点振幅下界。$z=s^1+\mathrm i s^2$，$\mathcal H$ 为一整层真实自旋上的复二阶空间，以第一轴为时间。层转移 $T$ 是自伴正收缩，由[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)及整面、半整面反射正性得到。记
$$
            \mathcal D=1-T,\qquad
            \mathfrak e(H)=\|\mathcal D^{1/2}H\|_2^2 .
$$

## 同一侧的尺度和

给 $0<c<1<C$。任取一批充分大的二进尺度 $L$。各取 $U_L=\Delta_{\rm lat}\phi_L$，其中 $\phi_L$ 支在 $x_1\ge cL,\ |x|\le CL$，有
$$
             \|\phi_L\|_\infty+L^2\|U_L\|_\infty\le C .
$$
整面 $x_1=l$ 满足 $0\le l\le cL/4$，对所用的尺度同时成立。置
$$
   H_L=\mathbb E[\bar z_{U_L}\mid x_1=l\text{ 的整层自旋}],\qquad
   e_L=L^{-1}+\sqrt{L^5\Delta_{\rm lat}^2G(\lfloor c'L\rfloor e_1)} ,
$$
$G(x)=\langle z_0\bar z_x\rangle$，$c'>0$ 固定充分小。对任意有限系数表 $a_L$ 有
$$
           \boxed{\quad
      \mathfrak e\left(\sum_L a_L H_L\right)
                   \le C_1\sum_L |a_L|^2 e_L^2 .
                \quad}                                               \tag{1}
$$
这件事也可将法向反过来、将 $\bar z$ 换成 $z$。由[格点 Laplace 反射能量](../summable/laplacian.md#结论)，右侧对任意有界系数可求和。特别地，允许取全部区间的指示，右侧随下端趋于无穷而一致趋零。

为证，先将条件期望面移到 $l+\lfloor cL/4\rfloor$，得到 $h_L$。用反射把其二阶范数平方写成两窗间的二点，两个 Laplace 都移到二点上。同[平面插入的两端](../plateau/planar.md#一个带间隙的插入算子)，
$$
     H_L=T^{\lfloor cL/4\rfloor}h_L,\qquad
                  \|h_L\|_2\lesssim\sqrt L\,e_L .
$$
由于 $\|(1-T)T^m\|_{\rm op}\le 1/(1+m)$，对 $R\le S$ 得到
$$
      |\langle H_R,\mathcal D H_S\rangle|
                \le C_2\sqrt{R/S}\,e_Re_S.
$$
在二进下标上用几何级数求和即得 (1)。同一尺度有多枚窗时可以先取各项加权高度的和。

## 反向锥势无须各自有二阶极限

取[反向锥势](../plateau/planar.md#两个反向锥势的相邻增量)中的
$$
       U_R^+=\Delta_{\rm lat}(\xi_{2R}^+-\xi_R^+),\qquad
       H_R^+=\mathbb E[\bar z_{U_R^+}\mid x_1=l\text{ 的整层自旋}] .
$$
此时仍有
$$
     \boxed{\quad
       \mathfrak e\left(\sum_R a_R H_R^+\right)
          \le C_3\sum_L e_L^2
                    \left(\sum_{R\le L}\frac RL |a_R|\right)^2 .
          \quad}                                                    \tag{2}
$$
同样对有限系数表成立。$l$ 至多为所用最小尺度的充分小固定倍数。事实上先在势差上作二进分割，再施格点 Laplace。所引文证明 $L\ge R$ 的每块满足本页第一节的一致条件，外加因子 $C R/L$。各块按 $O(R/\sqrt L)$ 的普通磁二阶范数可求和，故固定 $R$ 可先取截断再取极限。将各 $R$ 的同一 $L$ 块合并用 (1)，即得 (2)。

## 插入前后的区别

取支在 $|x_1|<l$ 的概率窗 $p$，令
$$
 A_p H=\mathbb E[z_p^2 H(\text{第 }l\text{ 层})\mid
                                            \text{第 }-l\text{ 层}].
$$
给两种反向锥差，负侧在 $-l$ 用 $z$ 取 $H_R^-$。整层 Markov 性给出精确式
$$
   \sum_{R,S} a_R b_S
               \langle z_p^2\bar z_{U_R^+}\bar z_{U_S^-}\rangle
        =\left\langle\sum_S\bar b_S H_S^-,
                            A_p\sum_R a_R H_R^+\right\rangle ,
$$
右边的内积对第一项共轭。所需尺度和中取区间指示时，(2) 同时控制两个向量的转移能量。若能在这些向量上以两份能量平方根之积控制插入的双线性型，则直接得到全区间的一致小量。单用 $A_p$ 的普通二阶范数收缩尚不能这样做。

还有一个适用于任意算子 $A$ 的精确判别。取有限尺度窗，缩放 $f_R=\mathcal D^{1/2}H_R^+/e_R$，$g_S=\mathcal D^{1/2}H_S^-/e_S$，这里先用 (1) 的紧支窗。两个向量族各有一致的 Bessel 界。设 $\mathcal D^{-1/2}A\mathcal D^{-1/2}$ 的型在这两个线性张成上有一致界，即
$$
 |\langle V,A U\rangle|
     \le K\,\mathfrak e(V)^{1/2}\mathfrak e(U)^{1/2},
                    \quad V\in\operatorname{span}\{H_S^-\},\
                          U\in\operatorname{span}\{H_R^+\}.
$$
则矩阵 $\langle H_S^-,A H_R^+\rangle/(e_S e_R)$ 在尺度序列的二阶空间上范数至多 $C_1K$。这只是把 (1) 代入型界的充分条件，未证明反向推论，也未证明 $A_p$ 满足此条件。对固定有界的尺度比，[高次平面插入](../plateau/planar.md#两端各有正间隙)能给出带双对数的逐项估计。区间无界时，上述能量消除了未插入的异尺度和中的比例损失。
