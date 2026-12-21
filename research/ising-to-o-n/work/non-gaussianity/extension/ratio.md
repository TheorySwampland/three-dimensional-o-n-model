# 单点场的纵横响应比与无温度限制的格林核下界

**研究推导，待复核。** 本文用两个出口的实稳定铅笔控制一个指定点的纵横响应比。把结果用于固定一个自旋后的真模型，得到[全图 Bethe 精度](bethe.md)的另一侧比较，以及适用于含圈保留区的整体正源延拓条件。

## 纵横响应比

任意有限铁磁 XY 图，边作用 $J_{xy}\operatorname{Re}(z_x\bar z_y)$，$J_{xy}\ge0$，$z_x=X_x+\mathrm iY_x$ 取单位圆 Haar 先验，另加非负纵场 $\sum_i h_i X_i$。记
$$
 \begin{gathered}
   C_{ij}=\operatorname{Cov}_h(X_i,X_j),\qquad
   K_{ij}=\langle Y_i Y_j\rangle_h,\qquad
   g(t)=I_1(t)/I_0(t),\\
   Q(t)=t g'(t)/g(t)\quad(t>0),\qquad Q(0)=1 .
 \end{gathered}
$$
则
$$
              \boxed{\quad C_{ij}\le Q(h_i)K_{ij} .\quad}          \tag{1}
$$
$i,j$ 可相同，也可交换。$Q$ 从一严格下降，单点图取等。此处是逐点比较。

### 一维方差

写 $x=\cos\theta$，$d\rho=dx/(\pi\sqrt{1-x^2})$，$-1<x<1$。对概率分布
$$
     d\nu\ \propto\ e^{t x}\prod_l(1+a_l^2+2a_l x)\,d\rho(x),
                   \qquad t\ge0,\qquad a_l>0 ,
$$
有
$$
           \frac{\operatorname{Var}_\nu x}{1-\mathbb E_\nu x^2}
                              \le Q(t).                           \tag{2}
$$
先看空乘积，记此律为 $\rho_t$。它的均值为 $g(t)$，方差为 $g'(t)$，而分部积分给 $1-\mathbb E_{\rho_t} x^2=g(t)/t$，在零点取连续值。由
$g'=1-g/t-g^2$ 得
$$
 Q=t(1/g-g)-1,\qquad
 Q'=\frac{1+Q}{t}-Q(1/g+g).
$$
所以 $Q'<0$ 等价于 $Q>(1-g^2)/(1+g^2)$。小正 $t$ 时 $Q=1-t^2/4+O(t^4)$，右边为 $1-t^2/2+O(t^4)$。若首次相等，则 $Q'=0$ 而右边严格递减，矛盾。

一般情形，乘积权单调递增，故 $\mathbb E_\nu x\ge g(t)$。选 $s\ge t$ 使 $g(s)=\mathbb E_\nu x$，这用 $g$ 严格递增且趋于一。$\nu$ 相对 $\rho_s$ 的密度对数凹，因而两密度之差的非负区间是一个区间 $[\alpha,\beta]$，允许忽略端点零测集。用 $(x-\alpha)(x-\beta)$ 积分，两分布质量与均值相同，得到 $\mathbb E_\nu x^2\le\mathbb E_{\rho_s}x^2$。密度相同时直接取等。固定均值时 (2) 左侧随二阶矩递增，用 $Q(s)\le Q(t)$ 即证。

### 极点逐个比较

