# 外场比较中的同一横向探针

取任意有限无向图上的单位球面模型，整数 $N\ge3$、边耦合 $J_{ij}\ge0$，作用为 $\sum_{i<j}J_{ij}s_i\cdot s_j+\sum_i H_i\cdot s_i$。用 $M_i(H)$ 记均值向量。以下证明一个用两端**未加探针**的核比较加了探针后的响应的估计。它能保留齐次弱场的长距离尾。

## 一　只留一个方向的两端比较

给任意实向量场 $H$，用[标记配对](real-wick.md#被标记的一条路)的核 $K_H^\circ$。有
$$
   M_i(H)=\sum_j K_H^\circ(i,j) H_j,\qquad
   \|\partial_{H_j} M_i(H)\|_{\mathrm{op}}\le K_H^\circ(i,j).
                                                               \tag{1}
$$
第二式是所引文的 (1)。第一式直接沿 $s_i$ 插入腿走到场腿。有限项中配对总把它接到某个 $j$ 的场腿，指定此腿使该点场展开的阶乘降一阶，余下各配对的颜色与球面分母恰为标记核，因普通边传递恒等矩阵。有限图的展开绝对收敛。这里连途中所有坐标都已用作场时也可使用 (1)。有一根公共空轴 $Z$ 时，$K_H^\circ(i,j)=\langle Z_i Z_j\rangle_H$，其中 $Z_i=Z\cdot s_i$。

若两场 $H,H'$ 都落在同一个真子空间，便有
$$
  |M_i(H')-M_i(H)|
     \le\sum_j |H'_j-H_j|\sqrt{K_H^\circ(i,j)K_{H'}^\circ(i,j)}.
                                                               \tag{2}
$$
这把[半圆比较 (4)](../ising-ii/semicircle.md#两个不同背景的点态比较)所需的余维减为一。为完整起见，取垂直于该子空间的单位向量 $Z$，在各点加正高度，走
$$
 L_j(t)=H_j+\frac{1+\tanh(t-\tau_j)}2 (H'_j-H_j)+y_j(t) Z,\quad
 y_j(t)=\frac{|H'_j-H_j|+\epsilon}{2\cosh(t-\tau_j)} .
$$
于是 $|\dot L_j|\le y_j$，由 (1) 有 $|\dot M_i|\le Z\cdot M_i$。高度严格正，例如该点标记对角核的下界可用自旋方差。路径 $M_i$ 在上半空间度量下速度至多一。把 $t=-T,T$ 处的值记为 $p,q$，便有
$$
        |p-q|^2\le 2(Z\cdot p)(Z\cdot q)(\cosh(2T)-1).
$$
亦可用[双曲路径](../periodic-threshold/metric.md#双曲路径)的距离函数直接微分。用 (1) 算两端高度，先送 $T\to\infty$，再送 $\epsilon\downarrow0$，所得右边为
$$
 \left(\sum_j e^{-\tau_j}|H'_j-H_j|K_H^\circ(i,j)\right)
 \left(\sum_j e^{ \tau_j}|H'_j-H_j|K_{H'}^\circ(i,j)\right).
$$
按 Cauchy 等号选各 $\tau_j$ 即得 (2)，零系数由极限处理。

## 二　同时加探针

令 $X,Y$ 是两根正交单位轴，也用 $X_i,Y_i$ 表示分量。对任意实数表 $a$ 写 $K_a(i,j)=\langle Y_iY_j\rangle_{a X}$。给 $f_i\ge0$，$t\in\mathbb R$，写
$$
       L_i=a_i X+t f_i Y,\qquad B_{a,t}=K_L^\circ .
$$
有逐点不等式
$$
       0\le (B_{a,t} f)_j\le (K_a f)_j .                            \tag{3}
$$
事实上当 $t>0$ 时，$u(t)=Y\cdot M_j(L)=t (B_{a,t} f)_j$。由 (1)，$u'(t)\le u(t)/t$。故 $u(t)/t$ 不增，零点值正是右端。反号用对称性。此处 $a$ 不需要非负。

再取一表 $b_i>0$。由 (2) 并对两组端点先后用 Cauchy，
$$
 \boxed{\quad
 \sum_i f_i |M_i(bX+t fY)-M_i(aX+t fY)|
 \le\sum_j|b_j-a_j|\sqrt{(K_a f)_j(K_b f)_j}
 \le\left(\sum_i f_i\right)^{1/2}
       \left(\sum_j\frac{(b_j-a_j)^2}{b_j}(K_a f)_j\right)^{1/2}.
 \quad}                                                            \tag{4}
$$
第一步将 $i$ 求和放入几何平均，再用 (3) 和标记核对称性。这里两端场至多用二维，故 $N=3$ 也够。第二步用 $K_b b=M(bX)\cdot X\le1$。若 $b_j=a_j=0$ 也可把该项读为零。$t=0$ 时可直接只用 (2)，左边的 $f$ 此时是任意非负权。

写 $P_a(t;f)=\log\langle\exp(t\sum_i f_iY_i)\rangle_{a X}$。由 (4) 还有
$$
      |P_b(t;f)-P_a(t;f)|
       \le |t|\left(\sum_i f_i\right)^{1/2}
              \left(\sum_j\frac{(b_j-a_j)^2}{b_j}(K_a f)_j\right)^{1/2}.
                                                               \tag{5}
$$
这里 $f$ 可以随图变化。重要的是右端只需要 $aX$ 的核与 $b$ 的下界，在 $b$ 很小时对应付出逆权。直接对 (5) 两次微分没有依据，应用时先用解析性把一族压强送入极限，再识别二阶导数。

## 三　穷竭

在三维最近邻模型，若 $a_i,b_i$ 在一个正紧区间内，取有限支撑 $f$，则 (4)–(5) 传到自由穷竭的任何共同局部子列，右端用 $aX$ 极限核。因为[加权旋转 (2)](../ising-ii/positive.md#加权旋转)给出固定场下的统一指数尾。紧支探针可直接用有界倾斜传递。两个无限体积局部律其实各自唯一地由自由穷竭选定，即使场随位置变化。用[居中局部极限](../ising-ii/positive.md#居中局部极限)的壳层证明，只需任意两列大盒在逐渐变大的共同内区取相同的 $a_i$，壳上补场及删边的误差只读正下界。小窗加纵向任意实场及非负点积边的试验照旧，恢复该小窗的联合律。这里的选择没有假定任意外界在这种场下给同一极限。
