# 同一条实噪声上的两种荷源

[多分量高通场](../../switch/phase.md)给每个分量各加一份独立的实白噪声。本页在 XY 中用一条实噪声同时驱动正、负两种荷，允许相互独立的复强度。输入多一项，即局部荷二在重叠尺度下消失。由此得到两个结论。

* [单侧随机源](../../switch/random.md)中，在另一侧加上**同一条**随机源的固定复倍数后，在零附近的固定盘内仍有显式极限。这给出[方向导数](../../switch/derivative.md)的有限移动版本。
* 仅沿第一坐标施加实高通场时，横向极限协方差保持原值，纵向极限协方差的逆增加常数。真实横纵协方差之差逐项非负，却必须有一族负特征值抵消可见的正迹。这给出一个检验高斯候选的必要条件。

以下为研究推导，待独立复核。只处理二点平方核尾紧的情形。

## 设置

取有限零场铁磁 XY 图，或其自由极限中的有限窗口。以 $b_i\ge0$ 加权，写
$$
       X_i=b_i\cos\theta_i,\quad Y_i=b_i\sin\theta_i,\quad
       V=(X,Y),\quad Z=X+\mathrm iY.
$$
$\langle\cdot\rangle$ 为自旋期望，$A_R=\langle XX^{\mathsf T}\rangle=\langle YY^{\mathsf T}\rangle$，$G_R=2A_R$。下标 $R$ 指序列，空间坐标用格胞的归一指示等距嵌入固定有界区域的实 $L^2$，以下对源复化。假定

1. $A_R\to A\ne0$ 于 Hilbert–Schmidt 范数，写 $G=2A$。
2. 在任意固定有限组 $L^2$ 测试上，$V$ 趋于两分量独立的中心高斯场，每分量协方差为 $A$。
3. 令 $Q=\sum_i Z_i^2$，假定 $\langle |Q|^2\rangle\to0$。

