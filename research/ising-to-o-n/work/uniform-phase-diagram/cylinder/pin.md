# 用单层场隔开两端的角度输运

三维最近邻单位圆铁磁，固定 $\beta>0$ 及自发磁化 $m>0$。取[面积时间尺度](chord.md)的偶周期截面，边长 $L$，面积 $A=L^2$。选定 $s<0<t$。记 $\Lambda_r$ 为第 $\lfloor Ar\rfloor$ 层，$S_i=(S_i^1,S_i^2)$ 为自旋，$\bar S_r$ 是相应层均值。取
$$
 e=(1,1)/\sqrt2,\qquad e^\perp=(-1,1)/\sqrt2,\qquad
 Y_i=e^\perp\cdot S_i,\qquad
 h_i=A^{-1}\big(\mathbf1_{\Lambda_s}(i)+H\mathbf1_{\Lambda_0}(i)
                                      +\mathbf1_{\Lambda_t}(i)\big).
$$
指数增加 $\sum_i h_i e\cdot S_i$。以下为研究推导，待复核。

## 目标

在无穷长的平稳柱上用这三个有限层重权。要证
$$
       \boxed{\qquad
        \lim_{H\to\infty}\limsup_{L\to\infty}
                   \mathbb E_h[\bar Y_s\bar Y_t]=0
                \qquad(H=2^{4k},\ k\in\mathbb N).
              \qquad}                                                \tag{1}
$$
这将排除[开路在内部整段消失](interval.md)。本页给出一个对每个有限柱成立的局部化公式，接着估计[电阻](resistance.md)和[电流](potential.md)，最后作[尺度选择](memory.md)。分开两根符号时取的方向使两种符号都受正场。

有限柱用充分远的两个自由端。取 $L\to\infty$ 时，可固定一个大常数 $D>|s|+t+10$，要求在 $[-DA,DA]$ 内全部自旋的零场边缘密度比相对于无穷长柱在 $1\pm o(1)$ 内。确实固定截面先由正紧转移得两端向量在归一化后的 $L^2$ 收敛，再走一步得到一致收敛，真空首向量严格正且连续。因此可对每个 $L$ 作此选择，重权后同一区域边缘密度比仍趋于一。以下有限图计算在整张图上进行。

## 一　两个端点概率

写 $S_i^1=a_i\sigma_i,\ S_i^2=b_i\tau_i$，其中 $a_i=\cos\alpha_i,\ b_i=\sin\alpha_i,\ \alpha_i\in[0,\pi/2]$。给定全部 $\alpha$，两种符号是独立的铁磁 Ising。用 $\mu$ 表示场 $h$ 下角表 $\alpha$ 的边缘，置
$$
 M_i=\mathbb E_h(\sigma_i\mid\alpha),\quad
 N_i=\mathbb E_h(\tau_i\mid\alpha),\quad
 x_i=a_i M_i,\quad y_i=b_i N_i,\quad v_i=M_iN_i .
$$
$N_i$ 在本页只指第二符号均值。记
$$
     A_{ij}=\beta\mathbf1_{\{i\sim j\}}y_i x_j,\quad
     c_{ij}=A_{ij}+A_{ji},\qquad
     q_i=h_i y_i/\sqrt2,\quad q'_i=h_i x_i/\sqrt2 .
