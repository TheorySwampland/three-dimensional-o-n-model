# 越过四阶尺度的指定次数及分色矩张量

**研究推导，待复核。** 用[大实场的中心矩](beyond.md)及[余模的严格阶乘系数](remainder.md)，直接按每组落在余空间的腿数展开。这样可以在不重号概率趋零时作相对比较，并同时指定各组的次数。[固定极点范围的整数极限](../harmonic/total.md)及[单组任意次数的比较](../harmonic/scale.md)是此前范围内的相关结论。

## 结论

三维最近邻零场球面，固定有限 $N\ge3$，按[统一高模矩](band.md#结论)取偶周期磁化率端点的周期热力学极限、W、可积二荷纪录及共同谱子列。仍用 $Y,K,v,P,\eta$，$M=v^\top Y$，$P=I-vv^\top$。记 $Y^{\rm G}$ 为协方差 $K\otimes I_N$ 的中心高斯，在零场写
$$
             p_m=\frac{\mathbb E(M^1)^{2m}}{(2m-1)!!},
            \qquad B_k(m)=\frac{\Gamma(m+k/2)}{\Gamma(k/2)m!}.
$$
$p_0=1$，$p_m$ 是[不重号概率](../largefield/remainder.md#停在第-m-条桥)。取任意不交非空颜色组 $A_i$，每组有 $k_i$ 个颜色。允许全部用尽。令
$$
  T_{\mathbf m}=\mathbb E\bigotimes_i (Y^{A_i})^{\otimes 2m_i},\qquad
  T^{\rm G}_{\mathbf m}=\mathbb E\bigotimes_i
                         ((Y^{\rm G})^{A_i})^{\otimes 2m_i}.
$$
这里 $m_i$ 是任意非负整数，$m=\sum_i m_i$。存在 $c>0$ 使在 $m\le\eta^{-2-c}$ 上一致有
$$
 \boxed{\quad
   \frac{\|T_{\mathbf m}/p_m-T^{\rm G}_{\mathbf m}\|_{\rm HS}^2}
        {\prod_i (2m_i)!\,B_{k_i}(m_i)}\longrightarrow0 .
       \quad}                                                       \tag{1}
$$
高斯张量的平方范数除以上述分母一致在正的常数之间。特别两份独立层的重叠
$W_i=\langle Y^{A_i},(Y')^{A_i}\rangle$ 满足
$$
     \frac{\mathbb E\prod_i W_i^{2m_i}}
               {p_m^2\,\mathbb E\prod_i (W_i^{\rm G})^{2m_i}}
                                  \longrightarrow1 .               \tag{2}
$$
次数在此范围内可使 $p_m$ 趋零。以下也把高斯与实际层直接配对。

## 单层的径向因子

对整数 $n\ge0$ 定义 $p(n)=\mathbb E|M^1|^n/\mathbb E|Z|^n$，$Z$ 为标准实高斯，故 $p(2m)=p_m$。定义
$$
   l(s)=e^{-s/2}\langle e^{\sqrt s\,M^1}\rangle,\qquad s\ge0 .
$$
取 $c$ 足够小，使 $n\le 2\eta^{-2-c}$ 时 $|h|=\sqrt n$ 在[换中心的区间](beyond.md#高阶及均值)及[严格阶乘系数](remainder.md#结论)的范围内，且 $2\eta^{-2-c}\le 2\eta^{-21/10}$。则
$$
       p(n)/l(n)\longrightarrow1\quad\text{一致},\qquad
          0\le-(\log l)'(s)\le s\,\eta^4/4 .                        \tag{3}
$$
后式直接由主窗根乘积。为证首式，以 $s=n$，对 $n>0$ 取正半轴上的幂，先换到 $\sqrt n$ 的实场。原幂与该场的似然之比除去常数后，是对 $x=M^1-\sqrt n$ 取
$$
        b_n(x)=\left(1+\frac{x}{\sqrt n}\right)_+^n e^{-\sqrt n x},
               \qquad 0\le b_n\le1 .
$$
$q_+=\max(q,0)$，取 $b_0=1$。与高斯作同样换场相比，恰有
$$
          p(n)=l(n)
              \frac{\mathbb E_{\sqrt n e_1} b_n(M^1-\sqrt n)}
                   {\mathbb E b_n(Z)}.
$$
$n\to\infty$ 时 $b_n$ 在紧集上一致趋于 $e^{-x^2/2}$，由[线性预报居中](beyond.md#高阶及均值)的高斯极限即得 (3)。有界的 $n$ 固定后同理。因而若 $n=2m-j$，
$$
      p(n)/p_m\le C e^{C\eta^4 m j},\qquad
                p(2m-j)/p_m\to1\quad(j\text{ 固定}).              \tag{4}
$$

## 同时保留多组的主模方向

给定各整数 $0\le n_i\le2m_i$，$n=\sum_i n_i$。记 $M_i=M^{A_i}$。按 $\prod_i |M_i|^{n_i}$ 倾斜归一，零次幂取一。归一常数是匹配高斯的相应值乘 $p(n)$，因为整根 $M$ 旋转不变，按总半径及方向分解即可。

这份归一律可如下生成。先在各组固定一根单位向量 $e_i$，改为按
$\prod_{i:n_i>0}(e_i\cdot M_i)_+^{n_i}$ 倾斜归一。随后在每组用独立 Haar 旋转，作用到该组的全部格点。这显然恢复原先的径向倾斜。在加 Haar 旋转之前，用
$$
                  h=\sum_i\sqrt{n_i}\,e_i
$$
的主场作参考，密度正比于
$\prod_i b_{n_i}(e_i\cdot M_i-\sqrt{n_i})$。特别这份密度有常数上界。事实上按[整张高斯中心矩](beyond.md#高阶及均值)，$M-h$ 与任意固定组余模式读数联合趋于对应的独立高斯。余模式可先取固定有限个有正极限特征值的空间本征方向及所有颜色。二阶和各固定高阶矩均收敛，故可用矩确定性。对各 $n_i$ 取趋于无穷或固定的子列，各因子有界、极限乘积均值严格正。此论证对高斯层也直接适用。

为保留旋转后的实际方向，在上述正半轴幂律下先逐组把 $M_i/|M_i|$ 转回 $e_i$，也对余模作同一旋转。称转完的余列为 $\widetilde Y$。选用在 $e_i$ 邻域连续、在球面上除 $-e_i$ 外连续的正交变换，一维用符号。在零向量处任取。最后再作独立 Haar 旋转 $O_i$，得到
$$
              M_i=|M_i|\Theta_i,\quad
             \Theta_i=O_i e_i,\qquad
            (PY)^{A_i}=O_i\widetilde Y^{A_i}.
$$
因 Haar 律右不变，该生成仍准确。每个 $n_i\to\infty$ 时转回前的方向依概率趋于 $e_i$。有界的 $n_i$ 则按有界密度换权后的高斯主模取方向，维数大于一时落在例外方向的极限概率为零。由主模与余模的极限独立及余模的颜色旋转不变性，$\widetilde Y$ 的各固定组余模仍有匹配高斯极限。

取两份独立层，各自可真可高斯，采用相同的 $\mathbf n$。有以下两条估计，允许在最后的 $O_i,O'_i$ 上任取确定值。记
$$
             B_i=\langle O_i\widetilde Y^{A_i},
                                 O'_i(\widetilde Y')^{A_i}\rangle .
$$

1. 各固定阶的 $B_i$ 联合矩与都取高斯层所得的值之差趋零，对确定的旋转一致。确实先截到有限个余模式，使用刚才的联合极限。两份列在转回前都有上述有界密度，而在参考主场下，余列的二阶矩在平方和范数趋于 $P K P$ 逐色直和。这用[协方差和均值](beyond.md#高阶及均值)。故被截去的余模重叠在二阶趋零，用[平方谱尾](../largefield/pressure.md#初始强场的重叠)及独立两列的迹乘积。转回时可以先保留每两个单色的重叠，旋转只取有界线性组合。再用下一条的高矩截尾即可。
2. 对所有 $0\le j\le 2m$，
   $$
                    \mathbb E\left(\sum_i|B_i|\right)^j
                                      \le C(1-c_0)^j j!            \tag{5}
   $$
   其中 $c_0>0$。确实把绝对值和写成各组另取一个符号后的和的最大值。转回与最后的旋转都是颜色收缩，逐组的符号选择也可收入同一个收缩。由[去掉主模的严格系数](remainder.md#结论)中对颜色收缩取上确界的版本及有界密度即得。

## 余腿数求和

对每种配对，令 $d=0,1,2$ 为两份中实际层的个数，先将重叠 $\prod_i W_i^{2m_i}$ 的期望除以
$p_m^d\prod_i J_{k_i}(2m_i)$，其中
$$
     J_k(r)=\mathbb E|\langle Z_k,Z_k'\rangle|^r
       =\frac{2^r\Gamma((1+r)/2)\Gamma((k+r)/2)}
               {\sqrt\pi\Gamma(k/2)}
$$
用两份独立标准 $k$ 维高斯。$J_k(2m)=(2m)! B_k(m)$，
$J_k(r)/r!\asymp(1+r)^{k/2-1}$ 对整数 $r\ge0$ 成立。

逐组写 $W_i=\langle M_i,M'_i\rangle+B_i$，按各组取 $j_i$ 份余腿展开。记 $n_i=2m_i-j_i$，$j=\sum_i j_i$。按上一节的两份径向倾斜及独立旋转，归一后的该项恰为
$$
 \left(\frac{p(2m-j)}{p_m}\right)^d
   \left[\prod_i
     \frac{J_{k_i}(n_i)/n_i!}{J_{k_i}(2m_i)/(2m_i)!}\right]
     \mathbb E^*\left[
        \prod_i\operatorname{sgn}(\Theta_i\cdot\Theta'_i)^{n_i}
                       \frac{B_i^{j_i}}{j_i!}\right].                \tag{6}
$$
$\mathbb E^*$ 只在最后的独立旋转上额外按
$\prod_i|\Theta_i\cdot\Theta'_i|^{n_i}$ 归一换权。确实每份径向质量先拿到 $p(2m-j)$ 或一，再与绝对角矩一起给出 $J_{k_i}(n_i)$。故这里没有按球面的一个缩小角域另付多项式损失。

对于固定 $j_i$，由 (4) 及上节第一条，(6) 与 $d=0$ 时的值之差趋零。这里允许旋转的权随次数变化，因对任意确定旋转的误差一致。对于尾部，中括号至多为 $C(1+j)^{C_N}$，并且
$$
          \left|\prod_i B_i^{j_i}/j_i!\right|
                         \le (\sum_i |B_i|)^j/j!.
$$
由 (4)、(5)，每项至多为 $C(1+j)^{C_N}e^{C\eta^4 m j}(1-c_0)^j$。总次数 $j$ 的项数至多 $(1+j)^N$，而 $\eta^4m=o(1)$，故尾部一致可和。于是三种配对给出相同主项。

在高斯层上，主模和余模独立，展开式中非零项均非负，保留零枚余腿即得归一后下界一；上界由刚才的求和给出。因而上述比较已证 (2)。将 $d=2,1,0$ 的归一重叠矩以 $1,-2,1$ 合并，左侧就是 (1)。证明沿任意允许的次数列均成立，故为一致结论。