前两项就是在[高通场](../../switch/phase.md#设定)中所取的高斯候选。第三项对三维临界自由态下通常的方窗从[零融合系数](../../xy-threshold/zero.md)得到。具体地，若远距上 $K(x)=\langle e^{2\mathrm i(\theta_x-\theta_0)}\rangle=o(G_{\rm lat}(x)^2)$，其中 $G_{\rm lat}$ 是未加权点积，则远距部分至多为任意小常数乘 $\|G_R\|_{\rm HS}^2$，固定距离部分由平方尾紧消失。后一结论因为这些格胞对落在收缩到零测集的对角带中。

记 $\eta$ 为空间坐标的标准独立实高斯，在同一个等距高斯过程上取当前格胞坐标。参数、测试之间的内积按双线性延拓，概率矩和范数仍取绝对值。令 $P=P_k$ 为分块常数正交投影，每个固定 $k$ 秩有界且各基向量在 $R\to\infty$ 有 $L^2$ 极限，极限投影在 $k\to\infty$ 强趋于恒等。置 $D=I-P$。以下高通结论先令 $R\to\infty$ 再令 $k\to\infty$。

## 去掉低频的同轴场

取 $c=(c_1,c_2)\in\mathbb C^2$，$U_c=c_1 X+c_2 Y,\ \gamma=c_1^2+c_2^2$。写
$$
 \begin{aligned}
 Z_j^D(c,u)&=\Big\langle V^{\otimes j}
           \exp\{\eta\cdot D U_c-\tfrac{\gamma}{2}\operatorname{tr}(D A_R)
                                     +u\cdot V\}\Big\rangle,\\
 A_\gamma&=A(I+\gamma A)^{-1},\\
 C_c&=A\otimes I_2-AA_\gamma\otimes cc^{\mathsf T},\\
 Z_*(c,u)&=\det{}_2(I+\gamma A)^{-1/2}
                          \exp\{\tfrac12 u^{\mathsf T} C_c u\}.
 \end{aligned}
$$
$\det{}_2(I+\gamma A)=\prod_l (1+\gamma\lambda_l)e^{-\gamma\lambda_l}$，$\lambda_l$ 为 $A$ 的特征值，根式从零点的值一选起。记 $\mathcal T_j(c,u)$ 为均值 $C_c u$、协方差 $C_c$ 的高斯形式矩张量，按 Wick 公式解释。空间与颜色指标的次序只作自然的交换。

存在 $\epsilon>0$，使 $|c|<\epsilon$ 及任意固定有限维测试空间内的紧集 $E$ 均有
$$
 \boxed{\quad
 \lim_{k\to\infty}\limsup_{R\to\infty}\mathbb E_\eta
       \sup_{(c,u)\in E}
    \big\|Z_j^D(c,u)-Z_*(c,u)\mathcal T_j(c,u)\big\|^2=0 ,
 \quad}                                                         \tag{1}
$$
适用于每个固定 $j\ge0$，包括所有固定阶参数导数。可把 $u$ 的有限组基测试换成强收敛的序列。这里不需为零迹的 $cc^{\mathsf T}$ 另取分支。

### 证明

写 $W'$ 表示独立副本上的同一随机变量。关键的自配对为
$$
 \begin{aligned}
  D U_c\cdot D U_c-\gamma\operatorname{tr}(D A_R)
     &= Q_c-\mathscr W_P(c),\\
  Q_c &=\tfrac{c_1^2-c_2^2}{2}\operatorname{Re}Q
                         +c_1c_2\operatorname{Im}Q,\\
  \mathscr W_P(c)&=P U_c\cdot P U_c-\gamma\operatorname{tr}(P A_R).
 \end{aligned}                                                   \tag{2}
$$
对 $\eta$ 先积分时，$Z_j^D$ 的一阶平均指数就是
$u\cdot V+(Q_c-\mathscr W_P(c))/2$。其二次范数的平均有两个独立副本，第二份参数共轭，并多出
$$
             (V\cdot V')^j,\qquad
      \exp\{U_c\cdot U_{\bar c}'-P U_c\cdot P U_{\bar c}'\}.
                                                               \tag{3}
$$
这仍然只有一个按空间坐标配对的噪声。

说明上述公式的矩控制。记 $B=\sup_R\|G_R\|_{\rm HS}^2$。由[复 Wick 上界](../../sector/matching.md#二洞与四洞)，
$$
 \langle |Q|^{2m}\rangle\le (2m)!\,B^m,\qquad
 \mathbb E |Z\cdot Z'|^{2m},\ \mathbb E |Z\cdot\bar Z'|^{2m}
                                    \le(m!)^2 B^m .
$$
第一式中每个正点和负点均出现两次，任一配对的指标和按圈分解成
$\operatorname{tr}(G_R^{2l})$ 的乘积，圈长的一半之和为 $m$。第二式每个副本各配对一次，得到相同的圈界。因此 $Q\to0$ 于每个固定阶矩，且 $Q$ 和全部实坐标重叠都有一致小指数矩。有限组有界 $L^2$ 测试的线性场有一致次高斯界，用实方向 Wick 比较前先逐点把系数换成模即可。

固定 $k$ 时，投影二次项也有指数矩的共同小半径，半径可与 $k$ 无关，界值允许依赖 $k$。例如对 $\|PX\|^2$ 的幂，由 $P$ 逐项非负，可直接用实高斯 Wick 上界，所获高斯二次型的最大权至多为 $\|A_R\|_{\rm op}$。其余投影项按两份平方和控制。故在 $|c|$ 小的闭球内，(2)、(3) 的指数及任意固定次的矩前因子一致可积。

对独立副本，任意两种坐标的重叠在去掉有限秩低频时，剩余部分的二阶矩为 $\|D A_R D\|_{\rm HS}^2$。由平方核收敛，这个量在两步极限下为零，因而所有重叠与固定线性测试联合收敛到高斯场中对应的乘积，高斯乘积也按有限秩的二次均值极限解释。先取格距极限，(2)、(3) 中的 $Q_c$ 消失，余项因一致可积可在极限高斯场上计算。

再增大 $k$ 时，高斯端的 $\mathscr W_P$ 趋于相应的中心化二次型，(3) 的指数趋于零，均按二阶矩收敛。此时所有中心化二次型的对称矩阵具有一致的 Hilbert–Schmidt 范数界，且带参数 $c$ 的矩阵范数均为 $O(|c|^2)$。实部对角化后，用
$e^{-x/2}(1-x)^{-1/2}\le e^{Kx^2}$（$|x|\le1/2$）即可统一控制稍大的指数。于是两份高斯场的极限倾斜分开，每一份倾斜为
$\exp(-\mathscr W_I(c)/2+u\cdot V)$，$\mathscr W_I$ 表示上面的二次均值极限。逐特征方向高斯积分给出配分 $Z_*$，并由
$$
       (I+\lambda_l cc^{\mathsf T})^{-1}
                 =I-\frac{\lambda_l cc^{\mathsf T}}{1+\gamma\lambda_l}
$$
得到所写均值和协方差。

至此，一阶平均在所有固定张量测试上给出 (1) 的极限，二次范数平均由 (3) 给出同一张量的平方范数。两者合并得到逐参数的均方收敛。对稍大的有限维复多圆盘应用解析函数的平方平均值不等式和 Cauchy 公式即得紧集一致性与导数结论。此处所用积分的有界性先在固定 $k$ 由前面的有限格点指数矩给出，之后由高斯端的一致界给出。

## 放回同一份噪声的低频

$Z_j^I$ 表示在上述定义中直接取 $D=I$。令
$$
 \begin{aligned}
 [\eta A_\gamma\eta]_0
    &=\sum_l\frac{\lambda_l}{1+\gamma\lambda_l}(\eta_l^2-1),\\
 m_\eta(c,u)&=C_c u+(A_\gamma\eta)\otimes c,\\
 \mathcal L_\eta(c,u)&=Z_*(c,u)\,
  \exp\left\{
      u\cdot((A_\gamma\eta)\otimes c)
       +\tfrac{\gamma}{2}[\eta A_\gamma\eta]_0
       -\tfrac{\gamma^2}{2}\operatorname{tr}(A A_\gamma)
       \right\}.
 \end{aligned}
$$
$\eta_l$ 是同一等距高斯过程在 $A$ 的特征方向上的值。级数及 $A_\gamma\eta$ 按均方定义，紧集上一致的解析版本可由稍大复盘上的平方平均值界得到。则在 (1) 的参数范围内
$$
  Z_j^I(c,u)\ \longrightarrow\
       \mathcal L_\eta(c,u)\,\mathcal T_j^\eta(c,u)                   \tag{4}
$$
于均方，仍为紧集上的张量范数及其固定阶导数。$\mathcal T_j^\eta$ 用均值 $m_\eta$、协方差 $C_c$。这里取整个格距序列，不需再指定 $k$。如有需要，在本节进一步缩小 $\epsilon$。

**证明。** 直接在 $L^2(\eta)$ 中比较，避免对维数增加的随机低频测试套用 (1)。为识别弱极限，任取固定实 $L^2$ 函数 $d$，对 $e^{\mathrm i\eta(d)}$ 测试。高斯积分给
$$
 \mathbb E_\eta e^{\mathrm i\eta(d)}Z_j^I(c,u)
 =e^{-\|d\|^2/2}
 \left\langle V^{\otimes j}
       \exp\{u\cdot V+\mathrm i d\cdot U_c+Q_c/2\}\right\rangle .
                                                               \tag{5}
$$
这些测试的线性张成在 $L^2(\eta)$ 稠密，可先在有限维使用 Fourier 唯一性再取条件期望极限。二次范数平均为
$$
 \mathbb E_{V,V'} (V\cdot V')^j
    \exp\{u\cdot V+\bar u\cdot V'
               +(Q_c+Q_{\bar c}')/2+U_c\cdot U_{\bar c}'\}.       \tag{6}
$$
按 (1) 证明中的重叠及一致可积性论证，(5) 的任一固定张量坐标与 (6) 均趋于把 $V,V'$ 换成两份极限高斯场、去掉两个 $Q$ 项的结果。

以下识别这些结果确为 (4) 右侧的测试和平方范数。在 $A$ 的前 $l$ 个特征方向上取高斯场截断 $\Phi_l$，写
$$
      F_{l,j}(\eta)=\mathbb E_{\Phi_l}\Phi_l^{\otimes j}
       \exp\{u\cdot\Phi_l+\eta\cdot U_c(\Phi_l)
                      -\tfrac12 U_c(\Phi_l)\cdot U_c(\Phi_l)\}.
$$
对 $e^{\mathrm i\eta(d)}$ 的测试及 $\langle F_{l,j},F_{m,j}\rangle_{L^2(\eta)}$ 都是 (5)、(6) 去掉 $Q$ 项的对应截断，其中后式用两份独立高斯场分别取前 $l,m$ 个方向。各交叉重叠按均方收敛，在小参数下有一致稍大指数矩，因为其白化后的二次型只有交叉块，迹为零且 Hilbert–Schmidt 范数一致有界。故这些测试及内积在 $l,m\to\infty$ 时正好给出前述极限。特别地 $F_{l,j}$ 在均方下为 Cauchy 列。

在每个特征方向上直接作二维高斯积分，得到均值与协方差正是 $m_\eta,C_c$ 的截断。配分是
$$
 \det(I+\gamma A_l)^{-1/2}
 \exp\left\{
  \tfrac12 u^{\mathsf T} C_{c,l} u
    +u\cdot((A_{\gamma,l}\eta)\otimes c)
    +\tfrac{\gamma}{2}\eta^{\mathsf T}A_{\gamma,l}\eta \right\},
$$
其中下标 $l$ 表示取前 $l$ 个方向。在二次项中扣去迹，配分行列式改用 $\det{}_2$，额外常数为
$\gamma\operatorname{tr}(A_{\gamma,l}-A_l)/2
 =-\gamma^2\operatorname{tr}(A_l A_{\gamma,l})/2$。
送 $l\to\infty$ 得 $\mathcal L_\eta$。因此 (5) 识别出所求的弱极限，(6) 保证没有范数损失。由均方收敛及相同的解析平均论证即得 (4)。

## 两荷的有限移动

令 $F=f\cdot Z$，$f$ 是固定实 $L^2$ 测试。以两个复数 $a,b$ 表示噪声的两荷强度，定义整函数
$$
 \mathcal Z_R(t,a,b)=
 e^{-ab\operatorname{tr}G_R}
 \left\langle e^{tF+\eta\cdot(a Z+b\bar Z)}\right\rangle .
$$
存在 $c_0>0$，使下述结论在 $|ab|<c_0$ 及任意复 $t$ 的紧集上成立。令
$G_{a,b}=G(I+2abG)^{-1}$。有
$$
 \boxed{\quad
 \begin{aligned}
 \mathcal Z_R(t,a,b)\longrightarrow\,
 &\det{}_2(I+2abG)^{-1/2}\\
 &\times\exp\left\{
    ab[\eta G_{a,b}\eta]_0-2a^2 b^2\operatorname{tr}(G G_{a,b})
     +bt\, f^{\mathsf T}G_{a,b}\eta
      -\tfrac{b^2t^2}2 f^{\mathsf T}G G_{a,b} f
            \right\}.
 \end{aligned}
 \quad}                                                        \tag{7}
$$
收敛仍为均方且含导数。先在 $|a|,|b|$ 小时把
$c=(a+b,\mathrm i(a-b)),\ u=t f\otimes(1,\mathrm i)$ 代入 (4)，此时 $\gamma=4ab$。再用电荷平衡给出的恒等式
$$
       \mathcal Z_R(t,a,b)=\mathcal Z_R(\alpha t,\alpha a,b/\alpha)
                         \qquad(\alpha>0).
$$
在 $|ab|$ 充分小的每一点附近都能用同一个常数 $\alpha$ 把两种噪声强度同时变小，右侧极限也保持不变，有限覆盖即得。尤其 $b=1$ 时，整条 $a=0$ 上的单侧极限可以向相反电荷方向作固定量的移动。由于极限函数几乎处处无零点，对数导数也在紧集上依概率收敛。式中的迹项随移动出现，不能把两个荷源误作独立噪声。

## 横纵协方差的谱

回到 (1)，取固定实数 $0<|h|<\epsilon$ 和 $c=(h,0)$，$u=0$。只在 $X$ 方向施加实高通场 $h D\eta$，用下标 $h$ 表示相应归一热期望。置
$$
                 L_h=\operatorname{Cov}_h(Y)-\operatorname{Cov}_h(X).
$$
由[任意平面场的协方差比较](probe-root.md#任意有限铁磁-xy-图)，$L_h$ 逐项非负。确实横向分量无场，两个标记横向腿只能彼此相连，归一读数正好等于相应的普通路核的一半，纵向截断二点的绝对值由它控制。

由 (1) 取 $j=0,1,2$，依概率有
$$
 \|\langle X\rangle_h\|\to0,\qquad
 \operatorname{Cov}_h(Y)\to A,\qquad
 \operatorname{Cov}_h(X)\to A(I+h^2 A)^{-1}
                   \quad\text{于 Hilbert–Schmidt 范数}.
$$
而且 $\langle Q\rangle_h\to0$ 依概率，因为在 (2)–(3) 的二阶矩中加上 $Q\bar Q'$ 仍一致可积且极限为零。故
$$
 \operatorname{tr}L_h=-\operatorname{Re}\langle Q\rangle_h+
                           \|\langle X\rangle_h\|^2\ \longrightarrow\ 0 .
$$
令 $\nu_l$ 为当前有限维 $L_h$ 的特征值。极限算子
$h^2 A^2(I+h^2 A)^{-1}$ 半正定且迹为
$\delta_h=h^2\operatorname{tr}(A^2(I+h^2 A)^{-1})>0$。于是
$$
 \boxed{\qquad
    \sum_{\nu_l<0}\nu_l^2\longrightarrow0,\qquad
    \Pr_\eta\left(\sum_{\nu_l<0}|\nu_l|\ge\delta_h-\delta\right)
                       \longrightarrow1\quad(\delta>0).
 \qquad}                                                       \tag{8}
$$
第一式用到负部的 Hilbert–Schmidt 范数至多为到半正定锥的任一同类距离。第二式先在极限算子的有限维首谱投影上取迹，再由全迹趋零得到。这迫使负谱的个数趋于无穷，尽管每个条目都非负。式 (8) 是高斯候选的必要条件，尚未把这种迹补偿排除。
