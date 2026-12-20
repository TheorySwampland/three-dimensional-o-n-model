# 固定中性荷的单侧体积涨落界

在任意维数最近邻零场 XY 铁磁中取自由极限，记 $C_p=\cos(p\cdot\theta)$，$p$ 为固定有限支撑整数荷，坐标和为零。本文用[局部中性荷的增强比较](../infrared/neutral.md)推到有限正扰动，并沿一列有界的局部增强强度迭代。得到的是上尾，不假设带负号的多体相互作用仍有铁磁性。

## 结论

在几乎每个 $\beta>0$ 上，对任意这样的 $p$，有限点集 $I$ 和 $0\le w_x\le1$，有
$$
 \boxed{\qquad
 \log\mu_\beta\exp\left[t\sum_{x\in I}
      w_x(\tau_x C_p-\mu_\beta C_p)\right]\le C_{\beta,p}t^2 |I|,
 \qquad t\ge0 .
 \qquad}                                                            \tag{1}
$$
同一个满测集同时用于全部 $p$。例如 $\mu_\beta$ 下各固定阶的正部矩在体积平方根定标下有界。由 Hölder，也可把单一模板换成固定多个中性荷余弦的非负线性组合。以下是研究推导，尚待复核。

## 两个增强参数

固定实现 $p$ 的近邻有向差，共 $\ell\ge1$ 步，底边集记为 $E$。记 $D_x=\sum_{e\in x+E}C_e$，$F_x=\tau_x C_p$。固定紧温区 $[a,b]\subset(0,\infty)$。除普通键 $\beta$ 外允许在指数中加入任意有限组非负系数的整数荷余弦。给定这样的有限图底律，以 $\operatorname{Cov}$ 记协方差。对 $1\le A\le2$，$0<d\le1$ 且 $A+d\le2$，有
$$
 \begin{aligned}
 0\le\operatorname{Cov}(e^{A D_x},F_y)
 &\le C d^{-m}\left[
    \sum_{f\in y+E}\operatorname{Cov}(e^{(A+d)D_x},C_f)
   +\sum_{e\in x+E}\operatorname{Cov}(e^{(A+d)D_y},C_e)\right]            \tag{2}
 \end{aligned}
$$
当 $x+E,y+E$ 不相交时成立，可取 $m=\ell+1$。这里 $y+E$ 指对应的边集，常数不依赖额外余弦耦合。

先取 $\rho=c_0 d$，$u=c_1 d$，$c_0,c_1$ 依 $a,b$ 充分小，使 $0<\rho<1/2$，且
$$
 \beta+A\le(\beta+A+d/2)^{1-\rho}\beta^\rho,\qquad
 \beta+u\le\beta^{1-\rho}(\beta+A+d/2)^\rho .
$$
这是因为对数坐标下第一项的余量至少为 $c d$，第二项的可取增量至少为 $c'\rho$。正的余弦展开与 Ginibre 给
$$
 \operatorname{Cov}(e^{A D_x},F_y)
 \le C u^{-\ell}\operatorname{Cov}(e^{A D_x},e^{u D_y}).
$$
这里所有额外余弦相互作用也适用 Ginibre，双角展开对每个整数荷仍给同一实积分的平方。

