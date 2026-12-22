# 一次截断后的必要预测强度

**研究推导，待复核。** 使用[盒上的范数](moment.md#一只盒上的范数)的假设与记号。单色报告在 $D$ 每点精度 $t$，
$$
      O_i(t)=tY_i+W_i(t),\qquad
     B_D(t)=\frac1{n_D}\sum_{i\in D}
            \mathbb E\,\frac{|\widehat{R_iY_i}|^2}{\widehat I_i}.
$$
这是零场下给定普通高斯报告的一次横向预测。分子可用一条从 $i$ 到 $f$ 的普通桥以及末图的横磁化，分母只看一条同窗桥的实际时间，不需要另加纵场。也可以直接用[条件圆周图](affine.md)的 $R_i,I_i$。对更精细报告，$B_D$ 不减，由平方除以正数的凸性即得。

## 结论

有常数 $c,C>0$，使任意 $0<t_0\le c/X$ 满足
$$
 \boxed{\quad
        n_D b^2 \ \le\
         C\delta\left[
               bX(t_0X)^2+
                \int_{t_0}^\infty B_D(t)\frac{dt}{t^2}
                        \right].
             \quad}                                                 \tag{1}
$$
在每个固定 $R$ 及其足够大的有限周期图上成立。$\delta=V_0^2-\mathbb E X_f^4/3$。也可先按固定 $R$ 取热力学极限，理由见末节。

特别取 $Y_R=R^3 b_R^2$，$q_R=b_R/g_R$，
$$
        t_0=c\min(1,\sqrt{q_R})/X .
$$
则第一项至多 $C Y_R$。在 W 下必有
$$
                \frac1{Y_R}\int_{t_0}^\infty
                         B_D(t)\,\frac{dt}{t^2}
                                     \longrightarrow\infty .        \tag{2}
$$
这里可按每个 $R$ 先取足够大有限图。若 $q_R$ 有固定正下界，可以从任意充分小的固定 $c/X$ 开始。若 $q_R$ 很小，不能无代价去掉 $\sqrt{q_R}$。

## 让初始矩阵多一项

用[确定矩阵试验](dual.md#确定矩阵试验)。同时读一个横色，等价于在[横坐标方程](flow.md)中把其它行的精度设为零。写 $r_i^0=\mathbb E R_i$、$C^i_{jk}=\mathbb E[R_iY_jY_k]/r_i^0$ 和
$$
       L(K)_{ij}=\sum_k K_{ik} C^i_{kj},\quad
       P=L(I),\quad P_{ij}=A^i(f,j)/r_i^0 .
$$
由[带根的矩 (3)](moment.md#含一条普通桥的高阶系数)的二阶及[一次三点 (2)](moment.md#一只盒上的范数)，
$$
       \|L(K)\|_2\lesssim X\|K\|_2,\qquad
       \|P\|_2\lesssim\sqrt{n_D}\ b\sqrt{X/g}
                                \asymp n_D b .
$$
这里矩阵二范数都是 Hilbert–Schmidt 范数。若 $t_0 X\le c$ 足够小，方程
$$
             K_0=I-t_0\,\operatorname{sym}L(K_0)
$$
有唯一实对称解。记 $L_0=L(K_0)$，则
$\|L_0\|_2\lesssim n_D b$，
$\|K_0-I\|_2\lesssim t_0 n_D b$。在 $0\le t\le t_0$ 取
$$
           K(t)=K_0+t\,\operatorname{sym}L_0,\qquad
                         J(t)=-\operatorname{skew}L_0 .
$$
这使 $K(t_0)=I$，并且报告的全部一次项在零时消掉。$J$ 允许在 $t_0$ 跳至零，因其项在[反对称消去 (4)](dual.md#一个对称的导数)逐时为零。

按实色同点配对
$$
     2V_0=\mathbb E[X_f^2\cdot 2]
                  =N\mathbb E[X_f^2Y_i^2]+2\mathbb E I_i ,
        \qquad H_{ii}=-\mathbb E I_i/N .
$$
又 $\|H\|_2\lesssim X$，由四枚普通腿积和式放大到 $G_{jk}$、$G_{jf}G_{kf}$ 的常数倍后用[盒上界 (2)](moment.md#一只盒上的范数)。故 $\sum_{ij}H_{ij}(K_0-I)_{ij}$ 的绝对值至多 $C t_0 X n_D b$，把 $c$ 再取小即可让 (1) 对应的检验分子至少为 $c'(n_D b)^2$。

## 低剂量消去

写 $y^i(t)$ 为按 $R_i$ 偏置时的预测，$r_i,\iota_i$ 为平常后验的两项。将 $U_i$ 按上述 $K,J$ 展开得
$$
    U_i(t)= y_i^i(t)-(P O(t))_i
       +[(K_0-I)_{i\cdot} \,(y^i(t)-C^i O(t))]
       + t(\operatorname{sym}L_0)_{i\cdot} y^i(t)
       +(\operatorname{skew}L_0)_{i\cdot}\int_0^t y^i(s)\,ds .
$$
对确定行 $a$，由[低剂量密度 (4)、(5)](moment.md#相对独立噪声的低剂量密度)和 Hölder，在真实报告律下有
$$
 \begin{aligned}
     \|y_i^i(t)-(PO(t))_i\|_4
              &\lesssim (b/\sqrt g)(tX)^{3/2},\\
     \|a\cdot y^i(t)\|_4+\|a^\top C^i O(t)\|_4
              &\lesssim \sqrt X\,\|a\|_2\sqrt{tX},\\
     \|a\cdot(y^i(t)-C^i O(t))\|_4
              &\lesssim \sqrt X\,\|a\|_2(tX)^{3/2},\\
     \|r_i^2/\iota_i\|_2&\lesssim g/b .
 \end{aligned}
$$
第三式用 (5) 同一展开扣掉一次层，分母相对于常数的误差再付 $O(tX)$。末式在参考噪声下使用 $r_i^2/\iota_i=L_{R_i}^2/(L_{I_i}L_1)$，真空 $L_1$ 的负矩也由同一证明得到。故由上式各行、Minkowski 及两个矩阵的范数界，
$$
      \sum_i\mathbb E[r_i^2 U_i(t)^2/\iota_i]
                     \lesssim n_D b(tX)^3 .
$$
例如最后一项付 $(g/b)t^2 X(tX)\|L_0\|_2^2$，正好不超过该上界。于是到 $t_0$ 的积分费用至多 $C n_D bX(t_0X)^2$。若改在 $[0,t_0]$ 内让 $K$ 从单位阵出发又回到单位阵，修正导数可能只给 $C n_D bX$。

## 余下时间

对 $t\ge t_0$ 让 $K(t)=I$ 保持到某个任意大的 $S$，再在 $[S,2S]$ 线性降至零，$J=0$。第一部分正是 $n_D B_D(t)$。第二部分多一份 $O(t)/S$，在固定有限图上凭[有限图界 (2)](dual.md#有限图上的可积性)及 $\mathbb E|O_i(t)|^2\lesssim t+t^2$，对 $dt/t^2$ 的额外平方积分至多 $C_{\rm graph}/S$，趋零。代入[矩阵试验 (1)](dual.md#确定矩阵试验)，除去 $n_D$ 即证 (1)。


## 固定半径的热力学极限

补充这里为何只需在每个 $R$ 上将有限图取到足够大。还可让 (1) 本身传到热力学极限。只观测 $D$ 上一个横色 $y$。给定全部横色时，记圆周图半径平方为 $q_j$。令 $\pi$ 遍历从 $i$ 出发首次走出 $D$ 的简单路，记
$u_\pi(y)=\prod_{j\in\pi\cap D}(1-y_j^2/2)$。则对所有足够大的周期盒，
$$
     \mathbb E[R_i\mid y_D]\le C_R\max_\pi u_\pi(y),\qquad
     \mathbb E[I_i\mid y_D]\ge c_R\max_\pi u_\pi(y)^2 .
$$
常数可依赖 $R$。首式先给定全部横色，只需沿一份有向字符的普通端连路找首次离盒的前缀。若要避免对盒外的总配分作绝对值估计，可将碰到 $D$ 的边按两种有向字符展开，$D$ 外其它边保持原作用。积分 $D$ 内角，内部守恒和 $i$ 的一枚源使某条 $\pi$ 存在。实际端腿及该前缀在 $D$ 内每点至少给一份 $q_j\le1-y_j^2/2$，其余展开的绝对值总和至多 $C_R$。盒外积分至多盒外真空配分的固定倍数，整图分母至少是此配分的固定正倍数。

反过来，给每条 $\pi$ 接一条只走 $D$ 外的固定简单路到 $f$ 中一枚正端。沿该路放两份同向步，其余碰到格路的边取零项，路外真空配分保留。在给定全部横色的 $I_i$ 中这给正的常数乘全路上 $q_j^2$ 的积作为下界。给定 $y_D$ 后，在所用有限区域同时要求 $D$ 内的 $q_j\ge(1-y_j^2/2)/2$，路上其余 $q_j\ge1/2$，条件概率有只依赖 $R$ 的正下界。因为隔离该区域只涉及有限条有界作用，独立先验上固定一根横坐标后余下方向仍均匀。遂得次式。

由这两式及 Jensen，$r_i^2/\iota_i\le C_R$ 在所有这类周期盒与报告精度上成立。任一固定 $t$ 下的报告实积分中，后验各项仅依赖有限个真实自旋的联合分布，分母正，可按有界的真实信号及独立噪声取限。因此 $B_D(t)$ 按固定精度收敛，在 $[t_0,\infty)$ 也可对 $dt/t^2$ 支配取限。
