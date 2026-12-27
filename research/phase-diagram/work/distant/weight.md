# 在一张条件角图上允许任意平方和权的二荷指数矩

研究推导，待复核。继续用[不同最近距离](nearest.md)和[端点集](core.md)的记号。记 $I$ 为边长 $s$ 的格胞，$n=s^3$。对任意小的固定 $\gamma>0$，在好表上有
$$
 \boxed{\qquad
       \left\langle\exp\left\{\sum_{y\in I}v_y\Re P_y^2\right\}\right\rangle_{a,h}
                 \le 2,\qquad
       \sum v_y^2\le \frac{s^{-2\gamma}}{n b_s^2},
                   \quad\operatorname{supp}v\subset D'\cap I .
       \qquad}                                                       \tag{1}
$$
可把 $P_y$ 换成单位角，也允许复系数下对期望取模。在给定好表后才指定 $v$，同一结论适用于所有选择。好表所用的次幂精度和 $D,D'$ 的定义可预先根据 $\gamma$ 选择。原[二荷指数矩](../../../ising-to-o-n/work/xy-cft/pulse/tilt.md#加一枚补奇偶的标签)只使用均匀逐点上盖。这里让端点的最大计价距离也随位置和 $|v|$ 改变。

## 位置权

取 $p<\rho<3/2$。把 $s^\gamma b_s |v_y|$ 记作 $\mu_y$，则 $\sum\mu_y\le1,\ n\sum\mu_y^2\le1$。在 $I$ 的固定倍放大 $I_*$ 上取
$$
          k(x,y)=\left(\frac{s}{s\wedge(1\vee|x-y|_\infty)}\right)^\rho .
$$
有一张 $H\ge1$，满足
$$
 \begin{gathered}
    \sum_{I_*}H_x^2\le C n,\qquad
            \sum_y\mu_y H_y\le C,\quad
        \sum_y\mu_y[k(x,y)^2+ k(x,y) H_y]\le C H_x,\\
              \operatorname{Av}_{x+Q_l}H\le C H_x\quad(l\ge0).
 \end{gathered}                                                       \tag{2}
$$
末式在 $I_*$ 之外将 $H$ 延零。事实上 $H^0_x=1+\sum\mu_y k(x,y)^2$ 的二范数至多 $C\sqrt n$，由离散 Young 卷积，平方核行和至多 $C n$。算子
$$
                  \mathcal L f(x)=
                  \mathcal M f(x)+\sum_y k(x,y)\mu_y |f_y|
$$
在二范数上一致有界，$\mathcal M$ 为格点立方极大函数。后一项用 $\|\mu f\|_1\le n^{-1/2}\|f\|_2$ 及 $\|k(x,\cdot)\|_2\le C\sqrt n$。极大函数的二范数界可由贪心选不交盒、三倍覆盖给弱一阶，再在水平 $t$ 去掉 $|f|\le t/2$ 的部分，按 $2t\,dt$ 积分得到。取 $C_1>2\|\mathcal L\|$，令 $H=\sum_{j\ge0} C_1^{-j}\mathcal L^j H^0$。次可加性即给 (2)。

## 给一枚新双荷付费

一张表 $B$ 中各个中心为一根普通腿或同点同号双腿。对每个位置 $x$ 定义
$$
          R_x=\max(1,s H_x^{-1/\rho}),\qquad
          t_x=\min(R_x,\text{至其它中心的距离})\vee1 .
$$
无其它中心时取 $R_x$。取整只损固定常数。以 $\mathcal W(B)$ 表各普通腿付 $a_{t_x}$、双荷付 $\widetilde b_{t_x}=b_s(s/t_x)^\rho$ 后的乘积。$B=\varnothing$ 付一。$b_t\le C\widetilde b_t$，且 $a_t/a_r\le C(r/t)^\rho$ 对 $1\le t\le r\le s$ 成立。给每个固定数目的旧标签，
$$
          \sum_y (\mu_y/b_s)\mathcal W(B\cup\{2y\})
                         \le C_B\mathcal W(B).                      \tag{3}
$$
这里 $C_B$ 只读标签总数。选择离 $y$ 最近的旧中心 $x$，其它旧中心的计价距离至多缩短一半。新双荷的价格至多 $b_s(H_y+k(x,y))$ 乘常数。旧 $x$ 的涨价因子至多
$$
          C\max(1,k(x,y)/H_x).
$$
若 $R_x=1$，涨价因子直接为一。展开相乘，按 (2) 求和即得。空表只用 $\sum\mu_y H_y$。这也是同时需要 $k^2$ 及 $kH$ 两项的原因。

## 连续估计中的辅助标签

先在有限角图上取
$$
  M=\sum_y(\mu_y/b_s)\cos(2\theta_y),\qquad
  F(t)=\langle e^{tM}\rangle,\qquad C_t(B)=\langle e^{\mathrm iB\cdot\theta+tM}\rangle/F(t).
