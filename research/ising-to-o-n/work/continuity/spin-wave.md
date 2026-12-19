# 齐向纯态的红外涨落

取三维最近邻零场铁磁 XY 的全零角边界态 $\mu_\beta^+$，$0<\beta<\infty$。写 $X=\cos\theta,\ Y=\sin\theta,\ m=\langle X_0\rangle^+$，令
$$
 \Psi_R(f)=R^{-5/2}\sum_{x\in\mathbb Z^3} f(x/R)\,(X_x-m,Y_x).
$$
本页考察固定温度，不将外场与格距同时调节。

## 结论

有确定常数 $0\le A_L\le A_T<\infty$，使 $\Psi_R$ 沿全部 $R\to\infty$ 依律与联合矩收敛到两个独立高斯自由场，协方差分别为
$$
 \frac{A_L}{4\pi|x-y|},\qquad \frac{A_T}{4\pi|x-y|}.           \tag{1}
$$
允许系数为零。以[零动量刚度](onset.md)记 $\rho$，则
$$
 \boxed{\qquad \rho A_T\ge m^2 .\qquad}                     \tag{2}
$$
所以每个 $m>0$ 的温度都有全尺度非退化的横向高斯自由场。此时不把齐向态换成整体旋转混合，后者有一个随机常向量。这里未判定 $A_L$ 在有序区是否为零，也未将 (2) 提升为等号。当 $m=0$ 时两个系数相等，这一结论退回[零场的红外二分](../os/vector/infrared.md)，不排除按其它单位得到非高斯的临界场。

## 齐向态的协方差

设 $C_L(x)=\langle X_0 X_x\rangle^+-m^2$，$C_T(x)=\langle Y_0Y_x\rangle^+$。对称性使纵横交叉核为零，有
$$
 0\le C_L(x)\le C_T(x),\qquad
 C_T(x)\to0\quad(|x|\to\infty).
