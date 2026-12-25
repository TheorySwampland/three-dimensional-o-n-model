# 可逆链端点所见的局部磁窗

**研究推导，待复核。** [磁窗两端式](mehler.md)允许在其中一端同时读一批细尺度磁场，在这批测试上把环境换回磁平方偏置以前的原自旋，另按起始窗的平方倾斜。小量是**混合**二点 $G(p,|g|)$。在两个端点都作同样的替换会出现 $G(|g|,|g|)$，下文不作这种断言。

## 一个端点

沿用[可积牛顿纪录的设定](mehler.md#可积牛顿纪录上的-mehler-公式)，取 $a=b=1$，$\mathbb E_*$ 同[沿链导数](liftchain.md#沿链所见的导数)。记 $M(g)=\sigma(dg)$，环境上的去点插值窗记为 $M_s(g)=M_s(dg)$，$s=0$ 或 $s=\tau$。这里右边的 $M_s$ 用[单点插值](mehler.md#单点插值的恒等式)，左边的参数为物理空间的母窗。$\mathcal B$ 给出全部绝对值以及除 $X$ 以外的全部实坐标。

取 $m$ 份光滑紧支窗 $g_1,\ldots,g_m$，支撑在 $\{p>0\}$。记 $\mathbf M,\mathbf M_s$ 为两种磁窗组成的向量。若 $\Psi$ 是由 $\mathcal B$ 确定的连续可微实函数，满足
$$
           |\Psi(x)|\le1,\qquad |\partial_j\Psi(x)|\le L_j ,
$$
则对任意 $A\ge1$，先取热力学和格距上极限，有
$$
 \boxed{\qquad
  \limsup\left|
      \mathbb E_*\Psi(\mathbf M_s)
       -\frac{\mathbb E[M(p)^2\Psi(\mathbf M)]}{\mathbb E[M(p)^2]}
            \right|
      \le C_p\left[e^{-c_p A^2}
                       + A\sum_j L_jG(p,|g_j|)\right].
           \qquad}                                                   \tag{1}
$$
常数与 $m,g_j,\Psi,A$ 无关。$\mathbb E$ 在此为原球面律。特别若 $m$ 和 $L_j$ 有界，且各窗支于半径 $\ell$ 的球，高度至多 $C\ell^{-5/2}$，则右端可取 $O_p(\sqrt{\ell\log(1/\ell)})$，因为 $G*p$ 有界。

取光滑函数 $\chi_A$ 在 $[-A,A]$ 上等于恒等映射，$|\chi_A|\le2A,\ |\chi_A'|\le1,\ \chi_A(0)=0$。在[多元磁窗公式](mehler.md#单点插值的恒等式)的一端取原函数 $M(p)$，另一端取 $\chi_A(M(p))\Psi(\mathbf M)$。因第一个函数的条件均值为零，得到
$$
 \begin{aligned}
  \frac{\mathbb E[M(p)\chi_A(M(p))\Psi(\mathbf M)]}
       {\mathbb E[M(p)^2]}
      &=\mathbb E_*\big[\chi_A'(M_s(p))\Psi(\mathbf M_s)\big]\\
      &\quad+\sum_j\mathbb E_*\!\left[
           \frac{g_j(x_s)}{p(x_s)}
                   \chi_A(M_s(p))\partial_j\Psi(\mathbf M_s)\right].
 \end{aligned}
$$
末和绝对值的上极限由[两端位置律](liftchain.md#指数时刻与最大估计)至多为 $2 A\sum_j L_jG(p,|g_j|)/G(p,p)$。原图上去掉截断用磁窗的高斯极限及二阶矩一致可积，在环境上去掉截断用[绝对值公式 (2)](mehler.md#两端绝对值)。截断费用均为 $O_p(e^{-c_p A^2})$。这就得到 (1)。

## 与未动资料共同读出

固定 $x_*\in\{p>0\}$，取固定光滑紧支窗 $g,h$，记
$$
       g_\ell(x)=\ell^{-5/2}g((x-x_*)/\ell),\qquad
       h_\ell(x)=\ell^{-2}h((x-x_*)/\ell).
$$
未动资料 $\mathcal B$ 可给出一份实数 $Q_\ell$，使两种单端边缘都有
$$
       \big(M_s(g_\ell),Q_\ell\big)
              \ \Longrightarrow\
       \left(\Phi_X(g),\int h\,{:}\Phi_X^2{:}\right) .              \tag{2}
$$
$\Phi_X$ 为牛顿核高斯场。次序是先取热力学和格距极限，再加细下文的静态读数，最后令 $\ell\downarrow0$。这里允许先取各级上极限来表述有界连续测试的误差。

事实上取一根正交实色 $Y$。用 $\mathcal B$ 已给出的全部其它真实磁场也足够，只须以下一根。在原律中[无迹张量联合律](../frequency/residual.md#等式)给出
$$
         \frac{2}{\alpha m_R}\sum_i h_\ell(i/R)
                                     ((s_i^X)^2-(s_i^Y)^2)
             \ \Longrightarrow\
                  \int h_\ell({:}\Phi_X^2{:}-{:}\Phi_Y^2{:}).
$$
将 $Y$ 的磁读数平滑后取定心平方并用 $h_\ell$ 积分，添回最后一项，即取作 $Q_\ell$。积分可先用有限和，固定 $\ell$ 后由 $G^2$ 局部可积，在高斯律的二阶均方下依次加细积分并撤销平滑。以上联合极限均允许乘 $M(p)^2$ 再归一，因磁四阶矩有界。加了这份偏置后，$\ell\downarrow0$ 的局部极限仍与未偏置相同。确实局部放缩后的场服从原牛顿律，且任一局部光滑窗与 $\Phi_X(p)$ 的协方差为 $O(\sqrt\ell)$，有限和逼近 Wick 平方的均方误差在放缩后与 $\ell$ 无关。最后在 (1) 把这份静态读数作为 $\Psi$ 的附加参数即可，给出 (2)。

## 局部平方的两端相关

对上述 $g$，写 $v=G(g,g)>0$。在 (2) 的极限顺序下记 $L_0,L_1$ 为 $M_0(g_\ell),M_\tau(g_\ell)$ 的任意共同极限。二者边缘都是方差 $v$ 的中心高斯。则
$$
       \operatorname{Corr}(L_0^2,L_1^2)
              \ \ge\
      \frac{\big(\int h(x)(G*g)(x)^2\,dx\big)^2}
          {v^2\iint h(x)G(x-y)^2 h(y)\,dx\,dy}
                    \qquad (h\ne0).                                \tag{3}
$$
特别可选固定的非负光滑紧支 $g,h$ 使此下界任意接近
$$
                         \frac{64}{9\pi^2}>0.72 .
$$
另一方面，[Mehler 公式](mehler.md#可积牛顿纪录上的-mehler-公式)中若用 $p$ **本身**作为测试，则两端的磁平方相关在极限中为 $1/3$。

证明 (3) 时，取共同子列使 $Q_\ell$ 也有联合极限 $Q$。对任意有界连续实函数 $u,w$，
$$
       \mathbb E[(u(L_0)-w(Q))(u(L_1)-w(Q))]\ge0 .
$$
在格点上给定 $\mathcal B$，这是指数时刻转移 $(I+A)^{-1}$ 半正定的直接推论。独立插值只将各端函数先对插值变量平均。取联合极限后，因各自的二阶矩有限，可分别在每个**极限边缘律**下作截断逼近。取 $u(z)=z^2-v,\ w(z)=c z$ 并优化 $c$，由 (2) 的高斯收缩即得 (3)。这一推导不要求格点环境磁窗的联合四阶矩收敛。

为得常数，先取非紧支的
$$
         g(x)=\frac{3}{4\pi}(1+|x|^2)^{-5/2},
                  \qquad h(x)=(1+|x|^2)^{-2}.
$$
直接对径向函数取 Laplace 得 $G*g=(1+|x|^2)^{-1/2}$。此外
$G^2*h=\pi^2/(1+|x|^2)$。例如在 Fourier 核 $e^{-\mathrm i x\cdot k}$ 下，$G^2,h,(1+|x|^2)^{-1}$ 的变换依次为
$2\pi^2/|k|,\ \pi^2 e^{-|k|},\ 2\pi^2 e^{-|k|}/|k|$，由三维径向积分得到。于是 $v=3\pi/16$，$\int h(G*g)^2=\pi^2/4$，$\int h(G^2*h)=\pi^4/4$，代回即得所列数值。取渐增的光滑紧支截断，由单调收敛给出紧支窗的版本。

两种相关数值对应不同的窗与端点权。若把 (1) 同时用于两端，两个梯度各有一枚 $g_j/p$ 时的绝对估计是 $G(|g_j|,|g_k|)$，对同处同尺度局部窗一般不会趋零。因此 (3) 没有与主窗的相关公式发生矛盾。
