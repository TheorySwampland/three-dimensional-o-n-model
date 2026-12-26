# 各整数荷共用的一份可见磁预测

**研究推导，待复核。** 在[真面加荷](../onset/translate.md)的预测中，加入一枚辅助实场。有限图上，所得预测沿任意整数荷坐标的一步差都至多为场强倒数的一半，没有位置因子。在 W 下，这个新预测可以同时逼近固定磁窗的各个原预测，各自在自己的记录律中取均方。于是可以任意选择真首达点，甚至同时保留**所有位置**，把另一端的预测移到扣掉一枚荷的表上。扣荷以后用的是新的预测。

## 有限图

用[镜面角系数](rotation.md#半图与端核)的任一有限半图。取非负实窗 $h$ 支在开侧，非零。令 $F=\sum_x a_x\cdot V_x$，$V_x$ 是平面以外的实坐标，$|a_x|\le h_x$。对任意 $s\in\mathbb Z^P$，固定 $v$ 后记
$$
 \begin{aligned}
        H_t(s;y)&=\psi_{\exp(t(z_h+\bar z_h)+yF);s},\qquad t>0,\\
        m^t(s)&=\partial_y\log H_t(s;0).
 \end{aligned}
$$
角展开及支撑内部的两种荷源说明，对连通半图及 $r_i>0$，$H_t(s;y)>0$ 于全部实 $y$。同样定义可见坐标条件律 $\nu_s^t$，$m^t(s)$ 就是该律下 $F$ 的均值。对 $i\in P$ 任意，
$$
 \boxed{\qquad
    |m^t(s+\delta_i)-m^t(s)|\le \frac1{2t}.
        \qquad}                                                   \tag{1}
$$
无需 $s$ 的总荷为零。若 $F$ 改用 $\sqrt2 V$，应将包络 $h$ 也乘相应系数。每阶 $n$ 累积量之差类似地至多 $C_n t^{-n}$。

### 相邻 Laurent 系数

首先有
$$
 \boxed{\qquad
    \left|\arg\frac{H_t(s+\delta_i;y)}{H_t(s;y)}\right|
                 \le \arcsin \frac{|\operatorname{Im}y|}{2t}
                       \qquad (|\operatorname{Im}y|<2t) .
       \qquad}                                                     \tag{2}
$$
取实数 $\phi$ 满足 $|\phi|<\pi/2$，$2t\cos\phi>|\operatorname{Im}y|$，把开侧源换成
$$
              t(e^{\mathrm i\phi} z_h+e^{-\mathrm i\phi}\bar z_h)+yF .
$$
其第 $s$ 项正好是原项乘 $\exp(\mathrm i\phi\sum_j s_j)$，由整体平面转动或正负腿次数差即可知。对面相位变量 $w_j$ 用 $z_j=r_j w_j,\ \bar z_j=r_j/w_j$。当各 $\Re w_j>0$，两侧系数实部均正。开侧两类源的实部乘积的四倍大于该处可见场虚部的平方，只须在无源内点补趋于零的两种等强源。可见面自旋给的附加实场不影响这一条件。

依[两个独立荷源的锥逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，清去面变量分母后可用多项式逼近，在上述 $y$ 的条带和各个面变量的开右半平面联合无零点。面内因子以 $(1+c w_j/(m w_l))^m$ 逼近，$c\ge0$。和[移荷计数](count.md#把计数保留在稳定式中)一样，清去分母前各个固定系数按单位圆积分收敛。

提取各 $w_j$ 的指定系数保持条带无零点或给零函数，由单变量微分及在零点的极限即得。各极限在 $y=0$ 非零，故在条带上无零点。先给 $j\ne i$ 提取所需系数，剩下的 $w_i$ 只微分到 $s_i$ 加清去分母的次数，取其关于 $w_i$ 的对数导数于零。因各根实部非正，所得实部非负。除去正阶乘因子并取极限，得到
$$
            \Re\left(e^{\mathrm i\phi}
                       \frac{H_t(s+\delta_i;y)}{H_t(s;y)}\right)\ge0 .
$$
对全部允许的 $\phi$ 使用即得 (2)。在实轴取虚向微分得 (1)。对数取在实轴为实的支，则在 $|y|\le t$ 上其虚部有界，圆周 Fourier 系数给出高阶导数的界。任意多个可见方向的混合累积量亦可由极化得到。

## 真面首达

沿用[真面加荷的三维模型](../onset/translate.md#角指标和可见磁场)、固定有限 $N\ge3$、偶周期磁化率端点及指定周期极限态，假设 W，沿同一宽二荷纪录和磁链子列取极限。这里 $h$ 为定标非负光滑体磁窗。用 $A$ 表开侧固定有限枚平面磁腿的乘积，每窗受 $h$ 控制，允许空积。允许[正的首达筛选](../onset/translate.md#额外允许的半图测试)，即计入筛选时仍以实际扣量后的图读可见测试，筛选值在 $[0,1]$。记
$$
               m_A(s)=\psi_{A,F;s}/\psi_{A;s}.
$$
积分用面可见先验投影及整数表计数 $d\lambda$，不对各项再归一。对每个固定 $t>0$ 及 $1\le l<\infty$ 有
$$
    \boxed{\quad
           \int \psi_{A;s}^2 |m^t(s)-m_A(s)|^l\,d\lambda\to0 .
       \quad}                                                       \tag{3}
$$

此处 $F$ 也取固定光滑可见磁窗，有限个这样的测试可同时保留。实际上 (3) 对其任意固定多项式的条件均值都成立。证明时令 $d=\deg_+ A-\deg_- A$，在总荷 $d$ 上 $H_t$ 正是平面腿
$$
       \frac{t^{a+b}}{a!\,b!}\,z_h^a\bar z_h^b,\qquad a-b=d ,
$$
对应系数的和。在 $y=0$，由取单个相同次数的项，有 $H_t\ge c(t,A)\psi_A$。先截到总腿数不超过固定的 $M\ge\deg A$，所得 $H^{[M]}_t$ 仍有同一下界。把截断比值均值记为 $m^{t,[M]}$。以平方权 $\psi_A^2$ 积分，用 Jensen 及上述下界，
$$
  \int \psi_A^2 |m^{t,[M]}-m_A|^l\,d\lambda
     \le c(t,A)^{-1}
          \sum_{a+b\le M,\ a-b=d}
           \frac{t^{a+b}}{a!\,b!}
             \int \psi_A\psi_{z_h^a\bar z_h^b}
                      |m_{z_h^a\bar z_h^b}-m_A|^l\,d\lambda .
$$
右边每项在[两份磁源的加荷式 (2)](../onset/translate.md#逐位置改变整数荷)中只用空的面窗表，均趋零。这里的下界不要求给筛选后的质量正底。

对任意固定非负整数 $j$，$\partial_y^j(H_t-H_t^{[M]})|_{y=0}$ 的二范数随 $M\to\infty$ 一致趋零。确实用 Parseval 及条件 Jensen，回到全图即可用 $|F|^j$ 乘 $e^{2t|z_h|}$ 的级数尾控制。单实色磁窗的[实根次高斯界](../../continuity/cone-source.md)和二阶矩上界保证一致可积。于是
$$
  \int \psi_A^2 |m^t-m^{t,[M]}|\,d\lambda
     \le C(t,A)\left(\|\psi_A\|_2\|\partial_y(H_t-H_t^{[M]})\|_2+
           \|\psi_A m^{t,[M]}\|_2\|H_t-H_t^{[M]}\|_2\right)
             \longrightarrow0 .
$$
各系数及导数在零点取值。高矩由条件 Jensen 及 $H_t,H^{[M]}_t\ge c\psi_A$ 得到，例如 $\psi_A^2 |m^t|^{2j}\le c^{-2}|\partial_y^j H_t|^2$ 对偶数 $j$ 成立。再用插值即证 (3)。

### 同时在所有位置移荷

取开侧首达起窗 $f$ 与反射回来的终窗 $g$，都受 $h$ 控制。总荷一的 $k$ 上写 $Z_f=\psi_{z_f;k}$，$m_g=\psi_{Fz_g;k}/Z_g$。由 (1)、(3) 和 Cauchy，
$$
 \boxed{\qquad
    \lim_{t\to\infty}\limsup_R
       \int Z_f Z_g
             \sup_{i\in P}|m^t(k-\delta_i)-m_g(k)|^l\,d\lambda=0 .
      \qquad}                                                       \tag{4}
$$
各积分仍先取周期热力学上极限。事实上上确界开 $l$ 次根至多为 $1/(2t)+|m^t(k)-m_g(k)|$。这还允许至多固定步数的任意移荷，每步的第一项相加。对条件高矩或条件律的任意固定阶 Wasserstein 距离，用各阶累积量的比较及 (3) 即得同一结论。具体地，给定 $k$ 后任意选表，所有条件矩之差按均值趋零，原端的中心化条件律由[可见条件高斯性](../onset/translate.md#证明)确定。沿子列取极限，使用高一阶的矩控制尾部即可。

在 (4) 中把 $Z_f$ 展成[各个真首达点](rotation.md#旋转公式)的 $r_i U_i(k-\delta_i)$ 之和，再将上确界换成该点本身即可。因此沿充分慢的 $t=t_R\to\infty$，同一列 $m^{t_R}$ 可以同时在原来的 $\psi^2$ 律下逼近无源预测，并在真首达移荷权下逼近移荷前的一荷预测。还可以保留[真前缀筛选](../onset/translate.md#额外允许的半图测试)。但 (4) 没有判定在这后一份权下能否再将 $m^{t_R}(k-\delta_i)$ 换成 $\psi_{F;k-\delta_i}/\psi_{k-\delta_i}$。仅在 $\psi^2$ 律下的逼近不支持这一替换。
