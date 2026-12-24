# 两个转动平面的差与普通二点的严格幂下界

研究推导，待复核。三维最近邻铁磁单位球面，$N=3,4$，$\beta\in\mathcal D_N$。记
$$
      G(x)=\langle s_0\cdot s_x\rangle_0,\quad
      X_R=\sum_{|x|_\infty\le R} G(x),\quad
      p_* =\frac{27-\sqrt{369}}4,\quad
      a_* =3-p_* =\frac{\sqrt{369}-15}4>1.
$$
零场取偶周期局部极限。一项结论为
$$
   \boxed{\qquad
          \limsup_{R\to\infty} R^{p_*}G(R e_1)>0,\qquad
          \limsup_{R\to\infty} R^{-a_*}X_R>0 .
       \qquad}                                                      \tag{1}
$$
这里 $p_*=1.9476\ldots$。与[近线性尺度的计数](../../../ising-to-o-n/work/periodic-threshold/chord.md)相比，(1) 在无界的尺度列上得到严格幂。没有给出全部大尺度的同一幂下界，也不要求 $\beta$ 在某段连续的发散集内。

方法是在**同一个正场状态**中比较含场轴的转动与完全横向的转动。用两条切向坐标的反射正性，远处只付完全横向的两条普通路径。近处可用磁化平方乘一条路径。切向截断与纵向扭转的长度独立。

## 正场下的两类路径

先在偶环面上，场为 $hX$，$0<h\le1$，$X,Y,Z$ 是互相正交的单位轴。记
$$
       M=\langle X_0\rangle_h,\qquad
       T(x)=\langle Y_0Y_x\rangle_h,\qquad
       \chi=\sum_x T(x)=M/h .
$$
末式是同时转动所有自旋所得的 Ward 公式。$T\ge0$ 且
$$
                   T(x)\le G(x)/N                                   \tag{2}
