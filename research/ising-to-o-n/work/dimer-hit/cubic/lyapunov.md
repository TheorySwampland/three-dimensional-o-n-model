# 首根的两个混合方向

## 只留一个长方向

采用[首根删点](first-delete.md#插入标记的公式)的归一化。取 $A$ 为逐项正的逆 $M$ 矩阵，$B=A^{-1}$，$u=B\mathbf1\ge0$。当前标记集为整个指标集。取 $x$ 为首根，并假定较小标记集首根均不早于 $x$。特别地，开路径权给出 $M_i>0$，每个起点都有经过整个标记集的一条正权路径。记
$$
 \begin{aligned}
       m&=AM,\qquad a_i=A e_i,\\
       H&=x(m\mathbf1^\mathsf T+\mathbf1m^\mathsf T)-ACA,\\
       v_{ij}&=e_i/M_i-e_j/M_j,\qquad
       w_{ij}=a_i/m_i-a_j/m_j .
 \end{aligned}
$$
两方向均垂直于 $M$。除[两列归一化差的二次型](../orthogonal.md#用最大值原理消去重复标记)外，以下混合条件也足够，
$$
 \boxed{\qquad
       v_{ij}^\mathsf T C w_{ij}
             \ge -x\left(\frac{u_i}{M_i}+\frac{u_j}{M_j}\right)
                       \qquad(i\ne j).
       \qquad}                                                       \tag{1}
$$
其中第一方向只用两个坐标，右侧在源以外为零。没有断言已在一般图上证明 (1)。

事实上由行恒等式 $(CA)_{ii}=xM_i$，取 $L=\operatorname{diag}(m_i/M_i)B$，则
$$
 \frac{(LH+HL^\mathsf T)_{ij}}{m_i m_j}
  =v_{ij}^\mathsf T C w_{ij}
       +x\left(\frac{u_i}{M_i}+\frac{u_j}{M_j}\right).                \tag{2}
$$
此式在对角也成立。因此 $Y=LH+HL^\mathsf T$ 逐项非负。$L$ 与正定矩阵相似且非对角元非正，所以 $e^{-t L}$ 在 $t\ge0$ 时逐项非负并指数衰减。直接对 $e^{-tL}H e^{-tL^\mathsf T}$ 积分给出
$$
                     H=\int_0^\infty e^{-tL}Y e^{-tL^\mathsf T}\,dt
                       \ \ge 0
$$
其中不等式逐项成立。于是对任意 $b=Aq$，$q\ge0,\ \sum q_i\le1$，有
$b^\mathsf T C b\le 2x b^\mathsf T M$。这恰够建立下一次删点比较。在所有图上验证 (1) 将推出[两键锐绝对值界](first-delete.md#首根比较为何足够)。

## 混合式的直接读法

令 $Z_k=X_k+\mathrm i\sqrt{2x}\,e$，$P=\prod_k(Z_k^2/2)$，记去掉第 $i$ 个因子的多项式为 $P_{-i}$。从[分部积分](first-delete.md#十二点链否定逐项比较)得
$$
  \tfrac12\mathbb E[Z_i\cdot Z_j P_{-i}]=(CA)_{ij}-x M_i .
$$
故
$$
 v_{ij}^\mathsf T C w_{ij}
   =-\tfrac12\mathbb E\left[
       Z_i\cdot Z_j\left(\frac{P_{-i}}{M_i m_j}
                         +\frac{P_{-j}}{M_j m_i}\right)\right].
$$
这里的符号需要两个方向的和，不能一概逐个估计，见前述十二点链。

另一种读法直接涉及径向权。用原实高斯量，分别对 $i,j$ 两个因子作替换
$$
 X_i\longmapsto X_i+\frac{s}{M_i m_j}X_j,\qquad
 X_j\longmapsto X_j+\frac{s}{M_j m_i}X_i .
$$
外部频率保持不变。乘入组合后作虚轴平移，取 $s=0$ 的一阶导数，得 $-2v_{ij}^\mathsf T C w_{ij}$。因此 (1) 的零右侧版本也可理解为这种同时改变两个标记时，首根处的特征函数一阶变化非正。

## 条件半正定形式

若将 (1) 的右侧加强为零，并把两个点的差扩成任意实系数 $z$，$\mathbf1^\mathsf T z=0$，所需条件成为
$$
             z^\mathsf T \operatorname{diag}(1/M) C A
                            \operatorname{diag}(1/m)z\ge0 .           \tag{3}
$$
它蕴含 $C$ 在 $M^\perp$ 上半正定。事实上 (3) 等价于
$y^\mathsf T C L y\ge0$ 对 $y\perp M$，因为 $y=A\operatorname{diag}(1/m)z$。又 $L^\mathsf T M=M$，故 $e^{-tL}$ 保持这个超平面。对 $y^\mathsf T e^{-t L^\mathsf T} C e^{-t L} y$ 求导并积分到无穷即得结论。这个加强版不是推出任意图锐上界的必要步骤。
