# 横向簇翻转与不限制支撑的报告

取[正场横向矩](transverse.md)的有限图和纵场 $h\ge0$，$K_h(i,j)=\mathbb E_h Y_iY_j$。给定 $u\ge0$，置 $F=\sum_i u_i Y_i$，$b_i=(K_hu)_i$。下文允许读到整图的任意联合函数。以下为研究推导，待复核。

## 确定的逐点振荡

对每个旋转 $\alpha$，在坐标轴也同时转过 $\alpha$ 后写 $X_i,Y_i$。若一个读数 $g$ 满足，任意自旋表中同时翻转横向坐标的点集 $A$ 时，
$$
             |g(s)-g(s^A)|\le 2\sum_{i\in A} v_i|Y_i|,\quad v_i\ge0,
                                                                    \tag{1}
$$
就有
$$
   |\mathbb E_h[F g]|\le \sum_i b_i v_i,\qquad
   \mathbb E_h e^{\,t(g-\bar g)}
                          \le \mathbb E_h e^{t\sum_i v_iY_i},
                    \quad t\in\mathbb R .                          \tag{2}
$$
这里按当前坐标把场取在第一轴，$\bar g$ 为给定全部 $X_i$ 及第二色 FK 开边后 $g$ 的均值。特别若反射全部第二色后 $g$ 变号，可取 $\bar g=0$。若 $g$ 对每个自旋的弦长有逐坐标 Lipschitz 常数 $v_i$，则 (1) 对所有坐标角成立。

事实上，给定上述资料后[各个第二色簇](../arm/cluster.md)有独立公平号。置 $U_C=\sum_{i\in C}u_i|Y_i|$，$L_C=\sum_{i\in C}v_i|Y_i|$。逐簇翻号，条件下 $F$ 与 $g$ 的配对至多 $\sum_C U_C L_C$，平均后给首式。按固定次序读取这些符号，$g$ 的条件均值鞅在每一步跳动为两个相反数，模至多 $L_C$。条件指数矩至多 $\cosh(tL_C)$，故总费用至多 $\prod_C\cosh(t L_C)$。它正是右端磁窗在同一资料下的条件指数矩。

## 不要求局部的自适应通道

令 $P_\alpha$ 为场 $h$ 整体转角 $\alpha$ 的真实律。依历史和独立随机数读任意多步
$$
                        Z_k=g_k(s)+\xi_k ,
$$
$\xi_k$ 为新标准高斯。给出确定数 $v_i$，要求沿每条历史，$g_k$ 在第 $i$ 个自旋的逐坐标 Lipschitz 常数 $v_{ki}$ 满足
$$
                      \sum_k v_{ki}^2\le v_i^2 .
$$
函数可以将全部输入位置耦合。记 $\mathcal Z$ 为全部输出和策略随机数。则
$$
 \boxed{\qquad
   \|\mathcal L_\alpha(\mathcal Z)-\mathcal L_0(\mathcal Z)\|_{\rm TV}
           \le |\alpha|\sum_i m_i v_i ,
   \qquad m_i=\mathbb E_h X_i .
 \qquad}                                                           \tag{3}
$$
更一般地，对任一事件 $B$，有
$$
                |\mathbb E_h[F\mathbf1_{\mathcal Z\in B}]|
                          \le \sum_i b_i v_i .                     \tag{4}
$$
证法与 (2) 相同。固定 $s,s^A$，沿第一种输入的真实历史，两次高斯均值差的平方和至多 $4(\sum_{i\in A} v_i |Y_i|)^2$，由 $\ell^2$ 三角不等式即得。因此相对熵至多为此量之半，Pinsker 给事件概率差至多 $\sum_{i\in A}v_i |Y_i|$。取 $g(s)=P(\mathcal Z\in B\mid s)$ 代 (2)，得 (4)。若 $u=h$，Ward 等式给 $b=m$。在每个角都用实际坐标，(4) 控制事件概率对角的一阶导数，积分即得 (3)。

由此在[无界纪录](../charge/soft.md)反设下，若 $v_i$ 只在中段或中面 $D$ 非零，且
$$
                   \sum_i v_i^2\le L/(|D|a_R^2),
$$
就有 $|\alpha|\le A/\sqrt T$ 时 (3) 右端至多 $C A\sqrt L\, T^{-\delta/2}$。只用真中面时，(4) 直接给[中面得分](angle.md)的一阶预测矩上界 $C\sqrt L\,T^{-\delta/2}$。因此只要 $L=o(T^\delta)$，归一化得分不可见，且有[整条似然的条件独立](orbit.md#三高斯报告不能检出这一模式)。这容许非局部函数，但逐点预算在策略启动前就须给定。[局部读数](adaptive.md)则允许预算随历史在不同位置之间重新分配。

## 有界单点差

若只要求同一坐标改为任何其它值时 $|g(s)-g(\tilde s)|\le 2v_i$，仍有
$$
                 |\mathbb E_h[Fg]|\le C\sum_i b_i v_i              \tag{5}
$$
只需 $u$ 在所读点上为零，且加权度及 $h$ 一致有界。取横向符号的 FK 簇，先按 $\sum_{i\in C}v_i$ 代替 $L_C$。平均后第 $i$ 个系数为
$\sum_{x\ne i}u_x\mathbb E_h[|Y_x|\mathbf1_{\{x\leftrightarrow i\}}]$。它等于 $\sum_{x\ne i}u_x\mathbb E_h[Y_x\operatorname{sign}Y_i]$。在给定 $i$ 外的两色绝对值后，对 $z=|Y_i|$ 的密度与单点先验之比一致有界。也可直接用[外端协方差 (5)](transverse.md#单枚外端的后果)，取 $r=0$、$f_i=\operatorname{sign}Y_i$，该系数至多 $C b_i$。这证明 (5)。对任意给定坐标角，(5) 都可用于同一张逐点差表。因而 (3)、(4) 在各步仅有逐点振荡 $2v_{ki}$ 时也成立至常数，允许任意不连续的全局函数。
