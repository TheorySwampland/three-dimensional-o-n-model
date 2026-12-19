# 反射切面与开迹留在一侧的四点读数

沿用[圆周副本与 Gram 表示](gram.md)的归一化。对有限反射对称盒，以下切面估计无条件成立。最后的尺度结论需要一条开迹停留概率下界，本文未证明该下界。

## 设定和结果

设图由两个反射同构的半图 $H_-,H_+$ 及跨面边 $i i^*$ 组成，$i\in H_-$，$*$ 为反射。耦合非负并反射对称，可取三维自由长方盒和格点间的坐标反射面。$a,c$ 在左半图，$x,y$ 在右半图。记 $Z$ 为配分函数，$G_{ix}=\langle z_i\bar z_x\rangle$ 为点积二点函数。令

$$
L_{ac;xy}=\frac{G_{ax}G_{cy}+G_{ay}G_{cx}
-\langle z_a z_c\bar z_x\bar z_y\rangle}{2}.
$$

取两份独立有向流，电荷 $a-x,c-y$。把第二份反向，与第一份合并为 $\alpha$ 层。加上 $\alpha$ 端头后，各顶点对出入半边取均匀双射，样本总质量为 $G_{ax}G_{cy}$。$L_{ac;xy}$ 等于 $a$ 接到 $c$ 的质量。令 $S_{ac;xy}$ 为该开迹完全在 $H_-$ 内的质量。特别地，$0\le S_{ac;xy}\le L_{ac;xy}$。

**定理。** 固定 $a,c$，有正半定 Gram 核 $S_{ac;xy}$，并且对右半的任意实权 $h$，

$$
0\le S_{ac;hh}\le
\sqrt{G_{aa^*}G_{cc^*}}\sum_{x,y}h_xh_yG_{x^*y}.
\tag{1}
$$

左侧与右侧均为双线性延拓。若左侧取两组非负权 $f,g$，则可将系数替换为
$\sqrt{G_{ff^*}G_{gg^*}}$，其中 $G_{ff^*}=\sum_{a,b}f_af_bG_{ab^*}$。特别有

$$
\begin{aligned}
0&\le S_{ac;xx}+S_{ac;yy}-2S_{ac;xy}\\
&\le\sqrt{G_{aa^*}G_{cc^*}}
\big(G_{x^*x}+G_{y^*y}-2G_{x^*y}\big).
\end{aligned}
\tag{2}
$$

同址标记 $x=y$ 时，$S_{ac;xx}$ 也正好等于下一个样本中的停留质量。取两份有源流 $a-x,c-x$，以第一份减第二份为 $\alpha$ 层，以和为 $\delta$ 层，电荷是 $a-c$ 和 $a+c-2x$。只在 $\alpha$ 层加上 $a,c$ 端头，无需在 $x$ 加端头。其唯一开迹记为 $\gamma$，则

$$
S_{ac;xx}=G_{ax}G_{cx}\,\mathbb P_{a-x,c-x}(\gamma\subset H_-).
\tag{3}
$$

两点乘积为零时右边解作零质量。事件只需看左半的配对，右半的全部配对加总为一。在 $x$ 处先抵消一正一负端头不会改变左边的事件。这一步只适用于留左事件，未声称抵消后整条迹的分布相同。

## 切面分解

设单份流的跨面数据 $m$ 记录每条边的正向、反向次数 $m_i^+,m_i^-$。必须保留两种次数，只有净流量不足以确定左半配对的分母。令

$$
w(m)=\prod_i\frac{(J_{ii^*}/2)^{m_i^++m_i^-}}{m_i^+!m_i^-!},
\qquad \pi(m)=\sum_i(m_i^+-m_i^-)i,
\qquad d_i(m)=m_i^++m_i^- .
$$

正向从左至右。左图耦合记作 $J^-$，$Z_{J^-}(P)$ 是左图上源为 $P$ 的未归一化有向流和。定义切面向量

$$
v_a(m)=\sqrt{w(m)/Z}\, Z_{J^-}(a-\pi(m)),\qquad
u_x=v_{x^*}.
$$

