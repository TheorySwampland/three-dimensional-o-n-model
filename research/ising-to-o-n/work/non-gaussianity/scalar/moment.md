# 单侧倾斜所需的格点小指数矩

**研究推导，待复核。** 假定[单侧场](sweep.md)的 W、$N\ge3$、牛顿核与可积纪录。本页给出额外假设下的格点控制。记 $D$ 为正半空间，$v\in C_c^\infty(D)$ 非负，$Y,Z$ 为两个横色，带 $\sqrt2$。用
$$
       D_R(v)=\frac1{2m_R}\sum_i v(i/R)(Y_i^2-Z_i^2).
$$
需要的附加条件是对每个所用 $v$ 有某个 $\eta_v>0$，使零场下
$$
          \limsup_R\mathbb E e^{\eta_v|D_R(v)|}<\infty .             \tag{1}
$$
$R$ 极限含先取热力学。按[连续张量的阶乘矩](../frequency/residual.md#阶乘增长)，格距极限的分布自动有小指数矩；(1) 要求取限以前的控制。下面先给一个足够的尺度条件。

## 在格点求和

[有限图无迹场 (1)](../../large-charge/tensorpressure.md)给出
$$
 \|D_R(v)\|_k\le C_N k
       \left(\sum_{i,j} V_i V_j K_{ij}^2\right)^{1/2},
   \qquad V_i=\frac{v(i/R)}{m_R},\quad
   K_{ij}=\langle Y_iY_j\rangle .                                  \tag{2}
$$
亦可用[带重数的永久式 (1)](../discovery/charge.md#带重数的两端)，对无自环的偶圈逐圈取 Hilbert–Schmidt 范数界。

若沿所取列
$$
                            \liminf_R b_R/g_R>0,                    \tag{3}
$$
则 (1) 成立。事实上由[普通增长 (1)](../twoplane/regular.md#结论)，那里先用任一 $3/2<\rho'<3$ 作包络，$b_l\le C(R/l)^\rho b_R$、$1<\rho<3/2$ 遂给 $B(r)\le C(R/r)^\rho b_R$。代入该页的 $q_R\lesssim B(r)/g_r$ 得 $g_r\lesssim (R/r)^\rho g_R$。以轴值控制同距位移，$2\rho<3$ 使平方核可和到 $C_v R^3g_R^2$，同点由 $g_R\gtrsim R^{-\rho}$ 也可计入。故 (2) 括号中至多为 $C_v(g_R/b_R)^2$。固定 $R$ 时平方和只用有限个位置，可先取热力学极限。由 (3) 即得所有阶数的统一线性矩界。

## 条件磁协方差

仍假设 (1)。记 $G_u$ 和 $C_u$ 分别为 $G$ 和 $G_D$ 受到**正二次倾斜**后的核，形式上写成
$$
             G_u=(G^{-1}-u\alpha v)^{-1},\qquad
             C_u=(G_D^{-1}-u\alpha v)^{-1}.                          \tag{4}
$$
用紧支上的 Neumann 级数理解，$u\ge0$ 充分小。尤其本页的 $G_u$ 在[负轴势核](../polar/field.md)的记法中是 $G_{-uv}$。在原场 $tX_{f_\epsilon}$ 上再加
$$
                  uD_R(v)+sY_g+\delta Y_g^2/2 ,
$$
其中 $g$ 为内窗，$s$ 固定实数，$0\le\delta$ 充分小。给定两张周期镜面真自旋 $\xi$。任意固定内窗 $l,w$ 的 $Y_l,Y_w$ 条件协方差在倾斜后概率律中按 $L^1$ 趋于
$$
             C_u(l,w)+\frac{\delta C_u(l,g)C_u(g,w)}
                                     {1-\delta C_u(g,g)} .         \tag{5}
$$
先固定 $\epsilon,t$ 取热力学和格距极限。$u,\delta$ 的小量门槛可选得与 $\epsilon,t$ 无关。没有给定镜面时，$Y$ 的磁律趋于以 $G_u$ 再按上式秩一变化的高斯律，均值由 $sY_g$ 产生。

给出投影论证，以免假设给定面以后张量噪声仍然独立。用 $\mathcal W$ 表把所有场和新增读数相对零场的指数权。由 (1)、磁窗的次高斯界及 Hölder，$u,\delta$ 足够小时 $\mathcal W$ 和逆都有所需的固定高矩，镜像位置同样成立。按[连续张量分解](../frequency/residual.md)，这些读数与其镜像的格距极限中
$$
   D_R(v)\rightsquigarrow
         \frac\alpha2\int v({:\mathcal Y^2:}-{:\mathcal Z^2:})+E(v),
$$
其中 $E(v)$ 及其镜像与整个高斯磁场独立。纯张量余项在两侧之间可相关。先只看高斯磁场部分。在一侧加上述指数，给定高斯面的条件协方差由完成平方给 (5)，记为 $C_*$。相应条件均值 $m_l,m_w$ 是面高斯空间的一次仿射变量。具体可先用有限个内窗逼近平滑的 Wick 二次型，再按指数矩界取限；条件高斯部分的确定性协方差由紧支上的有界逆收敛。面上的线性预测可从严格内侧磁窗逼近，见[半空间预测](../polar/box.md#一个半空间)。

在零场中用本侧的有限个磁窗和常数 $m_{l,j},m_{w,j}$ 逼近这两个仿射变量。形成
$$
     F_j=\mathcal W(Y_l-m_{l,j}),\qquad
     H_j=\mathcal W\big((Y_l-m_{l,j})(Y_w-m_{w,j})-C_*(l,w)\big).
$$
对每个固定 $j$，给定面后的平方范数恰为各自与镜像的配对。先送格距，再送 $j$，两份平方范数都趋于零。确实极限配对中分离出有限的纯张量指数因子；高斯磁场在给定面后两侧独立，每一侧的中心项条件均值为零。镜像格点与反射面相差至多一格时可按固定窗高矩和二点估计作同样的替换。

将近似仿射变量改成其有限图的面条件期望，误差按[磁预测](../reservoir/defect.md#同一个有界密度)在 $L^2$ 及任意所需固定高矩趋零，故条件期望中可把它们提出。再用 $\mathbb E[\mathcal W\mid\xi]$ 的逆矩界与 Hölder 相除，即得 (5)。最后可用去掉同点项的秩一作用 $U_R$ 代替 $Y_g^2/2$，因为二者的确定性差为 $o(1)$，见[长边式 (4)](../longitudinal/edge.md#一条带标量上界的长边)。
