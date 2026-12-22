# 全部无限线揭示完毕时的条件磁窗

取[两轴能量差](probe.md)的严格零场有序点、$U_R,Z_R,f,g$，$2\le N<\infty$。定义
$$
 K_R=Q_1(Z_R^2\mid\mathcal R),\qquad C_g=(g,Cg),
              \qquad c=c(f,g)=\frac{m^2}{2d}\int f(Gg)^2>0.
$$
给定红图的均值为零，所以 $K_R$ 是条件方差。它只读删去的访问数环境。按[投影](state.md#定理)，$Z_R$ 在环境平均后趋于方差 $C_g$ 的中心高斯且全部矩收敛。以下为研究证明，待复核。

## 二择一

若沿任一列 $R\to\infty$，该列上的 $U_R$ 扣去某些确定常数后紧，则同一列上
$$
              \boxed{\quad \liminf_R\operatorname{Var} K_R>0 .\quad} \tag{1}
$$
这是与[固定比例 $r<1$](wave.md#定理)不同的结果，前提只用红图的一个标量。可把 $U_R$ 换成
$$
              R^{-2}\sum_x f(x/R)\,(n_x^\infty-d)
$$
而不改变前提，因为每份副本把一半给两端，中点替换的 $L^1$ 误差为 $O(R^{-1})$。

更精确地，若沿一列 $K_R\to C_g$ 依概率，则对每个固定 $A<\infty$，
$$
    \boxed{\qquad
     \limsup_R\sup_{b\in\mathbb R}\Pr(|U_R-b|\le A)
           \le\begin{cases}
                      0,&N\ge3,\\
                      1/2,&N=2 .
                 \end{cases} \qquad}                               \tag{2}
$$
因而只要无限访问总量在 $R^2$ 尺度上能被一段固定宽度的窗捕捉到相应质量，就排除末时刻的确定性条件高斯极限。在[一阶消失](energy.md#二有限和无限两部分分别没有总长度涨落)中用的是更大的 $R^{5/2}$ 尺度，尚未由此确定实际落在哪一侧。

## 一　能量差的响应

令 $\chi_R(t)=\mathbb E e^{\mathrm i t U_R}$，$j\perp X$，并要求 $j=Y$ 或 $j\perp Y$。令 $b_j=1+\mathbf1_{\{j=Y\}}$。对 $|t|\le1$，以下的 $o_R(1)$ 只需每个 $t$ 分别趋零。则
$$
 \boxed{\begin{aligned}
 \mathbb E[e^{\mathrm i t U_R}(K_R-C_g)]
        ={}&-\mathrm i t\,b_j c\,\chi_R(t)\\
            &-\mathrm i t\,\mathbb E[e^{\mathrm i t U_R}B_{Xj} Z_R^2]
                       +O(|t|^{3/2})+o_R(1).
 \end{aligned}}                                                     \tag{3}
$$
事实上用[同一相位的两种读法 (1)](probe.md#两种读法)。在原纯态上 $t B^0_{Xj}$ 是[键能特征函数 (1)](quadratic.md#陈述)中
$$
                u=t f,\qquad H=-t f (I+e_j e_j^{\mathsf T})
$$
的选择。这里 $e_j$ 表示横向空间中所选轴。磁窗改成 $g e_Y$。对固定小 $t$，该文公式在磁窗平方插入后给出
$$
 \nu[e^{\mathrm i t B^0_{Xj}}(\Phi_R^2-C_g)]
    =\nu[e^{\mathrm i t B^0_{Xj}}]\big[-\mathrm i t b_j c+O(t^2)\big]
                                                             +o_R(1).
$$
确实磁窗参数的对称二阶差分有一致四阶矩控制的误差，先送 $R$ 再缩差分；一次项来自 $G_H=G+\mathrm i G H G+O(t^2)$。对远离零的固定 $|t|\le1$ 放大余项常数即可。再由 (1) 的两种读法和 $\mathbb E(B_{Xj}\mid\mathcal R)=0$，不带磁窗的因子可换成 $\chi_R(t)+O(t^2)+o_R(1)$。带磁窗的左侧展开蓝色一项，按[一致二阶界 (2)](probe.md#两种读法)及磁窗八阶矩，余项为 $O(|t|^{3/2})$。这证明 (3)，不曾按 $t$ 展开红图相位。

## 二　两种系数

当 $N\ge3$，选 $j\perp X,Y$。给定红图交换 $X,j$ 后 $Z_R$ 不变，故 (3) 第二行中的期望严格为零。

当 $N=2$，只能取 $j=Y$。但有正性
$$
                 A_R:=-Q_1(B_{XY}Z_R^2\mid\mathcal R)\ge0 .
$$
先在[有限图的全部开链揭示](filtration.md#一有限图的整个揭示过程)后计算。固定开链，余图只有零场闭环及两横向标签之间的路。对两轴作相反的边强微分，只有这一条路给贡献，其负号改正后是 $l_f(\gamma)$。以任一非负环境柱测试乘权再取极限即得条件非负性。由[插入长度 (4)](probe.md#第二轴正好是磁窗轴时)，$\mathbb E A_R\to c$。所以 (3) 中的第二行主项的模至多为 $|t|(c+o_R(1))$，而首行系数是 $2c$。

## 三　从频率回到区间

若条件方差趋于 $C_g$ 依概率，因矩一致有界也在一阶均值下收敛。故由 (3)，$0<|t|\le1$ 时，
$$
       \limsup_R |\chi_R(t)|\le
             \tfrac12\mathbf1_{\{N=2\}}+C |t|^{1/2}.
$$
对 $|t|\le\delta$ 用三角概率密度 $(\delta-|t|)_+/\delta^2$ 积分。其 Fourier 变换为 $(\sin(\delta x/2)/(\delta x/2))^2$，处处非负，在 $|x|\le A$ 上下界为 $1-O(A^2\delta^2)$。故任意中心 $b$ 的区间概率乘此下界至多为同一密度下 $|\chi_R|$ 的平均。先送 $R$ 再令 $\delta\downarrow0$ 得到 (2)。若 (1) 不成立，可再选列使方差趋零，而均值趋于 $C_g$，与 (2) 矛盾。
