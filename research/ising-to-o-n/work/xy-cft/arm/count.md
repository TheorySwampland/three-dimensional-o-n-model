# 被切开迹的计数律与单纯形总份额

**研究推导，待复核。** 使用[双流按份额切段](segment.md)的有限图记号。把层间边的相位速度全部取零，可以识别被切开迹数的整个母函数。另给出未改权时全部开迹的单侧指数矩，容许同一条迹反复经过许多测试点。

## 两个角度试验

取两组标签 $u,v$，两份物理层记为 $1,2$。在[改权及标记律](segment.md#切段的概率律)中记

* $L$ 是有过至少一枚标记的开迹数，包含两端属于同一标签的开迹。
* $C$ 是无标记且两端分属 $u,v$ 的开迹数。

在加了强度 $\lambda_i\ge0$ 的层间边的普通双层 XY 图上，定义两个相对角曲率。$T_{\rm lay}$ 对应 $\{u_1,v_1\}$ 与 $\{u_2,v_2\}$ 两组，$T_{\rm diag}$ 对应 $\{u_1,v_2\}$ 与 $\{u_2,v_1\}$ 两组。记 $F_{\rm lay}(c),F_{\rm diag}(c)$ 为各自相对角余弦为 $c$ 的配分。则
$$
 \boxed{\begin{aligned}
   \mathbb E_\lambda z^L
       &= F_{\rm lay}(2z-1)/F_{\rm lay}(1),\\
   \mathbb E_\lambda z^C\left(\frac{1+z}{2}\right)^L
       &=F_{\rm diag}(z)/F_{\rm diag}(1).
 \end{aligned}}                                                     \tag{1}
$$
确实在[切段公式 (2)](segment.md#切段的概率律)中先取 $b_u=b_v=1$，再取 $b_u=1,b_v=-1$，位置速度都为零。每条有标开迹的首末两段各给 $\cos t$，中间段及闭圈为一。无标贯穿在第二次试验给 $\cos(2t)$。用 $\cos^2t=(1+\cos(2t))/2$ 即得。用有限图边重数的指数矩可延拓至复平面。

令 $B$ 条件于 $C,L$ 是 $L$ 个独立公平 Bernoulli 的和，置 $D=C+B$。由[相对角乘积分解](../../lee/phase/angle.md#相对转角的零点)，$L,D$ 的边缘律分别是独立 Bernoulli 之和的极限，$D$ 的各参数还可取不超过 $1/2$。具体是在每个有限截断对 $L$ 取参数 $2p_j$，对 $D$ 取相应角试验的 $p_j$，极限可以含 Poisson 部分。得到
$$
 \begin{aligned}
   \mathbb E_\lambda L &=2T_{\rm lay},&
   \operatorname{Var}_\lambda L&\le 2T_{\rm lay},\\
   \mathbb E_\lambda D &=T_{\rm diag},&
   \operatorname{Var}_\lambda D&\le T_{\rm diag},\\
   \mathbb E_\lambda C &=T_{\rm diag}-T_{\rm lay}
          =2u^{\mathsf T}K^-_\lambda v,&
   \operatorname{Var}_\lambda C&\le 2T_{\rm diag}+T_{\rm lay}.
 \end{aligned}                                                       \tag{2}
$$
末式由 $\operatorname{Var}(C+L/2)\le\operatorname{Var}D$。两份截断只分别给出边缘律，不主张 $C,L$ 独立。同样对任一 $r>0$，
$$
 \Pr_\lambda(|C-\mathbb E_\lambda C|>r)
           \le4\exp\!\left[-\frac{c r^2}{T_{\rm diag}+r}\right] .    \tag{3}
$$
对 $C+L/2$ 用给定 $C,L$ 的 Jensen 把中心化指数矩放大到 $D$，再对它与 $L/2$ 各用阈值 $r/2$。独立 Bernoulli 和的中心化指数矩至多为 $\exp[\mu(e^t-1-t)]$，$\mu$ 为均值，截断极限保留此式，且 $T_{\rm lay}\le T_{\rm diag}$。

原图无层间边时的单层端角曲率记为 $T=u^{\mathsf T} K_h v$。由相位单调性 $T_{\rm diag}\ge 2T$。在[小盒强度](../charge/difference.md#小盒内真实的双层磁化)所用的大纪录，$\lambda_i\le c_2/\mathcal X_r$ 只放于中段，$r\asymp R T^{-\eta}$，$3\eta<1-2\theta$。沿增加层间边用[带标签普通边上导数](../../large-charge/mark.md#有限图的一步估计)，两组标签按物理层分组时有
$$
        T_{\rm lay}\le 2\sum_i\lambda_i m_i(\lambda)^2
             \le C T^{3\eta+2\theta}=o(T).
$$
其中 $m_i(\lambda)$ 是任一层的纵磁化，单独留一层的场时该磁化只降。因而改权律下 $C\ge T$ 及 $L\le\epsilon T$ 对每个固定 $\epsilon>0$ 同时成立，例外概率至多为 $C_\epsilon e^{-c_\epsilon T}$。对 $C$ 用 (3) 和 $\mathbb E C=T_{\rm diag}-o(T)$ 即可。

## 未改权的指数矩

回到单层的 $m,K_h$，令 $G$ 是撤场后的单分量二点。$\mathbb E$ 表示没有层间耦合的双流，$R_i=\sum_{\gamma\ {\rm 开}}R_{\gamma,i}$ 为所有开迹合计的份额。记 $A=\operatorname{diag}(\sqrt{\lambda_i})$，$H=A G A$，$b=A m$。若 $\|H\|_{\rm op}<1$，有
$$
 \boxed{\quad
 \log\mathbb E\exp\!\left[\sum_i\lambda_i(R_i-m_i^2)\right]
      \le -\log\det(I-H^2)+b^{\mathsf T}H(I-H)^{-1}b .
 \quad}                                                             \tag{4}
$$
事实上[改权因子 (1)](segment.md#切段的概率律)在每张表上至少为 $\exp(\sum_i\lambda_i R_i)$，其期望是两份独立自旋的 $\mathbb E\exp(\sum_i\lambda_i s_i\cdot s_i')$。按[双边指数](vacuum.md#双边指数)的实色配对上界，可将两份自旋都换成独立的高斯向量，第一坐标均值 $m$，第二坐标均值零，每个坐标协方差 $G$。积分给出 $\det(I-H^2)^{-1}\exp[b^{\mathsf T}(I-H)^{-1}b]$。减去 $\|b\|_2^2=\sum_i\lambda_i m_i^2$ 即得。由[开迹份额均值](../amplitude/share.md#不同开迹和两种重叠)，左侧已在原均值处中心化。

一个应用是稀疏窗列。在三维 $\beta_\chi$ 自由 XY 假设[非零全格距极限](../normalization.md)，$\mathcal X_s=s^3a_s^2$，$1/2<\Delta<3/4$。任意 $n$ 枚边长 $s$ 的体窗 $Q_j$，中心两两满足 $|x_i-x_j|_\infty\ge s|i-j|$，窗上 $m_i\le C a_s$。令 $W_i=\mathcal X_s^{-1}\sum_j\mathbf1_{i\in Q_j}$。则
$$
 \log\mathbb E e^{t\sum_iW_i(R_i-m_i^2)}\le C n t^2
                         \qquad(0\le t\le c).                       \tag{5}
$$
取 $A^2=\operatorname{diag}(W_i)$ 时，$H$ 的算子范数一致有界，由行和及 $2\Delta>1$。平方迹至多 $Cn$，因为同窗和相邻窗用 $4\Delta<3$，相距 $k$ 档的两窗用 $C k^{-4\Delta+\epsilon}$。另有 $\|b\|^2\le C n$。在 (4) 代入 $tW$ 即得 (5)，上尾阈值 $u$ 的代价为 $\exp[-c\min(u^2/n,u)]$。因此也可同时控制任一预先规定的至多 $e^{C_0 n}$ 条候选窗列，总量阈值取足够大的 $C_1 n$ 即可。此处仍是全部开迹的总份额，没有据此逐条给出下尾。