把外场接到一个固定为一的出口 $o$，另固定 $z_i=z$，先不计 $oi$ 的边权。对其余部分用[两出口实稳定逼近与行列式 (4)–(5)](../../embedding/association/port-circle.md#一个两变量行列式)，取其中的出口变量 $r=1/z$，线性测试为 $z_j$。在有限逼近中：

* $z$ 的边缘角密度在补回 $oi$ 边后正比于 $e^{h_i x}$ 乘 (2) 中的有限乘积。
* $m(z)=\mathbb E[z_j\mid z_i=z]$ 在同一逼近中为 $1,z$ 和下列函数的非负线性组合，
  $$
            f_b(z)=\frac{z}{1+bz}
                =\frac{z+b}{1+b^2+2b x},\qquad b>0 .
  $$
  每个出现的 $b$ 都有对应的一枚边缘因子 $1+b^2+2b x$，允许差一个正常数。确实极点与负实根按倒数成对，$1/(r+b)$ 就是 $f_b$。$j=i$ 时直接用 $m=z$。

在这些条件均值上，(1) 只需验证
$$
    \operatorname{Cov}(x,\operatorname{Re}m(z))\le
              Q(h_i)\,\mathbb E[(\operatorname{Im}z)\operatorname{Im}m(z)] .
$$
常数不给贡献，$z$ 项由 (2) 得到。对 $f_b$，在边缘上去掉一枚对应因子 $L_b=1+b^2+2b x$，余下分布归一后记为 $\nu_0$，令 $c=\mathbb E_0 x\ge0$，$M=\mathbb E_0 L_b$。直接计算给出
$$
 \begin{aligned}
   \operatorname{Cov}(x,\operatorname{Re} f_b(z))
           &=\frac{1-b^2}{M^2}\operatorname{Var}_0 x ,\\
   \mathbb E[(\operatorname{Im}z)\operatorname{Im} f_b(z)]
           &=\frac{\mathbb E_0(1-x^2)}{M}.
 \end{aligned}
$$
由于 $1-b^2\le M=1+b^2+2bc$，再用 (2) 即可。最后在单位圆上取逼近极限，分子和正的边缘密度一致收敛，恢复真实的条件均值和两种响应。这证明 (1)。

## 全图的两个局部精度

现在回到零场，记 $G$ 为点积核。用[全边 Bethe 矩阵](bethe.md#两个符号)的记号，$J_e=2T_e$，
$$
       u_e=g(J_e),\qquad k_e=u_e/(1-u_e^2),\qquad
       P_{ii}=1+\sum_{j\sim i}k_{ij}u_{ij},\qquad
       P_{ij}=-k_{ij}\quad(i\ne j).
$$
令 $M=I-PG$，$D_M=\operatorname{diag}(M_{ii})$，定义
$$
       L=P+D_M,\qquad L_{ii}=1+\sum_{j\sim i}k_{ij}G_{ij}.
$$
则**任意温度**下有
$$
 \boxed{\quad
     0\le M\le D_M G,\qquad
     L\succ0,\qquad G\ge L^{-1}\ \text{逐项},\qquad
                  (G^{-1})_{ii}\ge L_{ii}.
       \quad}                                                     \tag{3}
$$
第一个比较逐项成立。这里没有断言 $G\succeq L^{-1}$。

固定点 $x$，整体旋转使 $z_x=1$。在 $I=V\setminus\{x\}$ 中得到 $h_i=J_{xi}$ 的正场模型。写 $m_i=G_{xi}$，$k_i=k_{xi}$，非邻点取零，令
$$
       R=G_{II}-m m^{\mathsf T}=C+K .
$$
由 (1) 及 $1+Q(h_i)=h_i/k_i$（只在邻点使用），
$$
              R k\le K h=m .                                    \tag{4}
$$
最后等式是全体角度同转的分部积分。代入 $R$，得到 $\sum_i k_i G_{ij}\le (1+k^{\mathsf T}m)G_{xj}$ 于 $j\ne x$。这恰是 $LG\ge I$，亦即 $M\le D_M G$，另一个方向 $M\ge0$ 已由[全图净流](bethe.md#全图净流)证明。

$L$ 非对角非正，且存在正向量 $p=G\mathbf1$ 使 $Lp\ge\mathbf1$。以 $\operatorname{diag}(p)$ 作合同变换后严格对角占优，故 $L\succ0$。于是 $L^{-1}$ 逐项非负，左乘 $LG\ge I$ 即得格林核下界。最后由 (4)，
$$
   (G^{-1})_{xx}
        =1+m^{\mathsf T}R^{-1}m
        \ge 1+2 k^{\mathsf T}m-k^{\mathsf T}R k
        \ge 1+k^{\mathsf T}m = L_{xx}.
$$
等价地，对单个保留点，系数 $k/L_{xx}$ 的显式预测也已给残差至多 $1/L_{xx}$，由 (4) 展开平方即知。

## 含圈保留区的一个条件

将图分成 $D,S$，取 $B=G^D$。记 $L^D$ 为 (3) 中只在自由图 $D$ 上构造的矩阵，分别用 $B$ 和内部边取值。假设逐点有
$$
    \sum_{a\in S}k_{ia}u_{ia}\ \ge\
          \sum_{\substack{j\in D\\j\sim i}} k_{ij}(B_{ij}-u_{ij})
                     \qquad (i\in D).                             \tag{5}
$$
则 $P_{DD}\succeq L^D\succ0$，因为两个矩阵的非对角相同，(5) 就是比较对角。若另有全图 $P\succ0$，或者
[保留区的正向量条件 (5)](bethe.md#保留区的正向量条件)成立，则对 $w\ge0$，
$$
 \begin{aligned}
   \mathbb E|w^{\mathsf T}z_D-w^{\mathsf T}P_{DD}^{-1}K_c z_S|^2
       &\le w^{\mathsf T}P_{DD}^{-1}w
        \le w^{\mathsf T}(L^D)^{-1}w
        \le w^{\mathsf T}B w ,
 \qquad K_c=-P_{DS}.
 \end{aligned}                                                      \tag{6}
$$
第一步见[整体延拓 (6)](bethe.md#保留区的正向量条件)，最后一步只用逐项比较，故在这里限制源非负。森林时 (5) 右边为零，允许混号源的结果见前文。一般图中，(5) 还允许有圈，只需跨界补偿能覆盖保留侧的点积增量。

例如取两个相同的有限连通图作为两侧，加入逐点匹配边。所有边取同一个小正强度 $J$。各 $B_{ij}$ 在 $J=0$ 的一阶系数为 $1/2$，与 $u_{ij}$ 相同，因此 (5) 左边为 $J^2/4+O(J^4)$，右边为 $O(J^3)$。全图 $P$ 也正定。固定任意最大度数后，(5) 和正定性都可在统一的小强度下保持。确实不经过 $ij$ 的简单路对 $B_{ij}-u_{ij}$ 的上界为长度至少二的路权 $u^{|\gamma|}$ 之和，见[整数流的简单路上界](../../embedding/association/port-walk.md#一个温度下界)，统一为 $O(J^2)$；正定性用行和即可。图大小、圈数和割的总耦合在这类例子中均可无界。

对三维实心盒，内部的圈上点可能没有任何割边，(5) 会失败。此时 (3) 仍有无条件的下界，尚未由此得到[临界正源障碍 (15)](../../large-charge/positiveobstacle.md#与随机删点的关系)。

## 强割上的多点预测

(4) 还给出一个与 (5) 不同的充分条件，不限制两侧内部的耦合，也不要求 $P$ 正定。固定一个 $a\in S$，把 $x=a$ 代入 (4)。为说明 $R$ 逐项非负，先用 Ginibre 余弦比较得到
$$
       G_{ij}+\langle z_i z_j\bar z_a^2\rangle
                        \ge 2G_{ia}G_{aj} ,
$$
而[固定单点的实稳定比较](../../embedding/association/port-sine.md#一个半正定且逐项非负的差)给
$\langle z_i z_j\bar z_a^2\rangle\le G_{ia}G_{aj}$，从而 $R\ge0$ 逐项成立。

令 $I_a$ 为 $a$ 在 $D$ 中的正强度邻点。在 (4) 中只保留这些列，故
$\operatorname{diag}(G_{ia}/k_{ia})-R_{I_a I_a}$ 非对角非正，作用在向量 $(k_{ia})_{i\in I_a}$ 上逐项非负。于是对实系数 $f$，
$$
      \mathbb E\left|\sum_{i\in I_a} f_i(z_i-G_{ia}z_a)\right|^2
                         \le\sum_{i\in I_a}\frac{G_{ia}}{k_{ia}}f_i^2.
                                                                  \tag{7}
$$
取 $S$ 上概率 $\alpha$，记 $p_i=\sum_{a:i\in I_a}\alpha_a k_{ia}/G_{ia}$，设 $p_i>0$ 于源支撑。对 (7) 取 $f_i=w_i k_{ia}/(p_i G_{ia})$，源支撑外取零。对 $a$ 的预测残差按 $\alpha$ 平均后再用 Jensen 得
$$
       \mathbb E\left|w^{\mathsf T}z_D-\sum_{a\in S}
                  \alpha_a\left(\sum_{i\in I_a,\,w_i\ne0}w_i k_{ia}/p_i\right)z_a\right|^2
                         \le \sum_{i:w_i\ne0}w_i^2/p_i .             \tag{8}
$$
若 $w\ge0$ 且其支撑上 $p_i\ge1$，则 (8) 右端至多 $w^{\mathsf T}B w$。更粗地，只须 $\sum_{a\in S}\alpha_a k_{ia}\ge1$ 于源支撑。比如跨割为任意大方阵且每一项 $k_{ia}\ge1$ 时，允许它满秩且两侧都有强的内部边。此处的来源是单点场的精确纵横响应比，与[按分量的弱相互作用条件](collective.md)不同。