令 $H_{ef}(s,t)$ 是底律再加 $sD_x+tD_y$ 后的键协方差。和[双端增强移到单端](../infrared/neutral.md#双端增强移到单端)一样，$H_{ef}$ 乘对应配分函数平方后有非负幂级数。现在按上面的两项不等式作逐系数 Hölder，底律的额外耦合始终固定。对矩形 $0\le s\le A,0\le t\le u$，
$$
 H_{ef}(s,t)
 \le C H_{ef}(A+d/2,0)^{1-\rho} H_{ef}(0,A+d/2)^\rho .
$$
配分比在整个矩形及两增强点上一致有界，因为只改动有界多条边。把第一增强点往上再积 $d/2$，用未归一化级数的单调性，得
$$
 H_{ef}(A+d/2,0)\le C d^{-1}\operatorname{Cov}(e^{(A+d) D_x},C_f)
$$
对 $e\in x+E$ 成立，另一点同理。最后对矩形积分 $H_{ef}(s,t)$ 并对两组边求和，即为对数配分的混合差。指数恢复协方差只付一个固定常数。用加权几何平均至多为两项之和，便得 (2)。

## 迭代时为下一步保留余量

设 $I$ 非空。用 $\mathbb E_{\beta,t}$ 表示在自由极限上加有限正项 $t\sum_{x\in I}w_x F_x$ 后的读数。置
$$
 U_A(\beta,t)=\frac1{|I|}\sum_{x\in I}\mathbb E_{\beta,t} e^{A D_x},
 \qquad g_A(\beta)=U_A(\beta,0)=\mu_\beta e^{A D_0}.
$$
对两个变量均不减。对区间 $[\gamma,\gamma+w]\subset[a,b]$ 和 $t\ge0$，
$$
 \int_\gamma^{\gamma+w}
   [U_A(s,t)-g_A(s)]\,ds
 \le C d^{-m} t
     [w+U_{A+d}(\gamma+w,t)-g_{A+d}(\gamma)] .                         \tag{3}
$$
先在有限盒中对 $t$ 微分。$x+E$ 与 $y+E$ 有交的配对至多 $C|I|$ 个，协方差有界。其余用 (2)，右侧两类和均不超过 $C|I|\partial_s U_{A+d}(s,t)$，因每条普通键被各平移集覆盖有界次，且所有项非负。对 $s$ 再对场参数从零到 $t$ 积分，按单调性放大右端。有限更改可直接取自由极限，得到 (3)，不需要先在无穷系统对 $\beta$ 微分。

取 $\beta\in(a,b)$ 为 $g_2$ 导数有限的点。对所有 $A\in[1,2]$，$g_2-g_A$ 也不减，因 $e^{2D_0}-e^{A D_0}$ 的余弦系数非负。因此对 $\beta\le s\le b$，
$$
 0\le g_A(s)-g_A(\beta)\le C_\beta (s-\beta).
$$
置 $A_j=2-1/(j+1)$，$d_j=A_{j+1}-A_j$，并取
$$
 w_j=2C d_j^{-m} t,\qquad s_0=\beta,\quad s_{j+1}=s_j+w_j .
$$
$C$ 至少为 (3) 的常数和一。写 $B_j=U_{A_j}(s_j,t)-g_{A_j}(\beta)$。只要 $s_{j+1}\le b$，由 (3) 和单调性，
$$
 B_j\le C_\beta(s_{j+1}-\beta)+\tfrac12(w_j+B_{j+1}).
$$
事实上 (3) 左侧至少为 $w_j [U_{A_j}(s_j,t)-g_{A_j}(s_{j+1})]$。因 $w_j\le C' t (j+2)^{2m}$，取 $J=\lceil\log_2(1/t)\rceil$，充分小 $t>0$ 时 $s_J\le b$。迭代并用 $B_J$ 有界，
$$
 0\le U_1(\beta,t)-g_1(\beta)
 \le C'_\beta t\sum_{j\ge0}2^{-j}(j+2)^{2m+1}+O(2^{-J})
 \le C''_\beta t .                                                    \tag{4}
$$
常数与 $I$ 和权重无关。

## 还原余弦

对 $t\ge0$，$e^{D_x}$ 的展开含有固定正系数的 $F_x$，且各项的期望相对 $t=0$ 都增加。故由 (4)，
$$
 \frac1{|I|}\sum_x w_x(\mathbb E_{\beta,t} F_x-\mu_\beta F_x)
 \le C[U_1(\beta,t)-g_1(\beta)]\le C_\beta t
$$
对充分小 $t$ 成立。积分即得 (1)，其余 $t$ 用有界性。对可数个模板及紧温区取交，给出共同满测集。证明使用了 $t\ge0$，未推出同一模板下尾的体积平方根估计。

## 带对数因子的双侧界

对同一模板，仍取 $\ell$ 为实现长度。令
$$
 S=\sum_{x\in I}w_x F_x,\qquad
 L(t)=\frac{\log(1/t)}{\log\log(1/t)}\quad(0<t<e^{-e}).
$$
在上述满测集上，充分小 $t>0$ 时有
$$
 \boxed{\qquad
 \log\mu_\beta e^{t S}+\log\mu_\beta e^{-t S}
       \le C_{\beta,p}|I| t^2 L(t)^{\ell-1}.
 \qquad}                                                             \tag{5}
$$
因此对任意有限 $k\ge1$，
$$
 \|S-\mu_\beta S\|_k
 \le C_{\beta,p,k}\sqrt{|I|}\left(
   \frac{\log(3+|I|)}{\log\log(10+|I|)}\right)^{(\ell-1)/2} .              \tag{6}
$$
常数调整后 (6) 允许 $|w_x|\le1$，只需分正负两组。这里用两份配分函数之积保持展开的非负性，不对负扰动单独使用铁磁单调性。

先在有限盒中取 $w_x\ge0$，定义
$$
 P_\pm(s,u)=\log\langle e^{\pm u S}\rangle_s,\qquad
 Q=P_++P_-,\qquad H=P_+-P_- .
$$
$s$ 为共同逆温度，$u\ge0$。设 $A_v$ 为带两种扰动时 $C_v$ 的期望差，大场的符号取正。对任何整数荷 $v$，$A_v\ge0$，且乘两份配分后有关于普通耦合的非负幂级数。事实上两物理角取 $\alpha-\delta,\alpha+\delta$，则新增指数为 $2u\sum_x w_x\sin(p_x\cdot\alpha)\sin(p_x\cdot\delta)$，插入差为 $2\sin(v\cdot\alpha)\sin(v\cdot\delta)$。展开普通边及这些新增项，得到同一实积分的平方。

于是[一组键的场增量比较 (1)](support.md#有限图局部增强)的完整证明仍对 $A_v$ 成立。其中提取谐波时用刚才的 $A_v\ge0$，配分比上界无需扰动同号，$V(s)$ 对局部增强不减可直接由两层平方展开得到。取 $q=\log(1/t)$。对所有 $0\le u\le t$，$A_e^{1-1/q}\le e^2(A_e+t^2)$。每条格边只在有界多个模板中出现，故可选 $B=C_{a,b,p} L(t)^{\ell-1}$ 使
$$
 \partial_u Q=\sum_{x\in I}w_x A_{p_x}
       \le B(\partial_s H+|I|t^2).
$$
此处 $\partial_s H=\sum_e A_e$。因为 $H=2P_+-Q$，有
$$
 (\partial_u+B\partial_s)Q\le 2 B\partial_s P_++B |I|t^2.
$$
取 $s(u)=\beta-B(t-u)$，小 $t$ 时整个区间仍在 $[a,b]$。沿此线积分，$Q(s(0),0)=P_+(s(0),0)=0$，得到
$$
 Q(\beta,t)\le 2 P_+(\beta,t)
      -2\int_0^t\partial_uP_+(s(u),u)\,du+B |I|t^3 .
$$
由于正扰动和温度方向的单调性，积分至少为 $t\langle S\rangle_{\beta-Bt}$。取自由极限，用 (1) 控制第一项，并由 $g_2$ 在 $\beta$ 可微以及其展开含 $C_p$ 的固定正系数，得到
$$
 0\le\mu_\beta S-\mu_{\beta-Bt}S\le C_{\beta,p}|I|Bt .
$$
这证明 (5)。两边独立相减或直接用 Jensen，可知 (5) 控制中心化后的两个方向。对大 $|I|$ 取 $t=|I|^{-1/2}L(1/|I|)^{-(\ell-1)/2}$，右端一致有界，故得到 (6)。

这给出在[两条边的高阶矩](../infrared/local.md)所涉范围以外，任意固定中性余弦在体积平方根尺度上的对数损失界。一个直接后果是，在 $\beta_\chi\le\beta<\beta_m$ 且上述估计成立时，用磁窗的标准差 $\sqrt{R^3 X_R}$ 作分母，任何有界系数的固定中性余弦中心化块和都在全部有限阶矩下趋零。确实此处 $X_R\gtrsim R$。这一步不处理一般的角反号奇观测。去掉 (6) 中的对数代价见[全矩转移](transfer.md)。
