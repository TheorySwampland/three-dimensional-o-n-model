# 保留实际避开的有号 Schur 比较

**研究推导，待复核。** 有限零场铁磁 XY。记 $z_i=e^{\mathrm i\theta_i}$，复二点 $G_{ij}=\langle z_i\bar z_j\rangle$，$V=D\sqcup S$。对 $D$ 上任意实表 $f$ 记
$$
 W_f=\sum_{i\in D} f_i z_i,\qquad
 M_S(f,f)=\sum_{i,j\in D} f_i f_j\,\Pi_{ij}\{\omega\cap S=\varnothing\}.
$$
$\Pi$ 是[普通桥](../../non-gaussianity/interior/damping.md)，总质量为 $G_{ij}$。$M_S$ 是一张与原图真空相接的核。由[真空删圈表示](../../non-gaussianity/cascade/erosion.md#和独立整点删除的比较)，它是减弱平方半径后自由二点的平均，特别半正定，逐项不超过自由诱导子图二点 $G^D$。

## 有号核的结论

若跨割边矩阵秩至多一，写 $J_{ia}=2u_i v_a$，$i\in D,a\in S$，$u,v\ge0$，则
$$
 \boxed{\quad
     G_{DD}-G_{DS}G_{SS}^{-1}G_{SD}\ \preceq\ M_S .
 \quad}                                                             \tag{1}
$$
更精确地，对每个实 $f$，只需用 $V_v=\sum_{a\in S}v_a z_a$ 作实线性预测，即有
$$
                       \min_{c\in\mathbb R}\mathbb E|W_f-cV_v|^2
                              \le M_S(f,f).
$$
若 $D$ 的各分量 $D_j$ 分别经各自的一对点 $a_j,b_j\in S$ 与外侧相连，且每个跨割矩阵为
$$
   J_{ia}=2u_{ji}(A_j\mathbf1_{a=a_j}+B_j\mathbf1_{a=b_j}),
      \qquad i\in D_j,\quad u_{ji},A_j,B_j\ge0 ,
$$
则同一对点可任意多次复用。若任意两组不同点对所接的分量之间均由某个 $S$ 中的单点分离，(1) 仍成立。此情形总割秩可以任意大。

这里加强的是[秩一割](../../large-charge/obstacleloss.md)及[两端割](../../large-charge/schurpositive.md)的比较核与源的符号范围。两处改动分别是把正向铅笔延伸到实方向，以及把条件横向核认作实际避开。只有对非负 $f$ 才在最后用 $M_S(f,f)\le G^D(f,f)$。若改成任意有号表对 $G^D$ 的比较，单点 $S$ 也已有[反例](../kelvin/schur.md)。

## 条件横向核

先只假设每个 $D_j$ 各自有秩一割，不要求外向量只在两点有值。令 $U_j=\sum_{i\in D_j}u_{ji}z_i$，外向量为 $v_j$，$V_j=\sum_{a\in S}v_{ja}z_a$，$x_j=|V_j|^2$。记 $K_j(x)$ 为 $D_j$ 上加平行场 $2\sqrt x\,u_j$ 后 $\operatorname{Im} W_{f|D_j}$ 的二阶矩。则
$$
                   M_S(f,f)=2\mathbb E\sum_j K_j(x_j).              \tag{2}
$$
右侧对全图的 $S$ 边缘取均值。确实，在给定 $S$ 后，把该分量同时转到场沿第一轴，场为零时任意选轴。展开 $Y_iY_k$，$Y_i=\operatorname{Im} z_i$。每个局部角矩是成对收缩之和，外腿及边端按其颜色相接。两枚横向腿必须相接，因本分量所有外场腿沿第一轴。固定这条迹后，每点从局部角矩的配对阶乘中扣出迹所占的各次访问，余下的图仍是带原外场的真空。沿迹每一步付 $J_e/2$，两枚腿合付 $1/2$，各点其余因子是[实际时间密度](../../os/vector/suffix.md#时间密度)中的剩余半径。对 $S$ 积分，余图真空回到全图，正是要求这条迹不碰 $S$ 的普通桥展开。各分量之间没有避开 $S$ 的桥。由线性性得到 (2)。

## 有号的铅笔

在一个分量上省去下标。按[径向方差论证](../../large-charge/obstacleloss.md#条件均值随半径的变化)，定义
$$
 L(t,s)=\mathbb E_D e^{tU+\bar U+sW_f},\qquad
 r(x)=\partial_s\log L(x,0),\qquad d(x)=-\partial_s^2\log L(x,0).
$$
所需的是 $L$ 有近似
$$
 L_m(t,s)=L_m(0,0)\det(I+tP_m+sQ_m),
 \qquad P_m\succeq0,\quad Q_m=Q_m^{\mathsf T},
$$
在复紧集上连同固定阶导数收敛。先取全部 $u_i>0$，可选 $b\ge0$ 使 $f+bu\ge0$。将该文的二元实稳定逼近用于 $u$ 和 $f+bu$，再作实代换 $(t,s)\mapsto(t-bs,s)$，就得到上式，$Q_m$ 是两个半正定矩阵之差。其余 $u$ 最后按连续性放开。

在 $P_m$ 的特征基中，记正特征值为 $1/y_l$，$c_l=y_l(Q_m)_{ll}$，相应的读数满足
$$
 r_m(x)=c_0+\sum_l\frac{c_l}{x+y_l},\qquad
 d_m(x)=\|(I+xP_m)^{-1/2}Q_m(I+xP_m)^{-1/2}\|_{\rm HS}^2
                      \ge\sum_l\frac{c_l^2}{(x+y_l)^2}.
$$
这一步允许 $c_l$ 为任意实数。条件于 $S$ 后，
$$
 \mathbb E[W_f\mid S]=V_v r(x),\qquad
 \mathbb E[|W_f-\mathbb E(W_f\mid S)|^2\mid S]=2K(x)-x d(x),
 \qquad x=|V_v|^2 .
$$
第二式由把场转到第一轴后比较 $W_f$ 的一次及二次同号矩得到。对整体秩一割，在整个 $D$ 上读这组公式。用[径向方差引理 (3)](../../large-charge/obstacleloss.md#径向方差引理)，对以 $x L_m(x,0)$ 重称的外侧自由律有 $\operatorname{Var}(r_m)\le \mathbb E d_m$，因为该引理本来就允许有号 $c_l$。$x$ 有界，$L(x,0)\ge1$，故取极限后
$$
                \min_c\mathbb E[x(r(x)-c)^2]\le \mathbb E[xd(x)] .
$$
无割边时直接取零预测。加回条件方差，再用 (2) 得 (1)。

同一对 $a,b$ 外接的各分量，照[两种径向权](../../large-charge/schurpositive.md#同时预测多个分量)，将条件均值分解到 $z_a\pm z_b$，分别用权 $2\pm2\operatorname{Re}(z_a\bar z_b)$。上述 $c_l$ 先乘上 $(A_j\pm B_j)/(2A_j B_j)$ 再应用该文 (3)，$A_j B_j=0$ 时条件均值已经线性。两权加回后恰得到总预测误差至多 $\sum_j\mathbb E x_j d_j(x_j)$，因为
$$
     \sum_{\pm}\frac{(A_j\pm B_j)^2}{4}|z_a\pm z_b|^2=x_j.
$$
不同组有单点分离时，把各组条件均值投影至全部 $S$ 上，投影残差由[分离点正交](../../large-charge/schurpositive.md#分离点与任意秩)可相加，得到同一结论。再加各分量条件方差即得所述推广。

## 继续删除的确切条件

若希望以任意顺序继续删除，一个充分条件是对各 $S$ 和 $i\notin S$ 都有
$$
            M_S-M_{S\cup\{i\}}
               \ \preceq\ \frac{M_S(\cdot,i)M_S(i,\cdot)}{M_S(i,i)}.
                                                                    \tag{3}
$$
这里在原点集上给已删点补零。于是对 $M_S$ 作单点 Schur 补后不超过 $M_{S\cup\{i\}}$，而 Schur 补对矩阵序单调。逐次取极小即推出无割秩假设的 (1)。若用实际删圈后的随机图 $q$ 逐图作一步比较，右端变为先取秩一商再作均值，大于等于 (3) 的右端。但一般图上的 (3) 已被[多枚弱叶的逐点增量反例](../../non-gaussianity/fock/leaf.md#逐点迭代不能推广)排除，连非负源也可失败。该反例未否定任意割的 (1)。

## 两出口的正源情形

另有不要求两列耦合成比例的已知特例。若 $D$ 只接到 $S$ 内同一对点，且 $f\ge0$，则[两出口的圆周投影](../../embedding/association/port-circle.md#归结为角度上的线性预测)的中间式 (2)–(3) 实际上保留 (1) 的右端。给定 $S$ 角，在 $D$ 上取条件均值 $m$，记 $\Delta=m^2-\mathbb E[W_f^2\mid S]$。该文用 $\mathbb E|\Delta|$ 压住 $m$ 对两出口的线性投影残差，而条件方差加 $|\Delta|$ 至多为不接任何场边的普通配对读数 $U_f$。按[给定分区的路径解释](../../embedding/association/probe-mirror.md#混合界)，$\mathbb E U_f=M_S(f,f)$。因此在其中最后一次用 $G^D$ 放大之前就得到此处的 (1)。这个补充只读非负窗。
