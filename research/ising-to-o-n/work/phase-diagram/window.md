# Q1　由固定单点的响应限制重入窗口

考虑三维零场最近邻单位球面铁磁，$3\le N<\infty$，记 $g(x)=\pi_\beta(s_0\cdot s_x)$，$\pi_\beta$ 为偶周期立方体的极限，$m=m_*(\beta)$。使用[球面分类](../continuity/sphere.md)、[轴向场下的协方差支配](../ising-ii/lorentz.md)与[周期高斯支配](../continuity/endpoint.md)。本页均为研究推导，尚待复核。

记 $L$ 是正格点 Laplace 算子，$\lambda(k)=6-2\sum_{j=1}^3\cos k_j$，积分取三维对偶环面上的概率 Haar 测度。令
$$
 G(t)=\int\frac{dk}{\lambda(k)+t},\quad
 u=g(e_1),\qquad \delta=N-6\beta(1-u),\qquad
 d_N=\begin{cases}1&N=3,4,\\2&N\ge5.\end{cases}
$$

## 结论

若 $g$ 不可和（特别是 $m>0$），则 $0\le\delta\le d_N$，且
$$
 \boxed{\quad \beta\ge N G(t)+(\beta-\delta/t)m^2
                  \qquad(t>0,\ \beta t\ge\delta).\quad}             \tag{1}
$$
因此任意重入对 $a<b$，即 $m_*(a)>0=m_*(b)$，必须同时满足
$$
 \begin{gathered}
  N G(d_N/a)\le a<b\le N G(0)-\delta(b)/12,\\
  m_*(a)^2\le
    \inf_{t>d_N/a}\frac{a-NG(t)}{a-d_N/t}.                           \tag{2}
 \end{gathered}
$$
尤其存在绝对常数 $C$，使得
$$
   NG(0)-C\sqrt N\le a<b\le NG(0),\qquad
   m_*(a)^2\le C/\sqrt N.                                           \tag{3}
$$
也就是说，固定 $\epsilon>0$，当 $N$ 足够大时，$\beta/N$ 相隔至少 $\epsilon$ 的重入被排除。从任意 $m_*(a)\ge\epsilon$ 的点向右，即使两温度任意接近，也同样被排除。这里不声称固定有限 $N$ 时可令 $\epsilon$ 任意小。

## 固定原点

先取有限偶环面。把 $s_0$ 固定为第一轴，其余点给出删掉原点后的图，在原点的六个邻点各有轴向场 $\beta X$。令 $X,Y$ 是纵横坐标，写
$$
 H_{yz}=\operatorname{Cov}(X_y,X_z),\quad K_{yz}=\langle Y_y Y_z\rangle
$$
为固定后的读数。对 $y\ne0$，旋转不变性和整体旋转的分部积分给出
$$
 \langle X_y\rangle=g(y),\qquad
 g(y)=\beta\sum_{z\sim0}K_{yz},\qquad
 g(y-z)=u g(y)+H_{yz}+(N-1)K_{yz}\quad(z\sim0).
$$
第二式也可直接对 $Y_y$ 用 $X'=-Y,Y'=X$，内部键不变，场项给 $-\beta\sum_{z\sim0}Y_z$。逐项 $K_{yz}\ge0$，由条件符号或幂展开可知。

把最后一式求和得精确恒等式
$$
    (\beta L+\delta)g(y)=g(y)-\beta\sum_{z\sim0} H_{yz}
             =\beta\sum_{z\sim0}(K_{yz}-H_{yz})\qquad (y\ne0).         \tag{4}
