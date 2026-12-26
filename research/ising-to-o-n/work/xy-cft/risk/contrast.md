# 有号交叉项与交错真号的条件信息

取[反复使用块差](bootstrap.md)的三维自由 XY、$a,b,q,\lambda,H,E$，假设该文 (1)、(3)。在每个偶点取第一坐标号、奇点取第二坐标号，记为 $R_i$。$P$ 是以概率 $1-e^{-\pi^2\lambda/8}$ 独立保留交错真号并给出掩膜 $M$ 的报告，$G$ 为各点标准二维高斯加 $\sqrt\lambda s_i$。这里 $E$ 和 $H$ 可以任意相关，私有观测噪声须独立于两者。以下为研究推导，待复核。

## 两种检验

若 $E=(A,B)$，则有某个 $\eta>0$ 使
$$
          \mathbb E_M|d_M(A,B\mid P)-d(A,B\mid G)|^2
                                        \le C L^{-\eta}.             \tag{1}
$$
若再有
$$
                       q<\frac9{9-5b/(1+b)},                             \tag{2}
$$
则对互信息也有
$$
           \mathbb E_M|I_M(E:P)-I(E:G)|^2
                                        \le C L^{-\eta}.             \tag{3}
$$
若 $I(A:B)<\infty$，(3) 中也可将两个互信息换成 $I_M(A:B\mid P),I(A:B\mid G)$。由链式公式分别用 $A,B,E$ 的比较即可。