右半流的电荷取反并反射即得

$$
G_{ax}=\langle v_a,u_x\rangle,\qquad
\|v_a\|^2=G_{aa^*},\qquad
\langle u_x,u_y\rangle=G_{x^*y}.
$$

对两份跨面数据 $m,n$，令 $K_{ac}(m,n)$ 为左半两份流及其配对满足开迹 $a\to c$ 未用跨面边的总质量，含共同因子 $\sqrt{w(m)w(n)}/Z$。左半顶点的配对内有跨面边所带的全部半边。于是

$$
0\le K_{ac}(m,n)\le v_a(m)v_c(n),\qquad
S_{ac;xy}=\langle u_x,K_{ac}u_y\rangle .
\tag{4}
$$

上界只丢弃路径事件。对不同的实向量 $U,V$，由逐项绝对值和 Cauchy–Schwarz，

$$
|\langle U,K_{ac}V\rangle|
\le \langle |U|,v_a\rangle \langle |V|,v_c\rangle
\le\sqrt{G_{aa^*}G_{cc^*}}\|U\|\|V\|.
$$

先把 (4) 对左侧 $f_a g_c$ 求和再取范数，可保留 $\|v_f\|\|v_g\|$。整个论证允许无穷可数的跨面流值，因为 $v_a,v_c$ 平方可和。

为见 $K_{ac}$ 半正定，披露左开迹 $\gamma:a\to c$ 的边副本、次序及在另一层的方向。按[开迹分解](gram.md)记其和层源为 $s$，令 $r=(a+c-s)/2$。在披露过的顶点对配对阶乘作 Beta 分解，写 $p_i=\sqrt{t_i}$，$K^-_{ij}=p_i p_jJ^-_{ij}$。跨面边的每个左半边也落在剩余配对中，所以余因子为

$$
C_m=\sqrt{w(m)/Z}\,\prod_i p_i^{d_i(m)} Z_{K^-}(r-\pi(m)).
$$

余图另一份给出完全相同的 $C_n$。沿开迹的配对及其阶乘积分权与 $m,n$ 无关，记为 $d\rho$，故 $K_{ac}(m,n)=\int C_m C_n\,d\rho$。包括 $a=c$ 且路径不使用任何边的情况。代入 (4)，并在算子范数上界取 $U=V=\sum_x h_xu_x$ 即得 (1)。

## 可用的充分条件

取反射对称的有限盒列及右侧窗口 $W$。假设左侧有非负权 $f$，右侧有参考点 $x_0$，满足

$$
S_{ff;x_0x_0}\ge d>0,\qquad
\sup_{x\in W} G_{ff^*}
  \big(G_{x^*x}+G_{x_0^*x_0}-2G_{x^*x_0}\big)\le d/4 .
$$

允许 $d$ 随盒子变化。把 $S_{ff;xy}=\langle B_x,B_y\rangle$ 代入 (2)，可见 $\|B_x-B_{x_0}\|\le\sqrt d/2$。任取正权 $h$ 支持在 $W$，则

$$
L_{ff;hh}\ge S_{ff;hh}\ge\tfrac14 d\left(\sum_{x\in W}h_x\right)^2.
\tag{5}
$$

确实，先将 $\sum h_xB_x$ 与 $(\sum h_x)B_{x_0}$ 相减，再用三角不等式。若 $L_{ff;hh}$ 与 $G_{ff}G_{hh}$ 同量级，即可给 $L_{f+h,f+h;f+h,f+h}$ 以及相应同分量四阶亏损下界。

在全空间反射不变极限，固定有限端点时可对 $S$ 的数值取对角子列实现 (1) 至 (5) 的传递。这里无需假定完整流的极限仍由有限开迹组成。若反射两点核在所取尺度有一致连续控制，$G_{ff^*} G_{x_0^*x_0}$ 与 $G_{fx_0}^2$ 可比，则所缺的主要输入是 (3) 对左侧端点加权平均后能保留固定比例。总质量 $L_{ff;x_0x_0}\ge G_{fx_0}^2/2$ 本身没有留左限制，不能替代这个输入。
