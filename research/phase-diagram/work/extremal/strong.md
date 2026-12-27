# 固定拓扑强耦合时普通指数图的完整球谐对数凸性

**研究稿，待复核。** 任意固定有限连通无自环多重图，两个不同端点 $A,B$。取 $d\ge2$。普通铁磁球面图的边强为 $\beta c_e$，正数 $c_e$ 取在一个固定正紧区间内。写 $a=(d-2)/2$，$\lambda_n=n(n+2a)$，$h_n$ 为归一球谐，$q_n=-\log h_n$。

## 结论

存在只读图、维数和紧区间的 $\beta_0$，当 $\beta\ge\beta_0$ 时，
$$
      \boxed{\quad
       \frac{q_{n+1}-q_n}{2n+d-1}
                        <\frac{q_n-q_{n-1}}{2n+d-3}
                         \qquad(n\ge1).
        \quad}                                                       \tag{1}
$$
即 $\log h_n$ 关于 $\lambda_n$ 严格凸。此处的严格性包括单条路。特别全部相邻根严格递增，并且在[串并外接](replace.md#判据)中可按最终磁读数匹配替换。与[短热核图](frozen.md#结论)比较，本结果允许二维，且直接比较三个连续次数。阈值 $\beta_0$ 不取与图大小无关的常数。

## 非线性电势

设
$$
 E(u)=\min_{v_A=0,\ v_B=u}
                  \sum_{ij} c_{ij}\big(\cosh(v_i-v_j)-1\big),
               \qquad H(w)=\sup_{u\in\mathbb R}\{wu-E(u)\}.
$$
多条边分别计。极小解唯一，内点 Hessian 正定，故 $E$ 为实解析偶函数。$E''$ 是将每条边换成 $c_e\cosh(v_i-v_j)$ 后的有效电导。事实上对内点方程微分，$v_i'$ 在该电导下调和，二阶式中乘 $v_i''$ 的部分因此前的极值条件消失。$E''$ 有正下界，$u(w)=H'(w)$ 是 $E'$ 的实解析逆。任一固定实紧集上这些函数和极小点均有共同的复解析邻域，参数紧性保证一致。

有
$$
             \mathcal H(x)=H(\sqrt x),\qquad
                       \mathcal H''(x)<0\quad(x\ge0).                \tag{2}
$$
确实 $E'(u)/u$ 为电导取 $c_e\sinh(v_i-v_j)/(v_i-v_j)$ 时的有效电导，因 $v/u$ 在此调和，且边界总流为 $E'(u)/u$。故 $E''(u)>E'(u)/u$ 当 $u>0$。逐边严格差只在 $v_i\ne v_j$，但若两个极小值相等，两份电位必须相等，使用 $v/u$ 即有严格差。于是 $\mathcal H'(x)=u(w)/(2w)$ 在 $w=\sqrt x>0$ 的导数严格负。零处设按 $c_e$ 的单位电位为 $h$，电导为 $C$，$A_4=\sum c_{ij}(h_i-h_j)^4>0$。由电位的奇解析性和线性极小方程，
$$
        E(u)=C u^2/2+A_4 u^4/24+O(u^6),\qquad
           \mathcal H(x)=x/(2C)- A_4 x^2/(24 C^4)+O(x^3).
$$
故 (2) 在任一实紧区间有统一严格余量。

## 中等次数的解析展开

写 $w_n=(n+a)/\beta$。对任一固定 $L<\infty$，存在 $[-L,L]$ 某固定复邻域上的偶解析函数 $Q_\beta$，实轴取实，一致有界，并满足
$$
     \boxed{\quad
         \log h_n=-\beta[H(w_n)-H(w_0)]
                            +Q_\beta(w_n)-Q_\beta(w_0),
                          \qquad w_n\le L .
            \quad}                                                   \tag{3}
$$
给出构造。将各指数键先扣去常数 $\beta c_e$，得到的未归一两端核记为 $K$。在有界实 $z$ 的一小复邻域，将每内点角平移 $-\mathrm i v_i(z)$，端点角为 $0,-\mathrm i z$。这是[复电势移位](network.md#平移和截断)的相同操作，但电势取本页的极小解。对实 $z$，每边平移后指数除以 $\beta c_e$ 的实部与最大实部之差是
$$
   \cosh(v_j-v_i)(1-r_i r_j\cos(\theta_j-\theta_i))-w_i^*\cdot w_j^*,
$$
其中 $w_i^*$ 是横向坐标，$r_i=\sqrt{1-|w_i^*|^2}$，两端剩余角为零。上式至少为 $\tfrac12 |s_i-s_j|^2$，从而各点前两轴同一方向、横向全零为唯一主点。二维没有横向变量。$z$ 为窄带内的复数时，小固定邻域外仍有统一的实部间隙，因紧性。角一次项由 $\sinh$ 电流守恒抵消，角二次型为电导 $c_e\cosh(v_j-v_i)$ 的 Dirichlet 形式。每个横向坐标的二次型每边贡献
$$
           c_e\,[\cosh(v_j-v_i)(t_i^2+t_j^2)-2t_it_j],
$$
故也一致正定。沿实变量缩放 $\beta^{-1/2}$，三阶余项由 Gaussian 三次矩给相对 $O(\beta^{-1/2})$，窄带上按实部作同样的控制，参见[高斯积分](network.md#高斯积分)。所以
$$
       K(\cosh z)=\beta^{-(d-1)|D|/2}e^{\beta E(z)}
                         [U(z)+O(\beta^{-1/2})],                     \tag{4}
$$
其中 $D$ 是内点集，$U$ 为两种高斯行列式逆平方根之积乘正常数，在实轴正且偶解析。这里与以下式子均只需有界 $z$，所有解析邻域可按 $L$ 缩小。

$d>2$ 取[Abel 核](abel.md)，$d=2$ 直接令 $B_K(z)=K(\cosh z)$，(1) 型的傅里叶系数公式此时就是普通圆周公式，频率为 $n$。将 $E(z)$ 写为 $x=\cosh z$ 的函数，$x\ge1$ 导数 $E'(z)/\sinh z$ 严格正，零点按 $C$ 取值。故与[积分端点](abel.md#实轴有界部分)同样的 Gamma 积分给出
$$
        B_K(z)=
        \beta^{-(d-1)|D|/2-a} e^{\beta E(z)}
        \left[U(z)\left(\frac{\sinh z}{E'(z)}\right)^a
                                             +O(\beta^{-1/2})\right].
                                                                    \tag{5}
$$
为截去低端，$K$ 在 $-1$ 的系数非负，用[两端图角核](../../../ising-to-o-n/work/longitudinal-zero/terminal.md#任意两端图的角核与球谐次序)。按 $|1+\cosh z|=\cosh(\Re z)+\cos(\Im z)$，在 $\eta\le|\Im z|\le\pi+\eta/4$ 还得到模上界 $C\exp(\beta E(\Re z)-c_\eta\beta)$，只须 (4) 能延伸至 $x=1-\tau$，$\tau>0$ 充分小。

置
$$
 D_\beta(w)=\beta^{(d-1)|D|/2+a+1/2}
       \int_{-\pi}^{\pi} B_K(u(w)+\mathrm i v)
                           e^{-\beta E(u(w))-\mathrm i\beta w v}\,dv .
$$
在 $[-L,L]$ 的固定窄邻域，它是偶解析函数，实轴为实，且
$$
         D_\beta(w)=
           \left(\frac{2\pi}{E''(u(w))}\right)^{1/2}
                  U(u(w))\left(\frac{\sinh u(w)}{w}\right)^a
                                   +O(\beta^{-1/2}) .
$$
确实在 $v=0$ 用 $E'(u(w))=w$ 及二阶展开，$\Re E''$ 一致为正，余项按一维高斯积分。离开这一小段用 (5) 后的指数上界，先固定分隔距离再缩 $w$ 的复邻域以保留一半间隙。于是可取 $Q_\beta=\log D_\beta$。在 $w_n$ 处对 Fourier 系数移线给出 (3)。这个构造无须对两个离散次数之差估算 Laplace 方法的绝对余项。

## 全部次数

由偶解析及紧集上的 Cauchy 估计，$Q_\beta(\sqrt x)$ 的二阶导数在 $[0,L^2]$ 一致有界。因此 (2)、(3) 给出在 $\beta$ 充分大时，$\log h_n$ 关于 $w_n^2$、从而关于 $\lambda_n$ 严格凸。取 $L$ 大到覆盖[相邻二阶差 (2)](second.md#一致估计)的门槛加两个次数，剩余的递减斜率直接由该式给出。这就证明 (1)。

特别固定 $n$ 时，还有
$$
     \frac{\log h_{n+1}}{\lambda_{n+1}}
               -\frac{\log h_n}{\lambda_n}
        =\frac{A_4(\lambda_{n+1}-\lambda_n)}{24 C^4\beta^3}
                                        +O_n(\beta^{-4}),
$$
由 (3) 在零处按 $x=w^2$ 展开。普通指数图的首项来自 $\sum c_e(\nabla h)^4$，比短热核图正交补的首项早一阶。
