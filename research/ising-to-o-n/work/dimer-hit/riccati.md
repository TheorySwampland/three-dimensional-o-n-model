# 非负外场下的 Ising 协方差矩阵比较

将[单层扰动](transport.md)与[双层热力学增压](bulk.md)带回 Ising，可用一个带非负外场的矩阵比较。这里允许协方差二次型的测试函数有任意符号，外场本身要求逐点非负。

## 增边时的逆协方差

在有限 Ising 图上，外场 $h_i\ge0$ 固定，铁磁耦合从 $J$ 增加到 $J+tH$，$H$ 对称且逐项非负，对角取零，$t\ge0$。记自旋均值 $m_t$，中心化协方差 $C_t$。则按实对称矩阵的半正定序，
$$
\boxed{
C_t'\preceq C_t H C_t,\qquad C_t^{-1}\succeq C_0^{-1}-t H .
}
\tag{1}
$$
因此当 $C_0^{-1}-t H\succ0$ 时可取逆给出上界。若 $H$ 对角非负，添加它只放宽不等式，自旋平方恒为一使真实协方差不变。

**证明。** 添幽灵点 $g$，用边 $ig$ 的耦合 $h_i$ 传递外场。记无场扩图的二点矩阵为 $G$，则 $m_i=G_{ig}$、$C_{ij}=G_{ij}-m_i m_j$。对任意固定两点 $k,l$，扩图零场四阶核
$$
U_{kl}(i,j)=-\kappa(\sigma_k,\sigma_l,\sigma_i,\sigma_j)
$$
是半正定矩阵。确实，按 [Ding–Song–Sun，推论 1.3](https://arxiv.org/pdf/2107.09243#page=2)，在扩图上施加任意实外场 $s b$，两点 $k,l$ 的协方差在 $s=0$ 最大。二次导数为 $-b^{\mathsf T} U_{kl} b$。此处 $b$ 包括任意幽灵坐标。

令 $w_i=e_i-m_i e_g$，各量在当前 $t$ 计算。微分扩图的 $G$ 与 $C$ 得
$$
\partial_{J_{kl}}G_{ij}
=G_{ik}G_{jl}+G_{il}G_{jk}-U_{kl}(i,j),\qquad
\partial_{J_{kl}} C_{ij}=w_i^{\mathsf T}(\partial_{J_{kl}}G) w_j .
$$
第二式利用 $G_{gg}=1$ 恒定。由于 $w_i^{\mathsf T}G e_k=C_{ik}$，得到精确缺口
$$
(C H C-C')_{ij}=\sum_{k<l} H_{kl}\, w_i^{\mathsf T} U_{kl} w_j.
\tag{2}
$$
右边是半正定矩阵之和，故得 (1) 前式。所有有限自旋配置均有正概率，协方差正定；再用 $\partial_t C^{-1}=-C^{-1}C'C^{-1}$ 积分即得后式。这一证明没有给出 (2) 每个非对角项的符号。

## 竖边耦合

在两份相同有限 Ising 模型上均施加齐次外场 $h>0$，给每一对对应点加竖边耦合 $t\in[0,\epsilon]$。用 $D$ 表示单层同一场下的中心化协方差，双层协方差及竖边方向矩阵为
$$
C_t=\begin{pmatrix} A_t&B_t\\ B_t&A_t\end{pmatrix},\qquad
H=\begin{pmatrix}0&I\\ I&0\end{pmatrix}.
$$
假设有限盒嵌入齐次全格铁磁 Ising，单层自由极限磁化为 $M=M(h)$，并令 $\chi=M/h$。若 $\epsilon\chi\le1/2$，则
$$
\max_i m_{t,i}\le 2 M,\qquad
A_t+B_t\preceq D(I-tD)^{-1}.                                       \tag{3}
$$
事实上 GHS 与磁化对场的凹性给出对双层图每一行 $\sum_j(C_t)_{ij}\le m_{t,i}/h$，对单层 $\|D\|_{\rm op}\le\chi$。再由 GHS，
$$
\partial_{J_{kl}}m_i=
\kappa(\sigma_i,\sigma_k,\sigma_l)+m_k C_{il}+m_l C_{ik}
\le m_k C_{il}+m_l C_{ik}.
$$
因此最大磁化 $m_*(t)$ 的上右导数至多 $m_*(t)^2/h$，由 $m_*(0)\le M$ 积分即得首式。后式对 (1) 用层交换的对称子空间即可。

又 $A_t(i,i)=1-m_{t,i}^2$，$D_{ii}=1-m_{0,i}^2$，因而竖边的非中心化点积有上界
$$
\langle\sigma_i\sigma_i'\rangle_{t,h}
\le 2m_{t,i}^2+\left[t D^2(I-tD)^{-1}\right]_{ii}
\le 8M^2+t(D^2)_{ii}+2t^2(D^3)_{ii}.                                \tag{4}
$$
最后一步用 $D$ 的谱分解。此处保留了一次项的系数一。

## 体积余项

取[全空间双层增压](bulk.md)的记号，$N=1$，$C(x)=G(x)$ 为零场自旋二点函数。若 $X_s/X_R\le C_0 (s/R)^\eta$ 在 $1\le s\le R$ 成立且 $\eta>1$，固定 $q>0$、$\epsilon=q/X_R$，则
$$
\boxed{
\sup_{u\ge0}\left(2p(u)-2u^2/\epsilon\right)-C_q/R^3
\le P(\epsilon)-\epsilon^2 B_R^{(1)}/2
\le 8\epsilon M(h)^2+C_q/R^3
}
\tag{5}
$$
上界适用于 $\epsilon M(h)/h\le1/2$。下界已经在[高斯测试](bulk.md#下界的高斯测试)中得到。

由于 $D_{ij}\le C(i-j)$ 逐项且行和至多 $\chi$，有
$$
(D^2)_{ii}\le B_R^{(1)}+C_*\chi X_R/R^3 .
$$
三次项中若有一条位移超过 $R$，用该项 $O(X_R/R^3)$ 与余下的两次行和，给出总量 $O(\chi^2 X_R/R^3)$。若全部位移至多 $R$，截断的零场核 $C_R$ 满足
$$
(C_R*C_R*C_R)(0)\le\|C_R\|_{\ell^{3/2}}^3\le C_* X_R^3/R^3 .
$$
最后一步把各壳对 $3/2$ 次幂和的贡献按 $X_s^{3/2}/s^{3/2}$ 求和，故这里要求 $\eta>1$。在 (4) 中使用这些界，将零场竖边期望以 Griffiths 放大到 $h$ 场，积分再取体积极限即得 (5)。于是全尺度 $\eta>1$ 下，(5) 的归一化余项有界与同页 (3) 的磁化上界等价。与 XY 用四段开路的证明相比，此方法需要更强的二点尺度下比界。
