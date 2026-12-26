# 同一向量场后验的差角开迹

**有限图定理，研究推导待复核。** 取无自环的有限铁磁 XY 图，边强 $J_e\ge0$，零场配分为 $Z$。记 $s=(\cos\theta,\sin\theta)$，$z=e^{\mathrm i\theta}$，$z^P=\prod_x z_x^{P_x}$。复协方差按双线性定义。以下两份后验使用**同一张实向量场**。场没有共同方向时也能从协方差中抽出一条避开所有场腿的[双副本开迹](../../ising-i/trace.md)，但固定数据下沿路留下的是复数平方。

## 沿迹抽取

给定 $y=(y_x)\in(\mathbb R^2)^V$、$t_x\ge0$。写
$$
 Z_{p,y}(P)=\int z^P
   \exp\left(\sum_{e=uv}J_e p_u p_v s_u\cdot s_v
           +\sum_x\sqrt{t_x}\,p_x y_x\cdot s_x\right)\,d\theta ,
 \qquad
 L(y)=\frac{Z_{1,y}(0)}Z\exp\left(-\frac12\sum_x t_x\right).
$$
$d\theta$ 是积 Haar 概率。下标 $y$ 的均值用 $p=1$ 和场 $\sqrt{t_x}y_x$。$L$ 为报告 $Y_x=\sqrt{t_x}s_x+N_x$ 相对于积标准二维高斯 $\gamma$ 的密度。对同号部分取负号，令
$$
 C^\epsilon_{ab}(y)=-\epsilon\operatorname{Cov}_y(z_a,z_b^\epsilon),
 \qquad \epsilon=\pm1 .
$$

取任意从 $a$ 到 $b$ 的有序步列 $\sigma$，允许重复点、重复边，$a=b$ 时包括零步。每步给一枚附加方向 $\eta$，不要求沿行走方向。记 $D\eta$ 为各步所选的角指数之和，即每步贡献 $u-v$ 或 $v-u$。每个顶点出现一次就给一枚非负时间 $u_j$，含首尾在内共 $1+|\sigma|$ 枚。取
$$
 T_x=\sum_{j:\sigma_j=x}u_j<1,\quad p_x=\sqrt{1-T_x},
 \quad P=\tfrac12(a+\epsilon b+D\eta),\qquad
 dw=\prod_{e\text{ 逐步}}\tfrac12 J_e\ \prod_j du_j .
$$
$P$ 为整数荷，顶点记号也表示单位正荷。$dw$ 对所有步列和方向求和。则
$$
 \boxed{\qquad C^\epsilon_{ab}(y)
      =\int\left(\frac{Z_{p,y}(P)}{Z_{1,y}(0)}\right)^2dw .\qquad}       \tag{1}
$$
在 $y=0,\epsilon=-1$ 时是[和方向开迹的时间测度](../separated/erasure.md)。$\epsilon=1$ 时，$P$ 总荷为一，零场下逐路为零。

用两份独立后验 $\theta^1=\alpha+\delta,\theta^2=\alpha-\delta$。实边指数为 $2J_e\cos\nabla\alpha\cos\nabla\delta$，场指数为 $2\sqrt{t_x}\,y_x\cdot s(\alpha_x)\cos\delta_x$。差的乘积给
$$
  -\tfrac\epsilon2 (z_a^1-z_a^2)
                 ((z_b^1)^\epsilon-(z_b^2)^\epsilon)
       =2 e^{\mathrm i(\alpha_a+\epsilon\alpha_b)}
                                     \sin\delta_a\sin\delta_b .
$$
把 $\delta$ 作两维实色的[球面配对](../../continuity/real-wick.md)。正弦标记必彼此相接，途中不能接余弦场腿。将此迹按从 $a$ 出发的次序抽出。抽取带编号的边时，顺序选择的下降阶乘恰消去相应的指数级数阶乘。点上原有 $m+k$ 对，抽去 $k$ 对，配对分母由
$$
 \frac{1}{2^{m+k}(m+k)!}
   =\frac{2^{-k}}{2^m m!}\int_{\sum_{j=1}^k u_j<1}
                           (1-\textstyle\sum_j u_j)^m\prod_j du_j
