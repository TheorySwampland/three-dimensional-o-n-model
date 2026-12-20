# 同一端场的两根轴

取[双轴外场](hodge.md#两个不同平面的整体旋转)的有限图。有一根额外无场轴 $Z$ 就可以作下列分解。左源的两根轴为 $(T+Z)/\sqrt2,(T-Z)/\sqrt2$，右源同理使用 $U\pm Z$。在错开斜率的两条带上，四根轴相互的交叉计算不要求额外两根不同的无场轴。

## 精确的二阶型

在各无向边上任选一个次序写 $e=(i,j)$，用 $\nabla_e f=f_i-f_j$。用 $\mathbb E$ 表示原自旋期望。设
$$
 \begin{aligned}
 J_f^V &=\sum_{e=(i,j)} J_{ij}\nabla_e f\,(V_i Y_j-Y_i V_j),\\
 K_{ij}&=\mathbb E Y_i Y_j,\quad
 D_{ij}^T=\mathbb E T_iT_j-K_{ij},
 \qquad D_{ij}^U=\mathbb E U_i U_j-K_{ij}.
 \end{aligned}
$$
这里 $V$ 可以是 $T,U,Z$ 的任意线性组合。令 $f=0$ 于左源、$g=0$ 于右源，$f$ 在 $g$ 的变化边端点上为一，$g$ 在 $f$ 的变化边端点上为一，且 $g=1$ 于左源，$f=1$ 于右源。记 $\gamma=L^{\mathsf T} K R$。直接用[角流分部积分](sharpness/angle.md)，
$$
 \begin{aligned}
 \mathbb E(J_f^T)^2-\mathbb E(J_f^Z)^2
       &=\sum_e J_{ij}(\nabla_e f)^2 D_{ij}^T=:d_T(f),\\
 \mathbb E(J_g^U)^2-\mathbb E(J_g^Z)^2
       &=\sum_e J_{ij}(\nabla_e g)^2 D_{ij}^U=:d_U(g),\\
 \mathbb E[J_f^T J_g^U]&=b^2\gamma,\qquad
 \mathbb E[J_f^Z J_g^Z]=0 .
 \end{aligned}                                                       \tag{1}
$$
例如第一式中 $\mathbb E(J_f^T)^2=\sum_e J_{ij}(\nabla_e f)^2(\mathbb E T_iT_j+K_{ij})$。第二式同理。第三式转动 $T,Y$ 后把 $f$ 在测试支撑上换成常数一，所得左端场读数再用 $U,Y$ 转动。最后一式只用两斜率支撑不交。

对任意实数 $s,t$，令
$$
 \mathcal J_\pm=sJ_f^{T\pm Z}+tJ_g^{U\pm Z}.
$$
则
$$
 \mathbb E\mathcal J_+\mathcal J_-
     =s^2d_T(f)+t^2d_U(g)+2st b^2\gamma .                            \tag{2}
$$
对角系数非负。事实上 $D_{ij}^T/2$ 是两根左轴的自旋坐标积的期望，所以可给定两组振幅及其它坐标，用两组非负场独立的符号得到非负性。且
$$
          0\le D_{ij}^T\le m_i^T m_j^T,\qquad m_i^T=\mathbb E T_i,    \tag{3}
$$
上界用[余维二的协方差](../ising-ii/lorentz.md#任意分量数的协方差支配)。$U$ 轴同理。

在三维[显著样本](hodge.md#两个不同平面的整体旋转)的过渡带上取斜率 $O(1/n)$，由 (3) 两个对角系数均为 $O(\gamma/b_n)$。因此若有异常列，(2) 在 $s=-t=1$ 处给出
$$
               \mathbb E\mathcal J_+\mathcal J_-
                          =-(2b^2-o(1))\,\gamma .                    \tag{4}
$$
即使将 (3) 的上界换成 $C(m_i^T+m_j^T)$，同样只给 $o(\gamma)$ 的误差。因而只需把 (2) 的负部按这类**一次**磁化误差控制，且只需在指定样本上控制。

## 有限链不满足无误差的正性

取长度 $n=2k+1$ 的链，端点 $0,n$，每边耦合 $\beta>0$。端点场分别为 $bT,bU$，其中 $b>0$，没有其它场。取 $N\ge4$。令 $f$ 在边 $(k-1,k)$ 向右从零跳到一，$g$ 在边 $(k+1,k+2)$ 向右从一跳到零。则
$$
       \lim_{k\to\infty}
        \frac{\sqrt{d_T(f)d_U(g)}}{b^2\gamma}=0 .                     \tag{5}
$$

证明用球面算子 $P$，其核为 $e^{\beta x\cdot y}$ 除以行和。次数 $l$ 的球谐空间上的特征值为
$$
  \lambda_l=\frac{I_{\nu+l}(\beta)}{I_\nu(\beta)},\qquad \nu=N/2-1 .
$$
可由对称无迹张量的均匀球面积分直接得到。具体地，令 $H_l$ 为 $l$ 次调和齐次多项式，展开指数，只有次数 $l+2r$ 有贡献，将张量的 $l$ 个指标和指数中的 $l$ 个指标配对，剩余指标成对，得未归一化系数
$\Gamma(N/2)\sum_{r\ge0}(\beta/2)^{l+2r}/(r!\Gamma(N/2+l+r))$。
有 $1>\lambda_1>\lambda_2>\cdots>0$ 以及 $\lambda_2<\lambda_1^2$。事实上 $I_{\alpha+1}(\beta)/I_\alpha(\beta)$ 等于 $x$ 在 $(-1,1)$ 上对密度
$e^{\beta x}(1-x^2)^{\alpha-1/2}$
的均值，由分部积分即得。它等于 $|x|\tanh(\beta|x|)$ 的均值，严格在零一之间。增加 $\alpha$ 对绝对值律作严格递减的乘权，故该比值严格下降。

对 $Y e^{bT}$ 和 $Y e^{bU}$，一次球谐投影都是同一正倍数的 $Y$。常数项为零。由 $P$ 的谱分解和两端因子有界，
$$
                 \gamma\asymp \lambda_1^n .
$$
算 $D_{k-1,k}^T$ 时，链分母一致正。分子为
$$
 \int P^{k-1}(e^{bT})(x)
       (T_xT_y-Z_xZ_y)P(x,dy)\,
             P^{k+1}(e^{bU})(y)\,d\sigma(x).
$$
在 $T,Z$ 面的转动下，将左因子换成它在角频率 $\pm2$ 上的投影不改变积分。右因子不变，中间项是纯二次角频率与其共轭的和。左因子的这个投影没有零次或一次球谐，故其 $L^2$ 范数至多为 $C\lambda_2^{k-1}$。由 Cauchy 得
$d_T(f)\le C\lambda_2^{k-1}$，对另一端同样估计。用 $\lambda_2<\lambda_1^2$ 即得 (5)。

这排除了任意有限图上由 (2) 本身得到统一半正定或统一倍数的对角比较。例中 $\gamma$ 指数小，且斜率支撑只有一条边。它没有排除一次磁化误差或宽带显著传输下的比较。