$$
表中普通腿限于 $D\cap I_*$，双荷限于 $D'\cap I$。为处理奇数标签，加[共同的补奇偶标签](../../../ising-to-o-n/work/xy-cft/pulse/tilt.md#加一枚补奇偶的标签)，计价一，计入普通标签数。它与上一页给场接线的角点用途不同，仅用于换表。给定任意充分小的 $\eta>0$，取连续估计
$$
          F(t)\le 2,\qquad C_t(B)\le s^\eta \mathcal W(B)
             \quad(\text{双荷至多两枚，普通腿至多两枚}).             \tag{4}
$$
起始时第二项可以把右侧改为 $s^{\eta/2}\mathcal W(B)$，由[固定表最近距离 (1)](nearest.md)。有限图可先取得足够大以包含全部测试，或对初值改用相同条件图的全格上盖，偶极下界放宽固定常数。固定 $s$ 下所有相关格点集合有限。

只要 (4) 成立，在至多三个双荷及两普通腿的表上就有
$$
                       C_t(B)\le s^{C_2\eta}\mathcal W(B) .         \tag{5}
$$
说明[三端退到两端](../../../ising-to-o-n/work/non-gaussianity/radiallaw/charge.md#从三端退到两端)中的各项。换表不等式仍在单位角上使用，$e^{tM}$ 只加非负纵向平方项，故[补奇偶后的换表](../../../ising-to-o-n/work/xy-cft/pulse/tilt.md)有效。按原文在每个长双荷点 $x$ 旁放一枚辅助点 $z$。选 $l_x=s^{-C_3\eta}t_x$ 量级，$C_3$ 是预先充分大的固定数。若 $l_x<4s^{\epsilon_0}$，$0<\epsilon_0\ll\eta$，按有界读数的普通腿处理，费用损失至多 $s^{O(C_3\eta)}$。确实 $a_t,b_t$ 在短距处至少为 $c t^{-3/2}$。在其它中心取 $z\in D$，距离在 $[l_x,2l_x]$，使 $H_z\le C H_x$。由 (2) 最后一式及 $D$ 的密度可选，$I_*$ 固定取例如十倍盒。故 $R_z\gtrsim R_x$。

在每处用 $A_x=g_{\lfloor l_x\rfloor}$。辅助偶极的未倾斜值至少为 $s^{-o(1)} A_x$，用[端点集 (1)](core.md)。跨中心普通配对在 (4) 中至多付 $C s^\eta a_{t_x}a_{t_y}$，每个 $A_x\gtrsim s^{C_3\eta}a_{t_x}^2$。成批偶极的未倾斜下界由[完整偶极](../../../ising-to-o-n/work/non-gaussianity/radiallaw/charge.md#辅助偶极的选择)的归纳取得，原表角图还可直接用[指定腿交换](../../../ising-to-o-n/work/large-charge/dipole.md#输入和交换)。在有纵场时普通标签也可各接到场，仍至多付 $C s^{o(1)}a_s$；或用 $C_t$ 配空表及补奇偶后的换表式，只产生两两配对。正倾斜未归一值只增，分母 $F(t)\le2$。故每份完整偶极分母至少为 $s^{-O(\eta)}\prod A_x$。

对带辅助腿的双荷，双荷及辅助腿在输出表的计价距离均至少为 $c l_x$，允许付 $C\widetilde b_{l_x}\sqrt{A_x}$。没有辅助腿的双荷付 $\widetilde b_{t_x}$。完整偶极拆成两枚孤腿时不增价至多损 $s^{O(\eta)}$，因
$$
         a_{t_x}^2\le C A_x,\qquad
  \widetilde b_{l_x}a_{t_x}/\sqrt{A_x}
                  \le C s^{C_3\rho\eta}\widetilde b_{t_x}.
$$
若其它表中还有孤立的辅助点，其 $R_z\gtrsim R_x$ 正是为能付 $C a_{t_x}$。普通原标签自身的计价半径在其它中心引入辅助点时至多缩小固定倍。这样原文递推中两表的所有交换均可照用，包括转移补奇偶端时只付一。各输出实际读到的双荷中心仍在原来的位置，未要求辅助点属于 $D'$。有限步时代价损失合计为 $s^{C_2\eta}$，$C_2$ 可以固定，不依赖 $\eta$。这给出 (5)。

最后按 (3) 得 $|(\log F)'|,\,|C_t'(B)|/\mathcal W(B)\le s^{C_4\eta}$ 于 (4) 中各表。选 $\eta$ 使 $C_4\eta<\gamma/2$。对固定 $s,v$ 按首次越界，(4) 保持至 $s^{-\gamma}$。这个区间的下界不依赖所选 $\mu$，故对每张合格表，任意权同时适用。正系数逐项比较、$r_y\le1$ 及吸收常数给出 (1)。

若 $\gamma$ 再放大一倍，正负实指数的期望都在 $1+O(s^{-\gamma/2})$ 内。由 Taylor 系数取绝对值比较和 (1)，这个结论对所有按点减弱的半径、边及场同时成立，分母始终取各自未倾斜的角配分。