$$
分开。剩余半边及剩余场腿各乘 $p_x$。首尾标签的因子二与边的二合计消去沿途全部 $2^{-k}$。抽出的普通边各留下 $J_e\cos\nabla\alpha$，再展成两种方向。余图指数标签为 $2P$，只在 $\alpha$ 上。换回两份原角即得 (1)。有限图上对各坐标取绝对值的展开也绝对收敛，且可由常数乘 $\exp(C\sum_x |y_x|)$ 支配，故可先抽迹再积分。

## 沿迹取模的费用

将 (1) 限到任一事件 $A$，记为 $C^\epsilon_{ab,A}$。事件可看步列、方向、时间，不看 $y$。把复数平方换成模方记为 $B^\epsilon_{ab,A}$。有
$$
     |C^\epsilon_{ab,A}|\le B^\epsilon_{ab,A},\qquad
     B^\epsilon_{ab,A}-\Re C^\epsilon_{ab,A}
       =2\int_A \left(\frac{\Im Z_{p,y}(P)}{Z_{1,y}(0)}\right)^2dw .
                                                                    \tag{2}
$$
特别地，在任意共同轴的实场下，旋转该轴到第一轴，$C^\epsilon_{ab,A}=B^\epsilon_{ab,A}\ge0$。两实分量记为 $X,Y$，有
$$
  2\operatorname{Cov}(X_a,X_b)=B^-_{ab}-B^+_{ab},\qquad
  2 E[Y_aY_b]=B^-_{ab}+B^+_{ab}.
$$
这是[同轴比较](../../ising-ii/signed.md)在两条正开迹上的分解，未要求纵场同号。

## 模方的两层正图

记
$$
    M_2=\int L^2d\gamma=E_{0,0}e^{\sum_x t_x s_x^1\cdot s_x^2}.
$$
右边两份为独立零场先验。以这项指数再归一给两层正图，记 $E_2$。同层边不变，逐点加一条强度 $t_x$ 的竖边。在此图中放
$$
       F^-_{ab}=z_a^1\overline{z_b^1},\qquad F^+_{ab}=z_a^1\overline{z_b^2}.
$$
两种插入在和角 $\alpha$ 上都是 $a-b$，在差角 $\delta$ 上是 $a+\epsilon b$。只把水平边的和角作[有向配对](../../ising-i/trace.md#构造)，竖边为 $t_x\cos(2\delta_x)$，没有和角腿。各边在差角也取方向，要求总荷平衡。得到正开迹测度 $\mathcal M^\epsilon_{ab}$，除以两层无插入配分，总质量 $E_2 F^\epsilon_{ab}$。沿和角开迹仍按上节的方式抽时间，$n_x$ 为该点竖边的两方向总重数。则
$$
  \boxed{\quad
    M_2^{-1}\int L(y)^2 B^\epsilon_{ab,A}(y)\,d\gamma(y)
       =\int_A \prod_x e^{-t_x T_x}(1-T_x)^{n_x}\,
                                            d\mathcal M^\epsilon_{ab}.
       \quad}                                                       \tag{3}
$$

确实，抽去和角开迹不改变任何竖边的系数，剩余差角标签为 $2P$，还原物理角是 $P,-P$。另一方面，在 (2) 的模方中两份剩余荷也是 $P,-P$，积分同一高斯所得额外因子为
$$
 \exp\!\left(-\sum_x t_x T_x+
              \sum_x t_x(1-T_x) s_x^1\cdot s_x^2\right).
$$
逐条竖边展开即得 (3)。这里须保留 $(1-T_x)^{n_x}$，因为积分高斯时两份剩余场都已衰减。若原事件对抽迹方向有要求，(1) 在和角上选出的方向在 (3) 作为差角方向记录。

因此对任一 $H\subset V$，令 $A=\{\sum_{x\in H}t_x T_x\ge u\}$，就有
$$
       \int L^2 |C^\epsilon_{ab,A}|\,d\gamma
                       \le e^{-u} M_2 E_2 F^\epsilon_{ab}.             \tag{4}
$$
对于真实数据律 $L\,d\gamma$，在 $L\ge r>0$ 部分要再付 $1/r$。全协方差满足 $|C^\epsilon_{ab}|\le1$，在 $L<r$ 上的一阶代价至多 $r$。单条限制 $C^\epsilon_{ab,A}$ 无此逐数据界，见[四层的磁窗界](power.md)。这里未把 $M_2$ 当作与观测体积无关的常数。
