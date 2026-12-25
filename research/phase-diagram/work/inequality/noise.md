# 独立高斯噪声与整图的删一指标

研究推导，待复核。把[部分置换最后两阶](chain.md#哪个次数给出原模型)所需的温度方向改成协方差矩阵上最简单的方向，即给每一行独立加等方差高斯。固定体积，在同一张复制图上只改这个方差就能看到原模型的整段温度。以下给出精确极限、按一个主子阵比较的形式，以及任意图上向大根一侧的谱比较。**最小根及所需的倒数比较仍未证。**

## 温度从噪声中产生

固定 $N=2\alpha\ge2$，偶环面体积 $V$，正图 Laplace 算子 $\mathcal L$。取任意 $\beta>0$，每点放 $m$ 个指标，$n=mV$，
$$
   B=(I+\beta\mathcal L/(2m))^{-1},\qquad
            U_{xi,yj}=B_{xy}/m,\qquad 1\le i,j\le m.
$$
$U$ 逐项非负，正半定，有非负 Gram 分解，行和一且传递。对任意协方差 $A$ 记
$$
  F_A(z)=\mathbb E\prod_{k=1}^n\frac{|X_k+\sqrt{2z}\,e_1|^2}{2},
  \qquad
  p(A)=F_A(0),\qquad
  D(A)=F'_A(0)/F_A(0).
$$
$X$ 的 $N$ 列独立，均为协方差 $A$ 的中心高斯，平方始终双线性。$p$ 是 $\alpha$ 积和式。若 $A$ 有非负 Gram 分解且对角为正，则 $F_A(z)$ 的根全为负实数，写作 $-r_j(A)$，按 $r_j$ 递增排列。见[高斯开链与根](chain.md#共同平移和开链)。有
$$
         D(A)=\sum_{j=1}^n r_j(A)^{-1}
              =\alpha^{-1}\partial_{\mathbf1\mathbf1^{\mathsf T}}\log p(A).
                                                                    \tag{1}
$$
第二个等号用所有行同时增加同一个高斯，$|X|^2/2$ 的单点均值为 $\alpha$ 倍方差。

令 $\rho_L(t)$ 为原单位球面模型在温度参数 $t$ 上，$\langle\exp(\mathrm i h\sum_x s_x^1)\rangle$ 的最小正实零点。则对每个 $0\le w<1/\alpha$ 和 $a=1-\alpha w$，
$$
 \boxed{\begin{aligned}
      \lim_{m\to\infty}4m^2 r_1(U+wI)
                          &=\rho_L(a\beta)^2/a,\\
      \lim_{m\to\infty}\frac{\alpha D(U+wI)}{m^2 V}
                          &=a\chi_L(a\beta).
 \end{aligned}}                                                     \tag{2}
$$

### 证明

用 $G_x$ 表示共用行，单列协方差 $B/m$。各行的独立噪声可以逐行积分，故
$$
 F_{U+wI}(z)=\mathbb E\prod_x
       \left(\alpha w+\tfrac12|G_x+\sqrt{2z}\,e_1|^2\right)^m .
$$
令 $s_x=G_x/\sqrt2$，按 $z=0$ 的乘子重权后归一。所得密度正比于
$$
    \prod_x(\alpha w+|s_x|^2)^m e^{-m|s_x|^2}
                      \exp\left(-\frac\beta2\sum_{x\sim y}|s_x-s_y|^2\right).
$$
高斯平移及 $B\mathbf1=\mathbf1$ 给出其特征函数
$$
    \left\langle e^{\mathrm i h\sum_x s_x^1}\right\rangle_{m,w}
      =e^{-V h^2/(4m)}
               \frac{F_{U+wI}(-h^2/(4m^2))}{F_{U+wI}(0)}.             \tag{3}
$$
去掉格边后，半径平方密度在 $y>0$ 正比于 $y^{\alpha-1}\exp(m[\log(y+\alpha w)-y])$。括号严格凹，唯一极大点在 $a$；远处可由 $-y/2$ 上界。因而半径平方依概率趋于 $a$，且任意固定线性指数的半径矩一致有界。格边权连续有界且极限归一常数正，故 (3) 在复 $h$ 紧集上一致趋于原球面模型在 $a\beta$ 处、频率 $\sqrt a\,h$ 的特征函数。

有限盒的极限特征函数有正实根。确实恒为一的情形由非零方差排除，偶的有限指数型整函数若无根，由 Hadamard 分解只能为常数。所有根实由 (3) 及 Hurwitz 定理得到。故首根收敛，包括多重根情形。由 (3) 的二次项及首根分别得到 (2)。

### 对重入的意义

若在任意给定正紧温区内，有统一有限常数 $C$ 使上述矩阵对每个固定的 $w$ 和 $a\beta$ 落在此区间时满足以下两式之一，
$$
 \liminf_{m\to\infty}\frac{r_1(U+wI)}{r_1(U)}\ge 1/C,
       \qquad
 \limsup_{m\to\infty}\frac{D(U+wI)}{D(U)}\le C,                         \tag{4}
$$
就排除了重入。常数不能依赖体积。第二式还说明发散集为上区间。确实第二式给 $a\chi_L(a\beta)\le C\chi_L(\beta)$，可用[整盒自旋的极限](../../../ising-to-o-n/work/phase-diagram/loop.md#局部与整盒的磁化方向)。第一式给 $\rho_L(\beta)^2\le C \rho_L(a\beta)^2/a$。同一整盒极限说明 $V\rho_L$ 在有序点有界，在无磁化点趋于无穷。证明时只须看平均自旋的特征函数。它们在复紧集上一致收敛，无磁化时极限为一，有序时为半径 $m_*$ 的均匀球面第一轴特征函数，后者有正实根。于是已经有序的温度右侧均有序。

## 对角噪声的一个主子阵形式

仍取一般传递的 $n$ 阶逐项非负正半定矩阵 $A$，行和一，$n\ge2$。记 $A_-$ 为删除任一指标后的主子阵，定义
$$
        H=\frac{D(A)}{n},\qquad H_-=\frac{D(A_-)}{n-1},\qquad
                       b=\frac{p(A)}{\alpha p(A_-)} .
$$
有 $0<b\le1$。实际上令 $Q$ 为 $p$ 的对数在协方差矩阵上的梯度，$f_i=|X_i|^2/2$。高斯微分给
$$
  v^{\mathsf T}Qv=
  \frac{1}{p(A)}\mathbb E\left[
      (\alpha-1)\sum_i\frac{v_i^2}{f_i}\prod_j f_j+
        \frac12\left|\sum_i v_i\frac{X_i}{f_i}\right|^2\prod_j f_j
                            \right]\ge0 .
$$
分母与对应乘积合并时对角项用 $|X_i|^2=2f_i$，可用多项式恒等式处理退化协方差。故 $n=\operatorname{tr}(AQ)\le\operatorname{tr}Q$。又 $Q_{ii}=\alpha p(A_-)/p(A)$ 是常量，得到 $b\le1$。

对 (1) 用独立噪声微分，每一行的方差导数直接删除相应的平方因子并乘 $\alpha$，于是
$$
   \boxed{\qquad
     -\partial_I\log D(A)=
             \frac{1+(n-1)(1-H_-/H)}{b} .\qquad}                      \tag{5}
$$
特别若 $H_-\le H$，便有 $-\partial_I\log D(A)\ge1$。对于 (4) 只需在 $A=(U+wI)/(1+w)$ 上有
$$
                (n-1)(H_-/H-1)\le1+C b
$$
且 $C$ 对所考察的 $w$ 段和体积一致。这是因为 $D$ 为负一次齐次，(5) 可直接积分。本式仍是待证量。

这里不能把 $H_-\le H$ 直接加强成逐行比较。例如取
$$
   A=\frac16\begin{pmatrix}
       2&2&1&1\\2&2&1&1\\1&1&2&2\\1&1&2&2
          \end{pmatrix},\qquad \alpha=3/2.
$$
它满足本节条件且有非负 Gram 分解。在 $p$ 的置换和中按 $\alpha^{\#\text{圈}}\prod_i A_{i,\pi(i)}$ 取概率。由 (1)，$D$ 是各行 $\mathbb E[1/A_{i,\pi(i)}]/\alpha$ 的和。逐项求和，$p(A)=85/288$，各行读数均为 $124/51$。删除第一行列后 $p(A_-)=5/18$，三行读数依次为 $5/2,9/4,9/4$。第一项严格变大，均值 $7/3$ 则严格变小。

## 任意正对角增量下的大根

不要求传递。取任意有非负 Gram 分解的 $A$，对角正，$D_0$ 为非负对角矩阵。则对每个 $1\le k\le n$，
$$
      \boxed{\qquad
             \sum_{j=n-k+1}^n\sqrt{r_j(A+tD_0)}
                  \quad\text{随 }t\ge0\text{ 不减}.\qquad}              \tag{6}
$$
证明中把每行自旋添一根无随机性的坐标，取值为 $\sqrt{2\alpha(D_0)_{ii}}\,s$。于是
$$
           P(x,s)=F_{A+s^2D_0}(-x^2)
$$
是有共同虚平移 $\mathrm i\sqrt2 x$ 的多项式。将其齐次化后，关于 $x$ 双曲。确实按[球形条件的波算子闭包](../../../ising-to-o-n/work/continuity/cone-heat.md)，初值是各点 Lorentz 二次型的积。高斯作用只用每点的前 $N$ 个坐标，新增坐标不参与微分，故每个非负 Gram 列的空间方向像仍在相应闭球中。也可先把每个 Gram 列添上正的小量，最后取极限。

关于 $x$ 的最大 $k$ 个根之和是 $s$ 的凸函数，理由见[双曲多项式的根和](../../../ising-to-o-n/work/dimer-hit/cubic/charge-pole.md#有限多项式)。这些根都是 $\sqrt{r_j(A+s^2D_0)}$。因函数关于 $s$ 偶，便随 $s\ge0$ 不减。这证明了 (6)。

结论 (6) 给出大根一侧的比较，不能以此代替最小根或倒数和。一般不等权对角增量时连逐根比较都不成立，见[三标记反例](root.md#三个标记已不能全根交错)。对角增量全相同且整图传递时，本文没有得到反例。