$$
用[互伴随输运 (1)–(3)](../../continuity/scalar-variance/adjoint.md)。第一色的标记终点取落在 $\Lambda_t$ 的条件概率 $u_i$，第二色取落在 $\Lambda_s$ 的条件概率 $z_i$。二者都在 $[0,1]$。记 $\partial_i=\partial_{\alpha_i}$，则
$$
 \begin{aligned}
   (Bu)_i&=-v_i\partial_i u_i+\sum_j A_{ij}(u_i-u_j)+q_i u_i
                   =q_i\mathbf1_{\Lambda_t}(i),\\
   (B'z)_i&=v_i\partial_i z_i+\sum_j A_{ji}(z_i-z_j)+q'_i z_i
                   =q'_i\mathbf1_{\Lambda_s}(i).
 \end{aligned}                                                       \tag{2}
$$
$B'$ 是 $B$ 关于格点计数乘 $\mu$ 的伴随。[空轴读数 (1)](../../continuity/scalar-variance/transport.md#结论)给出
$$
 \begin{aligned}
  0\le\gamma
    &=\tfrac12\mathbb E_h[\bar Y_s\bar Y_t]
       =\mu\sum_{i\in\Lambda_t}q_i z_i
       =\mu\sum_{i\in\Lambda_s}q'_i u_i ,\\
  \mu\mathcal E
    &\le C,\qquad
  \mathcal E=\sum_{\{i,j\}:i\sim j}
         c_{ij}\big[(u_i-u_j)^2+(z_i-z_j)^2\big],\\
   \mu\, A^{-1}\sum_{i\in\Lambda_0}
                  (x_i+y_i)(u_i^2+z_i^2)&\le C/H .
 \end{aligned}                                                       \tag{3}
$$
后两式用 (2) 的对称部，右端只在两张总强度为一的层上取值。

原文取处处正场。此处可先在所有点给两色补相同小正场。固定有限图上，开角域中各点通过正强度路连到三个场层，故分母 $M_i,N_i$ 严格正。[标记核的有限展开](../../continuity/scalar-variance/transport.md)给出逐点收敛。对 (3) 和下面乘有界光滑截断后的积分式，可在导数已经移到截断上的形式取极限，全部概率都在 $[0,1]$ 内。

## 二　单调事件的导数只付一次

取一份关于全体 $\alpha_i$ 递增的事件 $G_+$ 和一份递减的事件 $G_-$，记 $G=G_+\cap G_-$。对任一单调的光滑函数 $0\le g\le1$，由 $B1=q,\ B'1=q'$ 得
$$
 \begin{aligned}
    \mu\sum_i v_i|\partial_i g|
       &=\left|\mu\sum_i(q_i-q'_i)g\right|\\
       &\le C(H+2)\mu(1-g) .
 \end{aligned}                                                       \tag{4}
$$
第二步用了常数一代入时带符号和为零。对乘积 $g=g_+g_-$，左端至多为两个单调因子的相应上界之和。可用逐坐标延拓成单调函数后作正卷积，几乎处处逼近事件指标。角表有 Lebesgue 密度，所以仅在取有界项的极限时才替换成指标。

取位于两端间的连续 $l$ 道时间割，首道起层为 $j_0$。记其全部正向边起点组成的区域为 $R$，每个 $i\in R$ 的下一层同址点为 $i^+$。取逐层剖面 $f$ 在左侧为零、右侧为一，在这些边上增量为 $1/l$。以 $B(fg u)$ 和 $z$ 配对，右端 $B'z$ 的支撑上 $f=0$。乘积公式给
$$
       0=\mu\sum_{i\in\Lambda_t} g q_i z_i
          +\mu\sum_{ij}g A_{ij}z_i(f_i-f_j)u_j
          -\mu\sum_i f_i u_i z_i v_i\partial_i g .
$$
按 (4) 传至事件，得到
$$
  \boxed{\quad
    \gamma\le C(H+2)\mu(G^c)
       +\frac1l\left|\mu\!\left[
             \mathbf1_G\sum_{i\in R}
              (A_{i i^+}z_i u_{i^+}-A_{i^+ i}z_{i^+}u_i)
                            \right]\right| .
         \quad}                                                      \tag{5}
$$
尤其这里可以使用读全图的单调条件。若对不良事件直接估计边和，可能多付一项截面积。

## 三　剩下的一项是实际电流

记 $w_i=u_i z_i$，令
$$
    J_i=\beta(S_i^2 S_{i^+}^1-S_i^1 S_{i^+}^2).
$$
给定角表后 $\mathbb E_h[J_i\mid\alpha]=A_{i i^+}-A_{i^+ i}$。把 (5) 中括号的单点项减去这个条件均值乘 $w_i$，其绝对值至多为
$$
        c_{i i^+}\big(z_i |u_{i^+}-u_i|+u_i |z_{i^+}-z_i|\big).
$$
从而令 $\mathcal E_R$ 为 (3) 中只计 $R$ 及邻近固定层内外边的和，$\operatorname{av}_R$ 表示空间平均，有
$$
 \boxed{\begin{split}
     \gamma\le{}& C(H+2)\mu(G^c)
           +\frac1l\left|\mathbb E_h\!\left[
                 \mathbf1_G\sum_{i\in R} J_i w_i\right]\right|\\
        &+C\sqrt{\mu\mathcal E_R}\,
             \left(\frac A l\,
                \mu[\mathbf1_G\operatorname{av}_R(u^2+z^2)]\right)^{1/2}.
 \end{split}}                                                       \tag{6}
$$
此处 $R$ 有 $Al$ 个点。真实电流的系数可以随机并依赖整张角表。后面先在样本上作空间分部求和，再作概率估计。
