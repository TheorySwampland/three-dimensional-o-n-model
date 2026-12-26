# 两处连续剂量和两支独立接入的外图

**研究推导，待复核。** 在有限图、零场、单位球面、任意非负铁磁边强下，固定整数 $N\ge3$，取 $\alpha=N/2$。记 $V=\langle s_i\cdot s_j\rangle/\alpha$，用[时间衰减](leaf.md#两种全图命题等价)的记号。给出两处不同点 $x,y$，则对任意 $t,u\ge0$ 有
$$
 \boxed{\quad
       V_{t e_x+u e_y}\succeq
         (V^{-1}+t e_x e_x^\top+u e_y e_y^\top)^{-1} .
        \quad}                                                      \tag{1}
$$
$e_x,e_y$ 表顶点坐标向量。允许送任一或两处剂量至无穷，得[一硬一软](../schur/soft.md#结论)和[两处硬删除](../continuation/ising/pair.md#结论)。以下不用在已经衰减过的核上再次施加同一无场结论。

## 第一份报告的逆响应

取单位颜色轴 $b$，加一处实场 $h\,b\cdot s_x$，$h\ge0$。沿任一垂直于 $b$ 的轴 $a$ 记
$$
    C(h)_{ij}=2\langle(a\cdot s_i)(a\cdot s_j)\rangle_h,\qquad
    L(h)=\int_{S^{N-1}}e^{h b\cdot s}d\sigma(s),\quad m=L'/L,\quad
    \theta(h)=N m(h)/h .
$$
$\sigma$ 为均匀概率，$\theta(0)=1$。则有
$$
 \boxed{\quad
     C(h)=V^x+\theta(h)(V-V^x),\qquad
     C(h)^{-1}\preceq V^{-1}+\lambda(h)e_x e_x^\top,\qquad
     \lambda(h)=\alpha(\theta(h)^{-1}-1)\le h m(h)/2 .
       \quad}                                                       \tag{2}
$$

给定 $s_x$ 后，$2\langle(a\cdot s_i)(a\cdot s_j)\mid s_x\rangle$ 是 $(a\cdot s_x)^2$ 的仿射函数，因无场条件律具有绕 $s_x$ 的转动和反射对称。常数项由[固定一根方向后的空轴](../continuation/ising/pair.md#固定方向后留下的空轴)正是避开 $x$ 的 $V^x_{ij}$。无场的 $(a\cdot s_x)^2$ 均值为 $1/N$，在所加场下为 $m(h)/h$，后式由 $L(|h b+v a|)$ 在 $v=0$ 的二阶导得到。这就证明了第一式。

不等式 $m'(h)\le m(h)/h$ 可由[一枚非负磁窗的零点乘积](../traceaxis/tilt.md#与普通源相同的交错)直接使用，因为 $m(h)/h$ 不增。也可将 $L(h)$ 按 $h^{2k}$ 展开，则 $L'(h)/h$ 的相应项与 $L(h)$ 之比为 $1/(N+2k)$，随 $k$ 不增。故 $0<\theta(h)\le1$。又 $m'(h)=1-(N-1)m(h)/h-m(h)^2$，所以 $h/m(h)-N\le h m(h)$。最后由[硬删除单点](../continuation/ising/pair.md#固定方向后留下的空轴)，
$$
       C(h)\succeq V-(1-\theta(h))\frac{V_{\cdot x}V_{x\cdot}}{V_{xx}}
                     =(V^{-1}+\lambda(h)e_xe_x^\top)^{-1}
$$
用 $V_{xx}=1/\alpha$。逆序即得 (2)。

## 先观察再加势

在无场图上给出一份读数 $O=\sqrt{2t}\,s_x+\xi$，$\xi$ 为独立标准 $N$ 维高斯。给定 $O$ 的后验只加了 $b=O/|O|$、$h=\sqrt{2t}|O|$ 的上述单向场。零向量处任选 $b$。在后验沿一根空轴读取普通桥，再只在 $y$ 的时间上乘 $e^{-uT_y}$，记所得核为 $C(h;u)$。

按[空轴路径的权](../../continuity/predict-ward.md#一任意共同的观测集)，初始后验配分除以无场配分为 $L(h)$。一条步列耗去 $x$ 的时间 $T_x$ 后，余图配分之比为 $L(h\sqrt{1-T_x})$，因为零场余图在该点的单位方向仍均匀。因此后验相对原图的普通桥权只乘
$L(h\sqrt{1-T_x})/L(h)$。而 $O$ 相对标准高斯的密度为 $e^{-t}L(h)$。故
$$
        \mathbb E C(h;u)=V_{t e_x+u e_y},\qquad
        \mathbb E\lambda(h)\le\mathbb E[h m(h)]/2=t .             \tag{3}
$$
第一式将 $e^{-t}L(\sqrt{2t}|O|\sqrt{1-T_x})$ 按标准高斯积分即可。第二式用 $\mathbb E[s_x\mid O]=m(h)b$ 及 $\mathbb E[O\cdot s_x]=\sqrt{2t}$。

给定 $O$ 以后，固定实场下尚有至少两根空轴，余维恰为二时可以选 $-b$ 满足所需的半空间条件。由[固定实场的单点软势 (1)](../schur/soft.md#结论)以及 (2)，
$$
       C(h;u)\succeq
       (C(h)^{-1}+u e_y e_y^\top)^{-1}
       \succeq(V^{-1}+\lambda(h)e_xe_x^\top+u e_y e_y^\top)^{-1} .
$$
取平均后用逆阵函数的凸性和 (3) 即得 (1)。这里对任意实列 $f$，$f^\top M^{-1}f=\sup_z(2f^\top z-z^\top Mz)$，已足以说明所用凸性。

## 两张外图只需测两份线性组合

在主图 $D$ 以外取两张任意有限铁磁球面图 $A_1,A_2$，彼此不连边。与 $D$ 的全部作用为
$$
       s_x\cdot B_1+s_y\cdot B_2,\qquad
              B_j=\sum_{i\in A_j} b_i s_i,\quad b_i\ge0 .
$$
仍令 $V$ 为主图协方差，记 $V^{A_1\cup A_2}$ 为扩图避开两张外图的主图块。写 $X_i=\sqrt2\,a\cdot s_i$，$X_f=\sum f_i X_i$，$Z_j=\sqrt2\,a\cdot B_j$，$a$ 为固定实单位轴。按[接入图](../schur/branch.md#两份测量)，在单独的 $A_j$ 自由零场律下记
$$
   \psi_j(q)=\mathbb E_{A_j}e^{\sqrt q\,a\cdot B_j},\qquad
   \frac{\psi_j(1-s)}{\psi_j(1)}
       =\prod_l(1-p_{jl}s),\qquad
   p_j=\sum_l p_{jl},\quad r_j=\sum_l p_{jl}^2,\quad
   t_j=\frac{p_j^2}{p_j-r_j/\alpha}.
$$
若 $p_j=0$ 则 $t_j=0$。有
$$
 \boxed{\begin{aligned}
 V^{A_1\cup A_2}
     &\succeq (V^{-1}+p_1 e_xe_x^\top+t_2 e_ye_y^\top)^{-1},\\
 V^{A_1\cup A_2}(f,f)
     &\ge \min_{c_1,c_2\in\mathbb R}
                      \mathbb E (X_f-c_1 Z_1-c_2 Z_2)^2 .
 \end{aligned}}                                                     \tag{4}
$$
第一式还可将两支及各自顶点交换。第二式的期望取扩图律，故也可将右端减为在外图全部单点上的线性预测残差。

给出第一张外图的所有自旋，令 $h=|B_1|$。主图只加了一处实场，因为第二张外图积分为常数。前一节的平均同样成立，只须将第一处时间因子改为 $\psi_1(1-T_x)/\psi_1(1)$。确实第一张外图的边缘相对其自由律有密度 $L(h)/\psi_1(1)$，和空轴桥比相乘后积分即得该因子。第二处时间因子一直保持为 $\psi_2(1-T_y)/\psi_2(1)$。这两因子恰是避开两张外图时未读配分的变化。平均逆响应改用
$$
      \mathbb E\lambda(h)\le\mathbb E[h m(h)]/2
                       =\mathbb E[s_x\cdot B_1]/2=p_1 .
$$

固定第一份报告时，第二支的时间因子可按[接入图的两份权估计](../schur/branch.md#从接入图到两份权)处理，给出下界 $(C(h)^{-1}+t_2 e_y e_y^\top)^{-1}$。具体地，添一枚只以耦合 $h$ 连到 $x$ 的新点，在所引证明中将新点当作硬删除点，固定其自旋恰给当前实场。其余端腿仍可在 $x$。由 (2) 和前述凸性即得 (4) 第一式。

最后给定主图后有 $\mathbb E[Z_1\mid D]=2p_1 X_x,\ \mathbb E[Z_2\mid D]=2p_2 X_y$，条件独立且各自平均条件方差为 $4(p_j-r_j/\alpha)$，见[两份测量](../schur/branch.md#两份测量)。主图边缘不变，故第二式的最小值是 $(V^{-1}+t_1 e_xe_x^\top+t_2 e_ye_y^\top)^{-1}$ 在 $f$ 的二次型。用 $p_1\le t_1$ 即证。第一份外图也可换成高斯读数，或只将第二支换成连续剂量。

若已有几个不同方向的场，(2) 中关于一处新场的仿射分解不能原样重复。这里没有将 (4) 迭代到任意多份接入图。