$$
在有限图上以同一图零场读数为右侧，见[两块圆周比较 (3)](charge.md#两个平面比较)。

以下用 $T_{ij}=T(i-j)$。任取四个位置，允许重复，有
$$
  \begin{aligned}
       0\le \langle (X_iX_k-Z_i Z_k)Y_jY_l\rangle_h
                  &\le M^2 T_{jl},                                  \tag{3}\\
       0\le \langle Z_i Z_k Y_jY_l\rangle_h
                  &\le \left(\sqrt{T_{ik} T_{jl}}+
                                 \sqrt{T_{il} T_{jk}}\right)^2 .     \tag{4}
  \end{aligned}
$$
证明 (3) 时，给定 $X,Z$ 平面的整张半径表。第一块中 $X_i X_k-Z_i Z_k$ 的条件均值是半径积乘和角余弦的均值，非负且随各半径增加。第二块中 $Y_j Y_l$ 的条件均值非负且随各半径减少。两块条件独立，半径表满足 FKG，证明同 (2)。故左边至多为两均值之积。用[同号开链上界 (3)](../../../ising-to-o-n/work/phase-diagram/slot.md#三不同开链的全阶比较)给第一项上界 $M^2$，即得 (3)。

对 (4)，在现有的 $X$ 场外加任意实 $t f$ 沿 $Z$ 的场。$Y$ 始终是无场轴。因此
$$
           \langle Y_iY_j\rangle_{h,t}
                    -\operatorname{Cov}_{h,t}(Z_i,Z_j)\ge0
$$
由[留一根轴的协方差支配](../../../ising-to-o-n/work/continuity/last-axis.md#两个比较)成立。在 $t=0$ 取等，作二阶微分，按 $Y,Z$ 两轴的旋转不变性分解四阶张量。于是[四腿比较 (1)–(2)](../../../ising-to-o-n/work/continuity/cut.md#两个交叉配对)逐字成立，以 $i,j$ 为固定两端、$k,l$ 为变化腿即得 (4)。两种配对分别非负直接按两色符号条件化即可。此步也可用于 $N\ge5$。

## 单个频率

设 $e=e_1$，对一对轴 $A,B$ 写
$$
 \begin{aligned}
    J_x^{AB}&=\beta(A_x B_{x+e}-B_x A_{x+e}),\\
    C_{AB}(x)&=\langle J_0^{AB}J_x^{AB}\rangle_h,\qquad
    B_{AB}=\beta\langle A_0 A_e+B_0B_e\rangle_h .
 \end{aligned}
$$
沿第一格轴取非零周期频率 $k$，令 $\widehat C(k)=\sum_x C(x)\cos(kx_1)$，同样定义 $\widehat T(k)$。有
$$
 \begin{aligned}
    B_{XY}-\widehat C_{XY}(k)
                  &= \frac{h^2}{2-2\cos k}(\chi-\widehat T(k)),\\
    B_{ZY}-\widehat C_{ZY}(k)&=0 .
 \end{aligned}                                                       \tag{5}
$$
事实上，令每点场方向在 $X,Y$ 平面转过角 $t\phi_x$，其中 $\phi$ 只依赖第一坐标。对数配分在零角的负二阶导数为
$$
         hM\sum_x\phi_x^2-h^2\sum_{x,y}\phi_x T(x-y)\phi_y .
$$
改用局部旋转变量，导数同样是
$$
           B_{XY}\sum_x(\phi_x-\phi_{x+e})^2
                -\left\langle\left(\sum_x
                     (\phi_x-\phi_{x+e})J_x^{XY}\right)^2\right\rangle_h .
$$
单条角流的均值为零。对余弦及正弦模式相加再除体积和频率乘子，得 (5) 首式。若转动在 $Z,Y$ 平面，原场不受影响，得到次式。

置 $U(x)=T(x)+T(x+e)+T(x-e)$，由 (3)–(4) 逐项有
$$
 \begin{aligned}
    |B_{XY}-B_{ZY}|&\le C M^2,\\
    |C_{XY}(x)-C_{ZY}(x)|&\le C M^2 U(x),\\
    |C_{ZY}(x)|&\le C U(x)^2 .
 \end{aligned}                                                       \tag{6}
$$
首式仍只用两枚同号腿。以下常数在正紧逆温区间统一。

## 两根切向坐标的截断

取 $1\le n<L/2$，$L$ 为环面边长，令
$$
      w_n(j)=(1-|j|/n)_+,\qquad W_n(x)=w_n(x_2)w_n(x_3)
$$
其中绝对值用周期距离。对任一上述角流有
$$
      \sum_x(1-W_n(x))C_{AB}(x)\cos(kx_1)\ge0.                      \tag{7}
$$
确实 $w_n$ 是长度 $n$ 区间指标的归一自卷积，自身非负且 Fourier 变换也非负。按
$$
       1-W_n=(1-w_n(x_2))+w_n(x_2)(1-w_n(x_3))
$$
拆开。第一项固定 $x_2$ 后，余和非负。取第二坐标为时间，角流两端在同一时层，反射不改变其符号。在时层上对 $J_x^{AB}$ 沿第一坐标以 $e^{\mathrm i k x_1}$ 加权，沿第三坐标等权求和，与所给距离处同一读数的复共轭相乘。期望非负，由层转移算子正性，亦可直接反射。除以单层体积即是所需余和。第二项改用第三坐标为时间，并在第二坐标按 $w_n$ 的非负 Fourier 系数叠加各频率，同样成立。正场逐点权分成相等两半即保持层转移正性。

从 (5) 的两式相减。对近处用 (6) 的差，远处只丢掉带负号的 $XY$ 角流项，由 (7) 合法。得到
$$
    \frac{h^2}{2-2\cos k}\sum_x(1-\cos(kx_1))T(x)
     \le C\left[M^2\left(1+\sum_x W_n(x)T(x)\right)
                   + \sum_x (1-W_n(x))T(x)^2\right].               \tag{8}
$$
这里 $W_n$ 与第一坐标无关，故 $U,U^2$ 的三个平移都可换回 $T,T^2$。

## 正场二阶距离矩

固定 $h>0$。在 (8) 取 $k=2\pi/L$，左边至少为 $c h^2\sum_x |x_1|^2 T(x)$。右边先取 $n=1$，用 $\chi=M/h\le1/h$ 及 $T\le1$，得到一致于 $L$ 的距离二次矩界，另两根坐标也可交换。因此沿任一周期聚点，$T$ 的总和仍为 $M/h$，且 (8) 的右端对固定 $n$ 可取极限。用 Fatou，得
$$
 \boxed{\quad
     h^2\sum_x |x|_\infty^2 T(x)
     \le C\left[
        M^2\left(1+\sum_{|x_2|,|x_3|\le n}T(x)\right)
            +\sum_x\min(1,|x|_\infty/n)T(x)^2\right].
        \quad}                                                      \tag{9}
$$
特别地，即使不估计零场核在每个尺度的衰减，也能对 (9) 的右端只使用当前场强的 $T$。用 $T$ 作上界时保留了场轴方向任意长距离的贡献。

## 指数计算

若零场在全格有 $G(x)\le C(1+|x|_\infty)^{-p}$，其中 $3/2<p<2$，由 (2) 得
$$
    \sum_{|x_2|,|x_3|\le n} T(x) \le C' n^{3-p},\qquad
    \sum_x\min(1,|x|_\infty/n) T(x)^2\le C' n^{3-2p}.
$$
前一条在 $|x_1|>n$ 用 $n^2\sum_{j>n}j^{-p}$，后一条的内部和用 $n^{-1}\sum_{j\le n}j^{3-2p}$。若 $G$ 的假设为小量，两处也都可用小量。

假定 $\beta\in\mathcal D_N$，则 $\chi\to\infty$，由[弱场下界](average.md)即可。已有序时 (1) 直接成立，故设 $M\to0$。取
$$
           R=\lfloor c\chi^{1/(3-p)}\rfloor,\qquad
           n=\lceil M^{-2/p}\rceil .
$$
$c$ 充分小使 $Q_R$ 内的 $T$ 和至多为 $\chi/2$。因此 (9) 给出
$$
       \frac{M^2}{\chi}\chi^{2/(3-p)}
           \le C M^2 M^{-2(3-p)/p},\qquad
       \chi^{(p-1)/(3-p)}M^{2(3-p)/p}\le C .                          \tag{10}
$$
若 $G(x)=o(|x|_\infty^{-p})$，第二式左端趋零。另一方面 $M\ge c h^{5/11}$ 等价于 $M\ge c'\chi^{-5/6}$，故在
$$
        \frac{p-1}{3-p}-\frac{5(3-p)}{3p}\ge0
$$
时不可能趋零。等式的较小根即 $p_*$。

由[反射位置与局部平均 (3)](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)，
$G(x)\le G(|x|_\infty e_1)$ 且 $R^3 G(R e_1)\le C X_R$。这把 $p=p_*$ 时的不可能结论转成 (1)。更一般地，若已知 $M\ge c h^{1/(1+s)}$，同一计算给出的等号条件为
$$
                    s p(p-1)=2(3-p)^2 .
$$

本证明依赖 (2) 和 (3) 的两个半径比较。较高分量上没有直接使用这些比较。完全横向的 (4) 与切向截断 (7) 则对每个 $N\ge3$ 仍然成立。
