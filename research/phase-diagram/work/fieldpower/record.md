# 在磁化率端点取到五比十一上指数的必要条件

研究推导，待复核。三维最近邻零场单位球面模型，固定有限整数 $N\ge3$。在偶周期磁化率首次发散点 $\beta_*$ 取周期热力学极限 $\pi$。$M(h)$ 为齐次正场的体磁化。记 $z=X+\mathrm iY$，写
$$
   K_k(v)=\pi(z_0^k\bar z_v^k),\quad
   X_R=\sum_{v\in Q_R} \pi(Y_0Y_v),\quad
   p_k=\limsup_{R\to\infty}\log_R(R^3 K_k(R e_1)^{1/k}).
$$
以下假设
$$
                \liminf_{h\downarrow0}\frac{\log M(h)}{\log h}
                                     =\frac5{11}.                   \tag{1}
$$
按[弱场下幂](../disorder/average.md)，这等价于 $M(h)=h^{5/11+o(1)}$ 在全部充分小场强的意义下成立。单列场强上 $M(h)\asymp h^{5/11}$ 不保证 (1)。

## 结论

若 (1) 成立，则
$$
        \boxed{\qquad \limsup_{R\to\infty}\log_R X_R
                          =p_1=p_2=p_3=\frac98 .\qquad}            \tag{2}
$$
在**每列** $X_R=R^{9/8+o(1)}$ 的半径上，方差归一的磁盒四次亏损至少为 $R^{-o(1)}$。因此有[零场真迹上的两组点](origin.md#允许任意小的幂损失)、[同表的两枚正交补标记](marked.md#局部磁窗中的高水平集合)，三、四分量还给[同窗两桥的公共占用下界](overlap.md)。这些条件仍未排除 (1)。

反过来，只要 (2) 中任意一个上指数不等于 $9/8$，或所有这种尺度都不容许上述真迹下界，则有 $\epsilon>0$ 及任意小场强组成的列满足
$M(h)\ge h^{5/11-\epsilon}$。这里不宣称把严格增益推至所有充分小的 $h$。

## 选取局部场强

按[周期端点及零场平移不变态](../../input/README.md#哪些温度必须分清)，$m_*(\beta_*)=0$。设 $P$ 为实场体增压。由 (1) 有 $P(h)\le h^{16/11+o(1)}$。取 $h=R^{-33/16-\eta}$，$\eta>0$ 固定。按[真实零场棋盘](../neutrality/divide.md#盒内变更强度)，
$$
       \log(1+c h^2R^3 X_R)\le \log\pi e^{h X_{Q_R}}
                         \le |Q_R| P(h)\longrightarrow0 .
$$
故 $\limsup\log_R X_R\le9/8$，令 $\eta$ 趋零即可。由[轴值与盒和](../../../ising-to-o-n/work/large-charge/tensorhardy.md)及荷矩上界，有 $p_k\le p_1\le\limsup\log_R X_R$。而[二荷时间下界](../../../ising-to-o-n/work/non-gaussianity/returnpath/midpoint.md#二荷时间)已给 $p_2\ge9/8$，不需要四点假设。所以前三个上指数的等号以及所用半径列的存在均得证。

在任一这样的列上把场改成 $h=R^{-33/16+\eta}$，$0<\eta<1$。写 $b=\mathbf1_{Q_R}/\sigma_R$，$\sigma_R^2=\pi X_{Q_R}^2$，以及 $t=h\sigma_R=R^{\eta+o(1)}$。若 $d_b\le R^{-5\eta}$，则[实窗乘积](local.md#方差归一时的四次亏损)的每个 $p_j$ 至多 $R^{-5\eta/2}$。从而
$$
     c R^{2\eta+o(1)}
          \le\log\pi e^{t X_b}
          \le |Q_R|P(h)\le R^{16\eta/11+o(1)}
$$
矛盾。左端用 $p_j t^2\to0$ 一致及 $\sum p_j=1$。故 $d_b\ge R^{-o(1)}$。按[实窗推论](origin.md#允许任意小的幂损失)得到 $R^{1+o(1)}$ 上的三荷点对。对横向三荷用轴反射 Cauchy，将最大坐标位移保留在轴上、其余平移去掉，得 $K_3(v)\le K_3(|v|_\infty e_1)$。于是 $p_3\ge9/8$，完成证明。
