# 先扣去一张半面的条件似然

**研究推导，待复核。** 三维最近邻零场 $O(N)$，$N=3,4$，在 $\beta_*$ 先取[偶周期热力学极限](../../continuity/endpoint.md)，记作 $\mu$。对[两个坐标的激活次序](../cascade/corner.md)，将[反射平方](../cascade/leakage.md)中的报告先作一次截断。分母允许保留一张半面已知的似然。在实际的两次反射中，用到的截断有两份不同的支撑表示。这一步只用整层 Markov，避免要求两个条件域的交恰好由重叠的格点生成。

前两节的估计无条件成立。后面的非高斯判据还缺一个弱报告的条件信息密度矩。它对一张随高度变窄的楔形区域取值，且只需对数似然的固定阶矩。这里不声称它与单面上的二阶散度条件有蕴含关系。

## 两次反射前先截断

用 $x,y$ 表两个空间坐标，用 $\mathcal X,\mathcal Y$ 分别表示 $x=0,y=0$ 两张全平面上的真自旋。写
$$
   \mathcal X_-=\sigma(s_i:x_i=0,\ y_i\le0),\qquad
   \mathcal Y_+=\sigma(s_i:y_i=0,\ x_i\ge0).
$$
$\Theta_x,\Theta_y$ 为相应的格点反射。令 $O$ 是有限集 $B\subset\{x>0,y<0\}$ 上自旋产生的报告。给定自旋时其严格正的密度为 $f_a$，相对确定的参考测度 $da$。写
$$
 K_a=\mathbb E_\mu[f_a\mid\mathcal X\vee\mathcal Y],\qquad
 L_a=\mathbb E_\mu[f_a\mid\mathcal X_-],\qquad
 S=\log(K_O/L_O).
$$
也可将 $L_a$ 换成任意严格正的 $\mathcal X_-$ 可测概率密度。对上式的选择，$\mathbb E S=I(O:\mathcal X,\mathcal Y\mid\mathcal X_-)$，下文还要用其上尾。

令 $U$ 为只读 $x>0,y>0$ 的有界实读数，$\mathcal G=\mathcal X\vee\sigma(O)$。对任意 $m\ge0$ 及 $p>1$，
$$
 \boxed{\quad
 \|\mathbb E_\mu[U\mid\mathcal G]\|_1
 \le e^{m/2}\|\mathbb E_\mu[U\Theta_x U\mid\mathcal Y]\|_1^{1/2}
                 +\|U\|_p\,\Pr_\mu(S>m)^{1-1/p}.
        \quad}                                                       \tag{1}
$$

确实，由[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)，
$$
 K_a=\mathbb E_\mu[f_a\mid\mathcal X\vee\mathcal Y_+]
    =\mathbb E_\mu[f_a\mid\mathcal X_-\vee\mathcal Y].
$$
第一式用 $x$ 整面给定以后两侧独立，右侧再给出 $\mathcal Y_+$ 时无需左侧记录。第二式交换两面。置 $f_a^0=f_a\mathbf1_{\{K_a\le e^m L_a\}}$。给定 $\mathcal G$ 后预测的一次范数等于
$\int\mathbb E_\mu|\mathbb E_\mu[U f_a\mid\mathcal X]|\,da$。
把 $f_a$ 换成 $f_a^0$ 的误差由 (1) 末项支付。用 $L_a$ 作 Cauchy 权，再在 $x=0$ 反射，保留项平方至多为
$$
 \int\mathbb E_\mu\frac{|\mathbb E_\mu[U f_a^0\mid\mathcal X]|^2}{L_a}\,da
       =\mathbb E_\mu[U\Theta_x U\,W],\qquad
          W=\int \frac{f_a^0\,\Theta_x f_a^0}{L_a}\,da .
$$
这里用 $K_a$ 的第一份表示。再用第二份，$W$ 只读 $y\le0$。给定两张面后，$x$ 两侧仍分别独立，因为给定 $\mathcal X$ 后增加的资料按两侧分开。由此
$$
   \mathbb E_\mu[W\mid\mathcal X\vee\mathcal Y]
       \le \int \frac{K_a\mathbf1_{\{K_a\le e^m L_a\}}\Theta_x K_a}{L_a}
                        \,da\le e^m .
$$
该式也证明所有正积分有限。由 $y=0$ 的条件独立取绝对值即得 (1)。若有一份不读任何自旋的额外独立种子，仍可按相同的报告核计算。

## 任意次数的消矩权

