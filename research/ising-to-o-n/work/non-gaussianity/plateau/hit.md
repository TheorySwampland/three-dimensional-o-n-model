# 根闭迹碰到实心盒的布朗上界

**研究推导，待复核。** 采用三维最近邻、固定有限 $N\ge3$、[周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$、W 和[可积二荷纪录](../polar/moment.md#极限的乘积)的共同子列。设普通核为牛顿核 $G(x)=1/|x|$。普通二点单位为 $g_R=\langle z_0\bar z_{Re_1}\rangle$，二荷单位为 $b_R=\langle z_0^2\bar z_{Re_1}^2\rangle^{1/2}$，$m_R=R^3 b_R$。记 $\theta=N/2$。不要求 $b_R/g_R$ 有正下界，也不要求余核消失。

## 命中盒子的常数

$B$ 是有内部的闭直角盒，$B_R=RB\cap\mathbb Z^3$。沿用[实心盒预测](../steep/capacity.md#盒内的全部自旋)的 $H_B$ 和能量内积，记

$$
      h_B(y)=(H_B\delta_y,H_B\delta_y)_\nabla,\qquad y\notin B .
$$

这恰是 $G$ 与外域 Dirichlet 核之差在 $(y,y)$ 处的值。对 $y_R/R\to y\notin B$，令 $P_{y_R y_R}(B_R)$ 为[普通根闭迹](../../continuity/real-wick.md#反射图和二阶球谐)命中 $B_R$ 的概率，根在 $y_R$，总质量为一。则

$$
     \boxed{\quad
        \limsup_R\limsup_{\rm vol}
             \frac{P_{y_R y_R}(B_R)}{b_R}
                      \le \theta\alpha h_B(y) .
         \quad}                                                     \tag{1}
$$

格距上极限允许根在固定分离紧区内移动。上界使用二荷单位，大小正是势核 $\alpha G$、强度 $\theta$ 的参考布朗圈在根点的命中密度。

具体地，在[连续无色圈表](../coloring/limit.md)中，对支在 $B$ 外且有正间隙的非负连续紧支窗 $v$，

$$
   \boxed{\quad
     \mathbb E\sum_\gamma L_\gamma(v)\,
                           \mathbf1_{\{L_\gamma(B^\circ)>0\}}
              \le \theta\alpha\int v(y)h_B(y)\,dy .
            \quad}                                                  \tag{2}
$$

参考值可在根处切开布朗圈，取自由桥与外域杀死桥的差，抵消相同的对角奇性。实际 (2) 只给上界。

## 预测的方向

先在有限周期图给定盒上全部自旋。简记 $s=s_{y_R}$，$M_R=\mathbb E[s\mid s_{B_R}]$，选 $e_R=M_R/|M_R|$，在零处取任一固定单位向量。令 $U_R/N$ 为给定盒后不接任何场腿的单分量路径权。对正交于 $e_R$ 的每个单位向量 $u$，由[实向量协方差比较 (1)](../../continuity/real-wick.md#被标记的一条路)，

$$
    \mathbb E[(u\cdot s)^2\mid s_{B_R}]
       =\operatorname{Var}(u\cdot s\mid s_{B_R})\le U_R/N .
$$

给定盒后沿 $e_R^\perp$ 的标准正交基相加，再平均，$\mathbb E U_R$ 即避盒概率，因此

$$
   P_{y_R y_R}(B_R)
       \le\frac N{N-1}\mathbb E\left[
            e_R^{\mathsf T}(ss^{\mathsf T}-I/N)e_R\right].           \tag{3}
$$

这是[反射以前的比较 (5)](../../continuity/real-wick.md#反射图和二阶球谐)。本页保留**实际磁预测的方向**来算右侧。

令 $X_R=\sqrt{2/g_R}\,s$ 表点磁场单位，$X$ 为 $N$ 色极限磁场。按[盒预测 (1)](../steep/capacity.md#盒内的全部自旋)的点端结论，$\sqrt{2/g_R}\,M_R$ 可在二阶范数下由盒内部固定光滑线性磁窗逼近，极限是高斯预测向量 $m(y)$。各分量是独立的方差 $h_B(y)>0$ 的中心高斯量。于是 $e_R e_R^{\mathsf T}$ 也可在二阶范数下由这些磁窗的固定有界连续函数逼近，极限为 $e e^{\mathsf T}$，$e=m(y)/|m(y)|$。确实可先用 $xx^{\mathsf T}/(|x|^2+\delta)$，最后送 $\delta\downarrow0$。固定 $R$ 时盒内联合预测过热力学极限，可先处理连续截断再送格距，对零向量附近的代价用非退化的高斯极限控制。

## 二荷只在反射后平滑

对无迹实对称矩阵 $T$，置 $D_{T,R}(y_R)=s^{\mathsf T}Ts/b_R$。取一张坐标整面，严格隔开 $y$ 的小邻域与 $B$，并保持两侧固定正距。由反射 Cauchy，

$$
  \left\|\mathbb E[D_{T,R}(y_R)\mid s_{B_R}]\right\|_2\lesssim_T1 .
$$

还有

$$
  \lim_{\epsilon\downarrow0}\limsup_R
    \left\|\mathbb E[
        D_{T,R}(y_R)-D_{T,R}(\eta_{\epsilon,y})\mid s_{B_R}]
                                                    \right\|_2=0 ,   \tag{4}
$$

其中第二项是以 $y$ 为中心的固定光滑近似单位作窗，带 $R^{-3}$ 体积元。确实对差作反射平方，四项始终跨正距。用[分离张量二点](../tensor/apply.md#结论)在紧区的连续极限，四项送 $\epsilon\downarrow0$ 后相消。也可用[正间隙的二阶差分](../../continuity/prediction.md#结论)直接控制。所有范数均可先在固定 $R$ 取热力学上极限，反射选在同一侧内外支撑之间。

用第一项界先将 (3) 的方向投影换成盒内磁窗的连续逼近，再用 (4) 换掉点二荷。于是可用[独立剩余张量](../frequency/residual.md#等式)的共同极限。余张量中心化，与磁场独立，故对盒内磁窗测试不贡献。给定盒内高斯磁场后，盒外 $X$ 的无迹 Wick 平方的条件平均在 $y$ 附近是

$$
              \frac\alpha2
              \left(m m^{\mathsf T}-\frac{|m|^2}{N}I\right).
$$

因为各色的预测误差独立同协方差，作无迹投影时定心项和误差协方差一并消去。此处条件预测在盒外随位置二阶连续，可先在空间上平滑计算再取点值。由此 (3) 右侧除以 $b_R$ 的极限为

$$
          \frac N{N-1}\frac\alpha2
                \mathbb E\!\left[|m(y)|^2(1-1/N)\right]
                       =\theta\alpha h_B(y).
$$

这证明 (1)。若把方向过早换为张量条件均值的整个范数，则还会保留未知余张量的预测。

## 从开根回到真空表

由[根点的一枚时间](../insert/sample.md#真空圈的大小)，在有限图恰有

$$
  \mathbb E\sum_\gamma L_{\gamma,R}(v)\mathbf1_{\{\gamma\text{ 命中 }B_R\}}
            = \frac1{m_R}\sum_y v(y/R) P_{yy}(B_R).
$$

同点总时间为一固定了归一。由 (1) 及分离紧区上的一致上界，右侧上极限至多为 (2) 右侧。左侧先只读极限表的有限个圈编号。$L_\gamma(B^\circ)>0$ 是测度的开条件，故可用下半连续性，再单调增加编号即得 (2)。

## 反局部密度

沿用[局部二次估计](../nullcone/weight.md#单圈和异圈)中母窗在零点附近严格正的

$$
      F_{\gamma,r}(x)=(k_r*L_\gamma)(x),\qquad
      d\lambda_*=\mathbb P(d\omega)\sum_\gamma
               L_\gamma(K_*)\,\mathbf1_{K_*}(x)L_\gamma(dx)\delta_\gamma .
$$

对 $r\downarrow0$ 的每一份弱聚点 $F$，

$$
      \boxed{\qquad
                \int F^{-1}\,d\lambda_*\le C_{K_*,\eta}.
              \qquad}                                             \tag{5}
$$

以 $1/0=+\infty$ 解读。特别每份这样的弱极限都严格为正，尚未断言它取值一。

为证 (5)，先把 $\lambda_*$ 中的另一个点 $y$ 限在 $|y-x|\ge d$，得较小测度 $\lambda_*^d$，$d>0$ 固定。取 $r$ 充分小，以边长 $c r$ 的互不相交半开方盒 $A$ 分割 $K_*$，边界可任意分配。因母窗选择，$c$ 可取到使对 $x\in A$ 有

$$
            F_{\gamma,r}(x)\ge c' r^{-2}L_\gamma(A).
$$

取稍大的同心闭方盒 $B$，使 $A\subset B^\circ$。积分 $x$ 后，单盒对 $\int F_{\gamma,r}^{-1}d\lambda_*^d$ 的贡献至多为

$$
       C r^2\,\mathbb E\sum_\gamma
           L_\gamma\big(\{y\in K_*:|y-\operatorname{center}(A)|\ge d/2\}\big)
                        \mathbf1_{\{L_\gamma(B^\circ)>0\}} .
$$

在 (2) 右侧，若 $t=|y-\operatorname{center}(A)|\ge d/3$，则 $h_B(y)\le Cr/t^2$。确实投影范数平方是满足盒内数据 $G(\cdot-y)$ 的最小能量，取一个等于一于 $B$、支于两倍盒、梯度为 $O(1/r)$ 的截断乘这份数据即得。用连续包络后积分 $y$，$t^{-2}$ 在三维局部可积，单盒费用为 $C_{K_*,\eta}r^3$，常数与 $d$ 无关。相加即得一致界。由于 $d\lambda_*^d/d\lambda_*\le1$，弱收敛可传到 $\lambda_*^d$。非负函数上倒数积分是凸的弱下半连续泛函，可先用强收敛子列及 Fatou 得范数下半连续。遂有 $\int F^{-1}d\lambda_*^d\le C_{K_*,\eta}$。按[二次测度](../coloring/limit.md#无色表与独立染色)，同圈取两点在对角没有质量。送 $d\downarrow0$ 即得 (5)。