对两个有隙真实端点取 $I(E:H)\le C L^{1-\delta}$，其中 $\delta>0$ 来自[次线性幂](../intersect/stiff.md)。若 $X_L\gtrsim L^{9/5}$，则两种比较都适用于 $\lambda=t/X_L$、$1\le t\le L^\xi$，某个 $\xi>0$，无需非零全格距极限。这时在[参数 (3)](bootstrap.md#参数)中取略大于 $6/5$ 的 $q$，$b$ 可取略大于 $1/2$。没有从单尺度的非高斯性推出 $9/5$。

## 先和真号本身的高斯比较

写 $p=1-e^{-\pi^2\lambda/8}$，先比较 $P$ 与各点实高斯加 $\sqrt p\,R_i$。按[逐点替换](dilute.md#随机次序的逐点替换)，各点独立以概率 $z$ 用保留实验，其余用真号信号的高斯。已知除本点以外的报告 $Y_{-i}$ 时，记
$$
            r_J=\mathbb E[R_i\mid J,Y_{-i}],
                          \qquad J=\varnothing,A,B,E .
$$
主体估计为
$$
               \lambda\sum_{i,J}\mathbb E|r_J|^4
                                      \le C L^{-c}.                 \tag{4}
$$
确实 $R_i=(4/\pi)s_i^{j(i)}+D_i$，$D_i$ 除一个常数外满足[高频预测界 (4)](bootstrap.md#参数)。同文 (2) 对全部混合报告成立。用 $|D_i|$ 有界，先对齐至各点共用的完整报告，再合并磁化四次和。

在[平均条件总变差的齐次平滑](dilute.md#条件总变差的平滑)中，给定 $Y_{-i}$，令 $P_0$ 为条件联合律，$P_1$ 为条件边缘积，$w=dP_0/d(P_0+P_1)$。激活时令 $f_J=1+\sigma v r_J$，$\sigma$ 为公平号，$0\le v\le1$。把
$$
    \tfrac12\sqrt{(x-y)^2+\epsilon^2(x+y)^2},\qquad
           x=w f_E,\quad y=(1-w) f_A f_B/f_\varnothing
$$
在 $v=0$ 展到三次，奇次项平均为零，四次余项由
$$
 C\epsilon^{-C}\big[w|r_E|^4+
                  (1-w)(|r_A|^4+|r_B|^4+|r_\varnothing|^4)\big]    \tag{5}
$$
控制。
因为 $Y_{-i}$ 不读当前点，$f_\varnothing$ 由有限能量有固定下界。方括号充分小时，$x+y$ 与一之差至多为常数乘方括号的四次根，所以可沿线段用到四阶导数。每次对 $x$ 求导带 $w$，对 $y$ 求导带 $1-w$，用加权算术几何平均即得 (5)。方括号不小时，函数值和基点前三次导数的有界性已够。这允许另给 $E$ 后某个真实密度为零。

对真号高斯在零强度展到三阶，奇次仍为零，每个预测密度自己的二次项平均为零。两份一次项的乘积由高斯参考二阶矩给 $p r_J r_{J'}$，和激活概率乘公平号二阶矩相同。余项积分为 $O(\epsilon^{-C}p^2)$。求和用 (4) 及 $N\lambda^2\le C L^{2q-3}$。互信息只须同样展开 $f\log f$，在大偏差时直接用一致有界性，零点作连续延拓。取 $z$ 从零到一积分，$\epsilon$ 为格距的充分小正幂，撤去平滑，得到两种检验在掩膜平均下的幂次比较。

固定掩膜的方差按[计划方差](dilute.md#计划的方差)处理。只须对 (5) 证明相同权重的二次余项，绝对值较大的情形仍用相同的分情形论证。平方后乘激活概率，(4) 控制其和。因此到真号高斯为止两种比较都在掩膜均方下成立。高斯精度 $p$ 改成 $\pi^2\lambda/8$，联合总变差只付 $O(\sqrt{N\lambda^3})$，互信息由精度导数的有界性只付 $O(N\lambda^2)$。

## 总变差只用速度平方

在 $\pi R_i/\sqrt8$ 与 $\sqrt2\,s_i^{j(i)}$ 之间作线性插值，报告均乘 $\sqrt\lambda$ 再加高斯。由[噪声拆半 (1)](../channel/drift.md#噪声拆半)，速度的 Fisher 信息至多为常数倍的 $\lambda\sum_i\mathbb E|\widehat{D_i}|^2$，帽号给出 $E$ 及加倍精度报告。由[高频预测界 (4)](bootstrap.md#参数)按幂消失。再按[交错颜色的相邻还原](../channel/drift.md#交错颜色改回双分量)，费用只涉及 $\lambda(I(E:H)+N\lambda)$，由参数条件亦按幂消失。用[平均条件核界](../exit/buffer.md#先重抽两端)得到 (1)。此处不用 (2)。

## 有号求和保留互信息

只为互信息加 (2)。将交错单坐标和对应真号都先提升到两个分量的共同空间。令 $j(i)$ 为点的所选坐标，定义格点表
$$
      U_i^k=\mathbf1_{k=j(i)}(\pi/\sqrt8)R_i,\qquad k=1,2 .
$$
将 $U_i$ 拆成 $\sqrt2\,\mathbf1_{k=j(i)}s_i^k$ 及有界的高次余项。先在两者间只改变高次余项。令 $Q_i$ 为该插值信号，$\dot Q_i$ 为高次余项。在 $Y=\sqrt\lambda Q+W$ 中有
$$
     \partial_h D(\mathcal L(E,Y)\Vert\mathcal L(E)\otimes\gamma)
                  =\lambda\,\mathbb E\sum_i
                                   \widehat Q_i\cdot\widehat{\dot Q_i}.
                                                                    \tag{6}
$$
$\gamma$ 为标准高斯，$h$ 是插值参数。确实，密度关于 $h$ 的导数是当前概率流 $-\sqrt\lambda\,\operatorname{div}(p\,\widehat{\dot Q})$。对数相对密度的梯度为 $\sqrt\lambda\,\widehat Q$。分部积分即得，在每份有限试验中信号有界。对不给 $E$ 时同算，两式相减是互信息的导数。

令 $m_i=\widehat s_i$，$d_i$ 为该高次余项的预测。在 (6) 中的高次平方已由 (4) 的上游界给出。交叉项须**先在一个颜色的全体格点上求有号和**。采用[二进迭代 (7)](bootstrap.md#任意单点有界函数的迭代)，将每色格点按自己的位置分别作二进块均值及正交层差 $D_l$。这些层差仍适用同一估计，因为各块内只对该色位置的均值作差，零和权补零到整个块后依然是零和权，每个非空子块内该色格点数与 $l^3$ 可比。$d_i$ 在单色内是固定的有界角函数，去掉任意高阶起的尾部按[有界函数的红外支配](../channel/alias.md#任意有界函数的初始预测)也有同一红外界，且块二阶均值为 $O(l^{-3/2})$。于是以点上均匀概率及真实报告律的乘积记范数，

$$
 \begin{aligned}
 \|D_l m\|_2 &\le C(l\sqrt{A_\theta}+\sqrt\lambda\,l^{1-b}),\\
 \|D_l d\|_2 &\le C\min\{l^{-3/2},
                 l\sqrt{A_\theta}+\sqrt\lambda\,l^{1-5\alpha/2}\},
       \qquad \alpha=b/(1+b).
 \end{aligned}                                                       \tag{7}
$$
$A_\theta$ 为所引迭代式中的参数，取 $\theta<b$ 充分近，因而 $A_\theta\le C L^{-5q/3-c}$。这里只把固定颜色的高次余项**整体**作为虚拟块差信号，允许真号的 Fourier 级数不绝对可和。

取 $l_0\asymp L^{q/3}$。在 $l\le l_0$ 的全部档，第一式右端的和是 $O(L^{-q/2-c})$，因为 (2) 蕴含
$$
                   q<\frac9{8-2b}.
$$
此处用到 $9-5b/(1+b)>8-2b$。结合 $\|d\|_2\le C L^{-q/2-c}$ 得交叉项的归一贡献按幂消失。$l>l_0$ 时，两层范数相乘再相加至多
$$
                 C\left(\sqrt{A_\theta}l_0^{-1/2}
                      +\sqrt\lambda\, l_0^{-1/2-b}\right)
                     \le C L^{-q-c}.
$$
最粗档只用 $C L^{-3/2-b}$。由正交性，这给 (6) 的交叉项乘 $N\lambda$ 后仍是幂次小量。在每个位置分别取绝对值再求和就不再有这一档对一档的估计。

## 交错权

最后将高斯表在第 $k$ 色的逐点精度从 $2\lambda\mathbf1_{k=j(i)}$ 线性变到 $\lambda$。相对熵导数按颜色分别为 $\lambda/2$ 乘 $\mathbb E|m_i^k|^2$ 的带棋盘符号和。将各个长方体按相邻蛇形路径两两配对，至多余固定数目单点。由[不交边流的红外界](../channel/drift.md#交错颜色改回双分量)和 (6) 所用同一报告下的迭代，
$$
 \begin{aligned}
  \frac1N\sum_{xy\ \mathrm{配对}}\mathbb E|m_x^k-m_y^k|^2
                                 &\le C(\iota+\lambda),\\
       \|m\|_2^2 &\le C(L^{-2b}+A_\theta^\alpha+\lambda^b).
 \end{aligned}
$$
各对平方之差写成和与差的乘积，用 Cauchy。故导数至多
$$
       C\lambda+C N\lambda(\iota+\lambda)^{1/2}
                             (L^{-b}+ A_\theta^{\alpha/2}+\lambda^{b/2}).
$$
因 $\iota\le A_\theta\le CL^{-5q/3-c}$，前因子取 $\sqrt\iota$ 时直接节省幂次。取 $\sqrt\lambda$ 时，乘 $A_\theta^{\alpha/2}$ 所需的不等式正是 $q(9-5\alpha)<9$。乘 $L^{-b}$ 或 $\lambda^{b/2}$ 时只须 $q<(3+2b)/3$ 或 $q<3(1+b)/(3+b)$，均由 (2) 保证。积分并对不给 $E$ 的版本相减，得到 (3)。