取 $1<\rho<3/2$ 的二荷纪录 $R$，$b=b_R$，$M(h)=b(R/h)^\rho$。$j$ 的两个坐标均至少为 $h$，$1\le h\le R$。设 $1\le r\le c_0 h$，这里 $c_0$ 充分小。可取线性量 $A_{j,r}$，用 $j+Q_{\lfloor c h\rfloor}$ 内的 $q$，$c$ 固定充分小。各 $j$ 用同一张平移权，绝对和至多 $C$，最大值至多 $C r^{-3}$。另令 $A_{j,0}=q_j$。则
$$
 \begin{aligned}
   U_r&=A_{j,\lfloor r/2\rfloor}-A_{j,r}, \qquad D=h/r,\\
   \|U_r\|_p&\le C_p M(h)D^\rho,\qquad 2\le p<\infty,\\
   \|\mathbb E_\mu[U_r\Theta_x U_r\mid\mathcal Y]\|_2
                  &\le C M(h)^2 e^{-c' D}.
 \end{aligned}                                                       \tag{2}
$$
本节的 $c_0$ 只控制 $r/h$，与后面删边宽度的常数分开。

给出权的构造。在 $[-a,a]$ 的格点上，$1\le n\le c_* a$，次数至多 $n$ 的任意多项式的原点值能由同一组权精确再现，绝对和有界且高度至多 $C n/a$。为证，取最大的 $L=\lfloor\varepsilon a/n\rfloor$ 个绝对表值的平均作范数，$0<c_*\ll\varepsilon\ll1$。当此范数为一时，模大于二的格点至多 $L/2$ 枚。以 $n+1$ 个等分节点为中心，各在半径 $a/(8n)$ 内选一枚模至多二的格点。由 Lagrange 插值，连续区间上多项式 $P$ 的模至多 $e^{C n}$，具体估计同[中央格点控制](facet.md#从分变量的近似回到同一次平移)。将 $P$ 乘 $(1-x^2/a^2)^{C_1 n}$，整数 $C_1$ 充分大，所得 $Q$ 在 $|x|\ge a/2$ 上模至多一。若最大模在内区达到，邻近 $L$ 步以内有一枚模至多二的格点。由 Bernstein 多项式导数界，这两处的差至多 $C\varepsilon\sup|Q|$。故 $|P(0)|\le\sup|Q|\le4$。将求值泛函按上述范数用 Hahn–Banach 延到全部表，分别测符号表和单点即得所称权。

在三维取三个这样的权之积，$a=\lfloor c h\rfloor,\ n=\lfloor c_2 h/r\rfloor$，取 $c_0\ll c_2\ll c$。所得权给 $A_{j,r}$。高矩用[任意权的二荷估计](../../large-charge/tensorhardy.md#结论)，取绝对权后半径 $r$ 内用高度、以外用绝对和，上盖行和为 $C M(r)^2$。$r=1$ 时对单点也有 $M(1)\gtrsim1$。最后，(2) 末行的平方按 $y$ 反射正是四个象限的 $U_r$ 乘积均值。四个中心最小间距至少 $2h$，用[分离四点解析图](../symmetric/chart.md#保持消矩的逐层平均)末段给出的二荷单位和[多项式近似 (1)](../../ward/flux/chart.md#结论)，在上述位移盒中用次数不超过 $n$ 的多项式逼近，误差至多 $C M(h)^4 e^{-c_3 D}$。只需第一枚的权差就消去该多项式，其他三枚用绝对和。这证明 (2)。

## 楔形区域的充分条件

取[两坐标次序](../cascade/corner.md#结论)中的 $1<\rho\le1.001$，仍用 $N=3,4$。用 $z$ 表从一到格点单位的二进比例，取
$$
  \kappa=1/200,\quad \theta=1/10,\qquad
  h=\lfloor a_0 R z^{1+\kappa}\rfloor,\quad
  l=\lfloor a_1 R z^{1+\theta}\rfloor,\quad
  Y=R^3b^2 .
$$
$a_0$ 充分小，$a_1/a_0$ 以后再选。只看 $l\ge1$ 的档。$B$ 为位于大盒 $Q_{C R}$ 内的一份有限位置表，满足
$$
   x_i\ge h,\quad y_i\le-h,\quad
              x_i\le C R(|y_i|/R)^{1/(1+\kappa)}
                                 \qquad(i\in B).                    \tag{3}
$$
坐标原点可以平移。给出零场确定剂量的报告
$$
              O_i=\sqrt{\tau_0/Y}\, q_i+Z_i,\qquad i\in B ,
$$
各 $Z_i$ 为独立标准高斯。用 (1) 前的 $K,L,S$。若对某个固定 $\tau_0>0$ 在所需位置表上一致有
$$
          \boxed{\qquad \|S_+\|_{32}\le C' z^{-1/64}, \qquad}         \tag{4}
$$
则[开关试验](../cascade/switch.md#两个相反方向的开关)所用非负磁窗的方差单位磁四阶亏损有严格正下界。可将 (4) 只要求在下文的实际已读位置表上，且只需上尾
$\Pr(S>m)\le C' z^{-1/2}m^{-32}$。常数须能在缩小 $a_1$ 时保持。这里比较 $O$ 在两份真实条件律下的似然，不用纯噪声作参照，也不要求似然比本身有二次矩。

### 加上已知的磁端

把上节的 $r$ 从 $l$ 开始逐次整除二直到一。取 $m=c_4 D$，$c_4$ 充分小，合用 (1)、(2) 及 (4)，有
$$
 \|\mathbb E_\mu[U_r\mid\mathcal G]\|_1
 \le C M(h)D^\rho\big[e^{-c_5 D}+
                          (C' z^{-1/2}D^{-32})^{99/100}\big] .
$$
一百阶的上界仍为 $C M(h)D^\rho$。按[开关先验](../cascade/switch.md#两个相反方向的开关)，磁窗全在 $x\le0$，给出开关 $P,Q$ 及这个半空间的真实自旋后，对内侧的预测和给出 $\mathcal G$ 时相同。这里用 $\mathcal X$ 与整个半空间在给定面后对 $x>0$ 内侧的等价性。开关先验的自旋边缘相对 $\mu$ 的密度有一百阶矩。故在开关先验下取二阶矩只需零场的 $200/99$ 阶范数。以 $1,100$ 两端插值，尾概率的幂在平方后成为
$2(99/200-1/100)=97/100$。由此
$$
 \big\|\mathbb E_\nu[U_r\mid P,Q,\ s|_{x\le0},O]\big\|_2^2
        \le C M(h)^2 z^{-0.485} D^{2\rho-31.04}.
$$
求和开根后的几何级数，并用 $h/l\gtrsim(a_0/a_1)z^{-0.095}$，
$$
 \big\|\mathbb E_\nu[q_j-A_{j,l}\mid P,Q,\ s|_{x\le0},O]\big\|_2^2
            \le C b^2(a_1/a_0)^{29} z^{1/4}.                       \tag{5}
$$
这里 $0.095(31.04-2\rho)-2(1+\kappa)\rho-0.485>1/4$。$l=0$ 直接不换。

### 确定用到的位置表

用[删边与空带](../cascade/leakage.md#删边与空带)的次序和半空间。每一级二进方块在两个坐标上各删去**低侧和高侧**的 $2h$ 个位置，只读保留下来的格点，空时段保留。总删除比例仍为 $O(a_0\sum_z z^\kappa)$。对目标 $j$ 所在的边长 $zR$ 的方块，取其低侧坐标 $u,v$，如所引页取
$$
          x=i_1-\max(u,\min_{k\in I}k_1-h),\qquad y=i_2-(v+h).
$$
$B$ 只取在进入该方块之前已读、且 $x>0$ 的位置。所引几何给出 (3) 前两式及 $x_j,y_j\ge h$，磁窗全在 $x\le0$。为证末式，取 $i\in B$ 与 $j$ 的最小共同祖先方块，其边长记为 $2wR$。早读的孩子不可能在第一坐标的严格低半而 $j$ 在高半，否则 $i_1<u$。故两者第一坐标同半，第二坐标 $i$ 在低半。低半的高侧也删过，故 $|y_i|\ge c a_0 R w^{1+\kappa}$，同时 $x_i\le 2wR$。在高于 $z=1$ 的有限档固定放大常数。由此得 (3)。这正是同时删除高侧的用途。

### 接入时钟

[开关实验的确定报告模拟](../cascade/leakage.md#用确定报告控制可预测时钟)只需要在原时钟中用到的正 $x$ 点提供上述确定报告。用 (5) 作为各早读兄弟时段的末值界，按该页末两段，替换总费用至多 $C Y(a_1/a_0)^{29}$，此处 $z^{1/4}$ 可和。对 $A_{j,l}$ 本身使用[整柱并估计 (5) 至 (8)](../cascade/corner.md#一条整柱并上的积分)。说明新权的适用性。它的支撑可以大于固定倍的 $l$，但仍在 $O(h)$ 内，绝对和有界，最高 $C l^{-3}$，且同档均为同一权的平移。因此 (5) 第一项按本页 (2) 的行和估计，第三项用对所有目标求和后每点的总权有界和支撑至多扩大方块固定倍数。其余各步只用那三项先验估计及读数固定。于是先固定充分小的 $a_1/a_0$，再令固定测试剂量 $\tau$ 充分小，原来的[两开关收回](../cascade/corner.md#收回两枚开关)给出结论。