$$
在 $y=0$ 左端等于 $N$。由[协方差支配 (1)、(6)](../ising-ii/lorentz.md)，$|H_{yz}|\le K_{yz}$。当 $N=3,4$ 还可用 $H_{yz}\ge0$。具体地分为 $1+2$ 或 $2+2$ 两块，第一块含纵轴。由[两块半径的格条件](../continuity/permanent.md#对较高维度的推论)，第一块半径平方的边缘满足 FKG，两纵轴均值给定半径后递增，且条件协方差非负。这里只用一、二分量图的两键不等式（用额外固定点表示场），未调用高维两键猜想。因此有限图及其局部极限均满足
$$
 N\mathbf1_0\ \le\ (\beta L+\delta)g\
 \le\ (N-d_N)\mathbf1_0+d_N g .                                     \tag{5}
$$
有限图上求和给 $\delta\chi_n\ge N$，故极限 $\delta\ge0$。若 $\delta>d_N$，则
$$
 g\le (N-d_N)(\beta L+\delta-d_N)^{-1}\mathbf1_0 .
$$
此处对有界函数使用带正质量的逆，按邻接算子作几何级数，每项保序。上界可和且指数衰减，矛盾。故不可和时 $\delta\le d_N$。若在某个温度只有 $\sup_n\chi_n=\infty$ 这一输入，也可在磁化率发散子列上对 (5) 求和得同样的上界。

## 质量参数与磁化

以 $R_t=(L+t)^{-1}$ 作用于 (5) 左侧不等式，在原点读数，得
$$
       \beta\ge N G(t)+(\beta t-\delta)(R_t g)(0).
$$
$g$ 的平移谱是正测度，零动量原子为 $m^2$，这是均值遍历定理和同一磁化长度分类的直接结果。因此 $(R_tg)(0)\ge m^2/t$，得 (1)。取 $t=d_N/a$ 及任意更大值，分别得到 (2) 的下端和磁化界。

由[遍历分量的高斯支配](../continuity/ergodic.md)或有限周期的非零模界，除原子外的谱有密度 $S$，且 $0\le\beta\lambda S\le N$。记 $D(k)=N-\beta\lambda(k)S(k)$。直接积分有
$$
 \int D=\delta,\qquad
 \beta m^2=\beta-NG(0)+\int D/\lambda
          \ \ge\ \beta-NG(0)+\delta/12.                              \tag{6}
$$
这里 $\int\lambda S=6(1-u)$，$\lambda\le12$。代入无序点 $b$ 得 (2) 的上端。另外 $u$ 随 $\beta$ 不减，因为它是有限周期每点压强导数的三分之一再取极限。因此 (6) 最右边的函数
$$
              \tfrac12\beta(1+u)+N/12-NG(0)
$$
严格递增。一旦此函数非负，严格右侧所有温度均有序。

最后，$a\ge N/6$ 由[高温界](../continuity/boundary.md)得。用 $\lambda(k)\ge c|k|^2$（取主值立方体），径向积分给
$$
 G(0)-G(t)=\int\frac{t\,dk}{\lambda(\lambda+t)}
       \le C\int_0^\infty\frac{t}{r^2+t}\,dr\le C'\sqrt t .
$$
在 (2) 第一行用 $d_N/a\le12/N$，第二行取 $t=2d_N/a$，利用 $a\le NG(0)$，即得 (3)。

## 局部参数的加强

$N\ge4$ 时可在 (5) 左式加上 $\rho(g-\mathbf1_0)$，其中
$\rho=1-\theta_{N-1}(u)$，$\theta$ 见[严格纵横差 (1)](../embedding/association/gap.md)。因为 (4) 每个 $z$ 端的磁化都是 $u$。于是 $\delta\ge\rho$（先在有限图求和），且 (1) 中 $N,\delta$ 可以同时改成 $N-\rho,\delta-\rho$，条件相应为 $\beta t\ge\delta-\rho$。这使 (6) 在只知 $u$ 的正下界时也有严格的修正。

这些限制没有排除 (2) 窗口内部小磁化有序区的有限右端点。特别是 (6) 中 $\int D$ 的控制不能直接换成 $\int D/\lambda$ 的跨温度控制。
