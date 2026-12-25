# 开迹用箭的反向缺额与无场角流

研究推导，待复核。有限铁磁球面图，$N\ge3$，键强 $0\le J_e\le J_*$，场 $h_i X_i$，$h_i\ge0$。记 $M_i=\mu X_i$，$K_{ij}=\mu(Y_iY_j)$，$Y$ 横向，写
$$
          {\cal D}(f)=\frac12\sum_{i,j}
                      h_i h_j K_{ij}(f_i-f_j)^2
$$
其中点表 $f$ 实，和按有序对。沿用[条件开图](../thermal/route.md#条件图与结论)的 $H$ 及保留箭数 $a_{ij}$，即从场出发又回到场的开迹上的普通箭数。

## 按任意一份拆圈上估

对每条无向边消去可配成正反两支的保留箭，记消去的对数和余下的有向净量为
$$
          u_e=\min(a_{ij},a_{ji}),\qquad
          d_{ij}=a_{ij}-a_{ji} .
$$
剩余箭头按方向组成整数环流。对每份 $H$，任取一种将这些箭头拆成有向简单圈的方法，允许相同的圈出现多次。$f_\gamma$ 表示在该圈顶点上的算术平均。则
$$
   \boxed{\quad
      2{\cal D}(f)
        \le \mathbb E\left[
              \sum_{e=ij} u_e(f_i-f_j)^2
                 + 2\sum_\gamma\sum_{i\in\gamma}(f_i-f_\gamma)^2
                    \right].
        \quad}                                                       \tag{1}
$$
可在看见 $H,f$ 后优化拆法。第二项允许按直径付费，无须直接使用圈长平方。

确实在保留图上写 $B_0$ 为场边重数对角阵，$L$ 为删去场点的有向 Laplace，$S=(L+L^{\mathsf T})/2$，$B=(L-L^{\mathsf T})/2$。一切矩阵只放在保留点上，[有向调和上界 (3)](../thermal/route.md#条件图与结论)中取原表 $f$，得
$$
   2{\cal D}(f)\le\mathbb E[
        f^{\mathsf T}(S-B_0) f+(B f)^{\mathsf T}S^{-1} B f].
$$
这里
$$
  \begin{aligned}
        f^{\mathsf T}(S-B_0) f
             &=\sum_e u_e(f_i-f_j)^2+
                     \tfrac12\sum_\gamma\sum_{i\to j\in\gamma}
                                                      (f_i-f_j)^2,\\
        v^{\mathsf T}Bf
             &=-\tfrac12\sum_\gamma\sum_{i\to j\in\gamma}
                        (v_i-v_j)(f_i+f_j-2f_\gamma) .
  \end{aligned}
$$
第二式仅用圈上首尾相消。对它用 Cauchy，含 $v$ 的一份平方和带系数 $1/2$，至多是 $v^{\mathsf T}S v$。剩下一份平方和带同一系数，与首行的圈项相加即给 (1)。

## 把余下的箭头解作一个条件均值

在原模型中另取 $Z$ 与 $X,Y$ 垂直。给定 $Y,Z$ 平面外的坐标，余下是半径 $r_i^\perp$ 的零场圆周。对每条边指定一个参考方向，令 $W_e$ 为这个圆周的 Fourier 整数流。它与 $H$ 有一种联合律，使
$$
      \boxed{\qquad
          \mathbb E[W_{ij}\mid H]=\tfrac12 d_{ij}.
            \qquad}                                                  \tag{2}
$$
这里 $H$ 包括场边及普通边上保留箭的编号，不包括已染在未保留圈上的颜色。可再给定内三轴外的其余坐标及全部重数、普通点的实际双射。

证明使用[两色箭图](../thermal/spinor.md#两种颜色和一枚箭的记号)。按图取闭圈独立公平色，所有开迹为正色。在每条普通边取正色箭的净通过数。在每条边的所有箭中，正反向支数相等，所以在该边闭圈箭的净量为 $-d_{ij}$。按颜色平均即得 (2) 的右侧。

核对该净通过数的边缘律。给内三轴的单位自旋量 $v_i$ 取相位，使 $v_{i,+}$ 的相位读为圆周变量，$v_{i,-}$ 为非负实，必要时反转圆周角的约定。在普通边的两因子中，每份正向正色箭带相位差，反向正色箭带相反的相位差，负色不带。逐点积分只留下正色守恒。也可在每条普通边把正色相位差再加一个独立实参数，记全部净量的联合特征函数。先求和普通边重数时，得到的正是原指数中 $Y,Z$ 平面逐边加相应角差的配分比。场只用正色，且同一场副本的出入箭相位相消。给定内三轴外的坐标以及 $X$ 的读数，剩余的角积分就是上述条件圆周。因此该联合构造的净量可以用 $W$ 表示。

对任意确定边表 $g$，置
$$
       {\cal R}(g)=\inf_\phi \sum_{e=ij}
                           (g_e+\phi_j-\phi_i)^2 .
$$
为此处定义忽略零强度边。则
$$
   \boxed{\quad
    \mathbb E\exp\big(t\textstyle\sum_e g_e d_e/2\big)
       \le
       \exp\Big(J_*\sum_{e=ij}
                     [\cosh(t(g_e+\phi_j-\phi_i))-1]\Big)
         \qquad(t\in\mathbb R)
    \quad}                                                          \tag{3}
$$
对每份实势 $\phi$ 成立。由 (2) 和 Jensen 先换为 $W$，流守恒允许加梯度。再将角场移到纯虚处，逐项取模，角作用的实部增加至多为右端指数，因 $r_i^\perp\le1$。各有限图的展开绝对收敛。

令 $g$ 为单边 $e$ 上的一，记 $R_e={\cal R}(g)$，则有
$$
    \boxed{\quad
        \mathbb E|d_e|
           \le C\min\{J_e(M_i+M_j),\exp(-c/R_e)\}.
        \quad}                                                      \tag{4}
$$
在 $R_e=0$ 时按零读取第二项。第一项是[开图的一次项 (4)](../thermal/route.md#条件图与结论)所用的逐边期望
$\mathbb E(a_{ij}+a_{ji})\le 2J_e(M_i+M_j)$。
为得第二项，取平方和最小的代表 $q=g+\nabla\phi$。它是散度为零的投影，故 $q_e=\sum_b q_b^2=R_e$。余边组成一份电势流，在两端的净量相反，绝对值都是 $R_e$。按电势水平割开，每条过割边的电流符号相同，总量至多 $R_e$，故每条边都有 $|q_b|\le R_e$。若 $R_e>0$，在 (3) 取 $t=\epsilon/R_e$，小常数 $\epsilon>0$ 只依赖 $J_*$。于是右端至多 $\exp(C J_*\epsilon^2/R_e)$。因 $d_e$ 是整数，在两种符号上对正整数尾求和便得第二项。若 $R_e=0$，净量直接为零。

## 稀少的独立回路

写 $\ell_e$ 为包含 $e$ 的最长简单圈的长度，若没有圈取零。对所有满足
$$
           \ell_e\le C_0 R_e^{-b}\quad(R_e>0)                      \tag{5}
$$
的图，$C_0,b>0$ 固定，任意 $0<\epsilon<1$ 均有
$$
     \boxed{\quad
         {\cal D}(f)\le C_\epsilon
             \sum_{e=ij} [J_e(M_i+M_j)]^{1-\epsilon}(f_i-f_j)^2 .
         \quad}                                                     \tag{6}
$$
事实上 (1) 中每个圈上的方差可用圈长平方乘该圈的边差平方和。在 $e$ 处的总系数至多 $u_e+2\ell_e^2 |d_e|$。将 (4) 的两项按 $1-\epsilon,\epsilon$ 插值，由 (5) 即得。保留对数也可将 $x^{1-\epsilon}$ 换成 $x(1+|\log x|)^{2b}$，在 $x=0$ 取零。这只须将 (4) 的两项按 $1/R_e$ 是否大于 $C(1+|\log x|)$ 分开。

例如每条边至多属于一个简单圈时，若该圈长 $\ell$，则 $R_e=1/\ell$。这是因单位圈流彼此正交且张成整个散度零空间，故可取 $b=C_0=1$。无论图中有多少这样的圈，或在圈的点上又接多少树，常数仅依赖 $J_*,\epsilon$。

## 立方环面的未决部分

对三维最近邻立方环面，(5) 不成立。取齐次场 $h>0$，定义
$$
    Y_L(h)=L^{-3}\mathbb E\inf_{\text{拆圈}}
               \sum_\gamma |\gamma|\,\operatorname{diam}(\gamma)^2,
$$
直径用周期距离。则全格的[正场角响应](balance.md)满足
$$
            D(h)\le C\big(M(h)+\liminf_{L\to\infty}Y_L(h)\big).     \tag{7}
$$
确实在 (1) 轮流取三根格轴的最小非零频率的正弦、余弦，单步差至多 $2\pi/L$，圈内差至多 $C\operatorname{diam}(\gamma)/L$。把和除以体积并乘 $L^2$，由横核的正性和 $1-\cos(2\pi r/L)\ge c r^2/L^2$ 对 $|r|\le L/2$ 成立，再用 Fatou 即得。消去部分用逐边开箭数的一次矩。

因此若 $X_R=O(R^a)$，$a<12/11$，且 $\beta\in\mathcal D_N$、$m_*=0$，由[角响应 (1)](balance.md)与 $M\gtrsim s^{-5/6}$ 可知
$$
      \liminf_{L\to\infty}Y_L(h)
        \ge c M(h)^2 s^{(2-a)/a}
        \ge c' M(h)\,s^{(2-a)/a-5/6}
               \qquad(h\text{ 充分小}) .
$$
这要求余下箭的总圈直径平方成本相对于开箭总量有幂次增长。尚不知能否直接排除这种增长。式 (3) 使用的试表必须确定，不能先按保留图选出一份长圈再只在该圈测试。