$$
第一项由 Ginibre，第二项由非负纵场下的[横向响应比较](../lee/partner.md#两次独立配对)，有限盒中把外层固定就只需非负场。最后用[齐向态的极端性](order.md#正边界的极端性与四单位电荷)。此外，对任意 $v\ge0$ 和 $|b|\le v$，以 $Y_v$ 等记相应线性和，按[实背景行列式界](../walsh/finite/pencil.md#对称行列式与收缩)，
$$
 \begin{aligned}
 \log\langle e^{s(X_b-\langle X_b\rangle)+tY_v}\rangle
      &\le\tfrac12(s^2+t^2)\,\operatorname{Var}(Y_v),\\
 |\kappa_l(\cos\theta\,X_b+\sin\theta\,Y_v)|
      &\le (l-1)!\operatorname{Var}(Y_v)
             \left[-\kappa_4(Y_v)/6\right]^{(l-2)/4},
             \qquad l\ge3.                                      \tag{3}
 \end{aligned}
$$
说明包含奇数阶的第二式。按所引有限稳定逼近，横向特征函数是 $\det(I+zD)$，第二行的随机变量的矩母函数为 $\det(I+zDU)$ 的极限，其中 $D$ 自伴且 $\|U\|\le1$。有 $\operatorname{Tr}D^2\to\operatorname{Var}Y_v,\ \operatorname{Tr}D^4\to-\kappa_4(Y_v)/6$。故 $\kappa_4(Y_v)\le0$，用
$$
 |\operatorname{Tr}(DU)^l|
 \le\|DU\|_{\rm HS}^2\|DU\|^{l-2}
 \le\operatorname{Tr}D^2\,(\operatorname{Tr}D^4)^{(l-2)/4}
$$
并取对数导数得到 (3)。各步先在有限正边界盒内，再对固定测试取自由度不断扩大的极限。

## 两种红外振幅

齐向态平移不变，对每张坐标整面、半整面和面对角面反射正。可直接对称穷竭。对斜面，取一列在该反射下不变的自由域并固定域外零角，跨面须过面内点，给定这些点即两侧独立。对 $\sigma=L,T$ 按[条件谱与离轴代表](../infrared/sharpness/extension.md#条件一维谱)和[窄锥夹逼](onset.md#零磁化时的红外分支)得到
$$
 F_\sigma(|p|_1)-C_\beta
 \le \widehat C_\sigma(p)\le F_\sigma(|p|_\infty)
 \le C_\beta |p|_\infty^{-2},\qquad 0<|p|_1\le\pi/2 .
$$
这里 $F_\sigma(t)$ 是对该协方差的密度从正八分区趋于 $(t,0,0)$ 的极限。$A_\sigma=\lim_{t\downarrow0}t^2 F_\sigma(t)$ 存在。所用输入是各点中心化、协方差趋零、有限方差、反射正性和立方对称性。若某个协方差恒零，直接令对应振幅为零。

对包含 $O(R)$ 边长盒的紧支撑尺度，因 $C_T$ 逐点非负，用一个大于盒指标的平滑窗和上式可知
$$
 R^{-5}\sum_{x,y\in Q_{\lceil cR\rceil}} C_T(x-y)\le C_{c,\beta}.
$$
因此 (3) 及拆分正负部分给两个分量在光滑窗上的一致次高斯控制。以[磁场紧性](../os/field.md#一致矩和强对偶选择)的块分解、Hilbert 空间选择和矩一致可积性取得强 Schwartz 对偶的联合极限。坐标和斜面反射正性逐窗传递。每个边缘的极限都满足 [Qiu 的空间旋转定理](https://arxiv.org/pdf/2612.26587v1#page=3) 的前提。因此按[窄锥取极限](../os/vector/infrared.md#一窄锥频率夹逼)的相同论证，任意极限的第 $\sigma$ 个协方差密度都是 $A_\sigma/|k|^2$。具体地，极限谱密度在 $A_\sigma/|k|_1^2$ 与 $A_\sigma/|k|_\infty^2$ 之间，旋转不变后从任意窄的轴锥趋近即可。以非负测试比较 $C_L,C_T$ 得 $A_L\le A_T$。

## 四阶与联合矩

对任意非负光滑紧支撑 $v$，横向极限的第四累积量非正。若 $A_T>0$，[反射四点检验](free.md)同时给出非负性，故第四累积量等于零。若 $A_T=0$ 则此式显然。对同一尺度的 $v,b$ 使用 (3)，得所有形如
$$
 \cos\theta\,\Psi_R^1(b)+\sin\theta\,\Psi_R^2(v),\qquad |b|\le v,
$$
的 $l\ge3$ 阶累积量在极限中消失。固定任意一对实测试 $b,g$，取一个非负紧支光滑 $w$，在两者支撑上大于 $|b|+|g|+1$。取 $\theta=\pi/4$，$v=g+u w$，$u\ge1$。所得每个累积量关于 $u$ 的多项式在一个区间为零，故在零亦为零。由极化和指数矩，极限为联合高斯，分量间协方差为零使它们独立。全部子列给出同一律，完成 (1)。

## Ward 混合项与刚度

以下设 $m>0$。采用[两流解耦](decouple.md)中的 $J_R$ 定标，但取齐向态。实流的二次型只涉及整体 $O(2)$ 不变量，故由[有序区比较](order.md)仍收敛到
$$
 \beta G(e_1)\langle u,v\rangle_2-\rho\langle u,\mathsf P_Tv\rangle_2,
 \qquad G(e_1)=\langle s_0\cdot s_{e_1}\rangle^+.
$$
同一证明也给联合极限的选择和反射正性。取任一联合极限 $(J,\Psi)$。记 $\mathsf P_L=I-\mathsf P_T$，$g_u=-\operatorname{div}u$，则 $\langle u,\mathsf P_L v\rangle_2=G(g_u,g_v)$。

对多项式 $P$，定义 $\partial_f P$ 为把 $\Psi^2$ 平移一个确定函数 $f$ 时的一阶导数。格点变分 $\delta\theta_x=R^{-1/2}f(x/R)$ 给出
$$
 \begin{aligned}
 \mathbb E[J(\nabla f)P]&=m\,\mathbb E[\partial_f P],\\
 \mathbb E[J(\nabla f)J(v)P]
 &=\beta G(e_1)\langle\nabla f,v\rangle_2\,\mathbb EP
      +m\,\mathbb E[J(v)\partial_f P].
 \end{aligned}                                                  \tag{4}
$$
这里 $P$ 为任意有限个磁窗的多项式。与[零磁化情形](decouple.md#联合极限与散度)的区别是改变横向磁窗出现 $R^{-3}\sum_x f(x/R)g(x/R)X_x\to m\int f g$。改变纵向磁窗时出现的同类 $Y$ 平均趋零。边上余弦的加权平均由齐向态混合性收敛，以上局部平均有界，故可在固定多项式中取极限。若 $A_T=0$，第一式取 $P=\Psi^2(f)$ 即矛盾。故 $A_T>0$。

令
$$
 B(u)=J(u)-\frac{m}{A_T}\Psi^2(g_u).
$$
高斯分部积分给 $\mathbb E[\Psi^2(-\Delta f)P]=A_T\,\mathbb E[\partial_f P]$，因此 $\mathbb E[B(\nabla f)P]=0$。这一混合分布在流槽的旋度在互异构形上为零，因为反射平方范数为零的无散流测试不变。用[磁点接触项的排除](decouple.md#排除磁点上的接触项)可知旋度全局为零。其在流槽属于 $L^2$，故
$$
 \mathbb E[B(u)P]=0 .
$$
于是对 $P$ 及 $\partial_fP$，期望中有一次流时均可用 $m\Psi^2(g_u)/A_T$ 代替。再代回 (4) 第二式，得
$$
 \mathbb E[B(\nabla f)B(v)P]
 =\left(\beta G(e_1)-\frac{m^2}{A_T}\right)
      \langle\nabla f,v\rangle_2\,\mathbb EP .
$$
故 $\operatorname{Cov}(B(u)B(v),P)$ 在两流槽都为无散。由于梯度场的旋度为零，反射零范数的输入也仍然有效。按[两流对角分类](decouple.md#两流对角上的分类)，该协方差必为常数倍横向投影核，常数由磁场聚簇消去。由高斯多项式稠密，
$$
 \boxed{\begin{aligned}
 \mathbb E[J(u)\mid\Psi]&=\frac{m}{A_T}\Psi^2(g_u),\\
 \mathbb E[B(u)B(v)\mid\Psi]&=
  (\beta G(e_1)-\rho)\langle u,v\rangle_2+
  \left(\rho-\frac{m^2}{A_T}\right)G(g_u,g_v).
 \end{aligned}}                                                 \tag{5}
$$
这里 $G(\cdot,\cdot)$ 始终是牛顿二次型，$G(e_1)$ 是格点最近邻值。

取正时间内紧支的 $u$ 和相应的空间向量反射 $\vartheta u$。反射正性给 $\mathbb E[B(\vartheta u)B(u)]\ge0$，接触项因支撑分离为零。可取 $u$ 只有一个切向分量，为非零非负光滑函数，使 $G(g_{\vartheta u},g_u)>0$。事实上对切向坐标变换到频率 $p$ 后，核为 $e^{-|p|(t+s)}/(2|p|)$，两次切向微分再乘 $p_i^2$，从零频附近即得正贡献。因此 $\rho\ge m^2/A_T$。这一步用反射而不直接用普通协方差正定性，后者保留 $\beta G(e_1)-\rho$ 的接触项。

若 (2) 取等，扣除可由磁场读取的梯度项后，余流二点只剩接触部分。反之严格不等时，(5) 会留下一个不能由两分量磁场读出的非零反射态。此处未排除这一可能。
