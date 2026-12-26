# 稀疏高斯键长的条件磁化下尾和比热

研究推导，待复核。沿用[真实键的分组](color.md)及 $1<p<3/2$。三维最近邻 XY，$\beta_\chi\le\beta\le\beta_c$，$0<h\le1$。取
$$
       G(x)\le C(1+|x|)^{-p},\qquad
       G(x)\ge c(1+|x|)^{-q}.
$$
在整个闭区间可以统一取某个 $q=3/2-\delta<3/2$。在左端用[临界自由态逐点下界](../../../ising-to-o-n/work/xy-cft/axis/strict.md)，其后用 Ginibre。适当减小 $\delta$ 可要求 $p<q$。若只用[首次越界](../../../ising-to-o-n/work/infrared/scale.md#结论与临界点)，则用 $q=2$。记正场体磁化为 $M=M_\beta(h)$，$\ell=\log(2/h)$，$R=\lceil (A_0\ell/M^2)^{1/p}\rceil$，$A_0$ 为充分大的固定数。偶周期立方盒体积为 $V$，先固定 $h$ 再送体积。以下 $o_V(1)$ 对读数位置及所取分组一致。

## 结论

在偶环面用[分组 (1)](color.md)取得匹配 $I$。将每条 $e=ij\in I$ 按[高斯替换](../../../ising-to-o-n/work/uniform-phase-diagram/arm/radial.md#一同时替换互不相交的边)换成一个标准二维高斯向量 $H_e$，作用为
$$
               H_e\cdot\big[\sqrt\beta(s_i+s_j)+c_0 h e_X\big].
$$
原两端的直接场各减 $c_0 h\sqrt\beta$，取 $c_0>0$ 充分小。给定原自旋时这些向量独立，积分后恢复原图。只记录 $x_f=|H_f|^2/2$。对 $e$ 的指定起点 $i$，只给定其它 $f\in I$ 的长度，记后验磁化为 $m_i$。则
$$
       \boxed{\qquad
          \Pr(m_i<c R^{-q})\le h^2+o_V(1).
       \qquad}                                                       \tag{1}
$$
由此得到原图中 $U=\sum_e b_e s_i\cdot s_j$ 的全体有符号近邻权重估计
$$
    \boxed{\qquad
         \limsup_{V\to\infty}\sup_{b\ne0}
                 \frac{\operatorname{Var}_h U}{\sum_e b_e^2}
            \le C R^{3-p+2q}\log(2R) .
    \qquad}                                                         \tag{2}
$$
可和[一切有界度数图的正场估计](../../../ising-to-o-n/work/uniform-phase-diagram/arm/radial.md)的 $C h^{-2/3}$ 取小。这里的增益在 $M$ 相对较大时出现，用于[磁化起点的幂界](planar.md)。

## 低磁化事件上的块和

记 $B=B_i$ 为 [分组 (2) 中的保留终点集](color.md)，$n=\#B$。以下 $m_y=\mathbb E_h(X_y\mid x_{I\setminus e})$，$F^\circ_{yz}$ 为同样条件下的点积。其条件图在每条已读边上加一个半径 $\sqrt{2x_f}$ 的角点，给定 $x$ 后是非负场铁磁 XY。未读的 $e$ 积分恢复原作用。故所有 $m_y,F^\circ_{yz}$ 随每一个已读长度不减，且
$$
                        F^\circ_{iy}\ge c R^{-q}\qquad(y\in B).
                                                                    \tag{3}
$$
确实只须将场和替换边全部删去，再限制到小盒自由图。长度律满足 FKG 格条件，因为对不同长度坐标，角配分对数的混合偏导是两个非负组合的边或场余弦的协方差，用 Ginibre。于是给定任一正概率递减事件 $E$，有
$$
  \frac1{n^2}\sum_{y,z\in B}\mathbb E(F^\circ_{yz}\mid E)
        \le\frac1{n^2}\sum_{y,z\in B} F_h(y-z)+o_V(1)
        \le M^2+C R^{-p}+o_V(1)\le C M^2+o_V(1).                  \tag{4}
$$
$F_h$ 为无限体积正场点积。第二步用[正场与零场的比较](../../../ising-to-o-n/work/lee/response.md#正场与分离源) $F_h\le M^2+G$ 和 $n\gtrsim R^3$。

另一方面，未条件化时
$$
       \Pr\left(\sum_{y\in B}m_y<nM/2\right)
                    \le e^{-c M^2 R^p}+o_V(1).                    \tag{5}
$$
先按条件 Jensen 换回真实自旋和的负指数矩。由[带实背景的中心化压强界 (1)](../../../ising-to-o-n/work/walsh/finite/pencil.md#结论)，该和的次高斯参数是横向二点在 $B\times B$ 上的和。过体积极限后至多为 $C n^2 R^{-p}$，仍用横向核受零场核控制。取最优负参数即得。这里允许补偿场改变符号，未对混号场下的协方差使用零场比较。上述有限窗过极限对指定 $R$ 时所有可能的 $B$ 一致，因为平移后只有有限种。

## 在同一个条件图上合用全部终点

对任何固定后验图，将正场接到鬼点 $o$。取 $P=i-o$、$d_y=y-i$，以点名代表单位荷，以 $c(\cdot)$ 表示归一化角矩。对非负数 $u_y$，
$$
 \left(\sum_y u_y F^\circ_{iy}m_y\right)^2
              \le m_i\sum_{y,z}u_y u_z F^\circ_{yz}\,c(y+z-i-o).
                                                                    \tag{6}
$$
这是[多份移荷 Gram 阵](../erosion/matrix.md#任意多份荷移动)在列 $0,d_y$ 上的 Cauchy。四荷按[配对上界](../../../ising-to-o-n/work/switch/identity.md#四个外腿)至多为 $F^\circ_{iy}m_z+F^\circ_{iz}m_y$。取 $u_y=1/F^\circ_{iy}$ 于 $B$、其余为零，沿用[内区平均下界](../xy/inside.md#任意外端的上矩)的权重，得
$$
           \left(\frac1n\sum_B m_y\right)^2
               \le \frac{2m_i}{n^2}
                    \sum_{y,z\in B}\frac{F^\circ_{yz}m_z}{F^\circ_{iz}}
               \le C R^q m_i\,\frac1{n^2}\sum_{y,z\in B}F^\circ_{yz}.
                                                                    \tag{7}
$$
这一步逐表成立，不需要对两份图的归一化交叉使用 Cauchy。

取 $E=\{m_i<c_* R^{-q}\}$，这是递减事件。若其概率至少 $h^2$，由 (5) 且 $A_0$ 充分大，左侧在 $E$ 下的均值至少为 $M^2/8$，而由 (4) 右侧至多为 $C c_* M^2+o_V(1)$。取 $c_*$ 充分小即矛盾，证得 (1)。

## 传回真实能量

用[正场径向估计的两个条件矩](../../../ising-to-o-n/work/uniform-phase-diagram/arm/radial.md#三一维积分)，$b_*,d_*$ 是进一步删去未读高斯点后，合场的复一次与二次矩。其式 (6) 及 (7) 给
$$
     b_*^2/d_*\le C\min(h^{-2/3},b_*^{-2}),\qquad
                    c_0 h+\sqrt\beta(m_i+m_j)\le C b_* .
$$
第二式的左边是只给定其它长度时 $H_e$ 的纵向均值，先按 $x_e$ 积分该文 (7) 的上界即可。因而由 (1)，
$$
             \mathbb E[b_*^2/d_*]\le C R^{2q}+o_V(1).
$$
在所引 (8) 最后一步先保留 $b_*^2/d_*$，在其它长度上对 $b_*/\sqrt{d_*}$ 和平方公式代价的平方根用 Cauchy，再对匹配求和，得到一组上的方差上界 $(C R^{2q}+o_V(1))\sum_{e\in I} b_e^2$。还原真实边时 $h$ 倍的线性自旋项只增加 $O(h)\sum b_e^2$。这是[远处记录传到方差的步骤](../thermal/censor.md)在二维内空间下的直接用法，用的径向分部取上引 XY 版本。对所有组用二阶范数三角及 Cauchy，再代入分组数，即得 (2)。
