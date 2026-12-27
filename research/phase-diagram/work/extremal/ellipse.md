# 在复电势移位后控制单边偏离

研究推导，待复核。用[短热核估计](saddle.md)的 $a,P,c_t$。把球面写成
$$
          s_l=(r_l\cos\theta_l,r_l\sin\theta_l,w_l),\qquad
            r_l=\sqrt{1-|w_l|^2},\qquad w_l\in\mathbb R^{d-2}.
$$
取 $z=u+\mathrm i v$，$u\ge0$，$\theta=\theta_j-\theta_i$，记
$$
          X=r_i r_j\cosh(z+\mathrm i\theta)+w_i\cdot w_j,\qquad
        B=\big|s_i-\mathcal R_v s_j\big|^2
          +\min(u,u^2)(|w_i|^2+|w_j|^2),
$$
$\mathcal R_v$ 只在前两坐标旋转角 $v$。真实积分中角和 $w$ 都取实。以下常数只读 $d$；若 $u<0$，可用 $-z,-\theta$ 同时换号。

## 全域

对充分小的 $t>0$，处处有
$$
   \boxed{\qquad
       |k_t(X)|\le C c_t t^{-a} P(u)^a
                    \exp\left(\frac{u^2}{4t}-\frac{c B}{t}\right).
          \qquad}                                                     \tag{1}
$$
取 $X=\cosh(\xi+\mathrm i\psi)$，$\xi\ge0,\ |\psi|\le\pi$。由[单核的有界段](abel.md#实轴有界部分)和[远段 (5)](saddle.md#远处的单核)及其离主段估计，
$$
       |k_t(X)|\le C c_t t^{-a}P(\xi)^a
                                    e^{\xi^2/(4t)-c\psi^2/t}.
$$
有界 $\xi$、$\psi$ 与零相隔时，这一式只需用 $-1$ 处的正展开及
$|1+X|=\cosh\xi+\cos\psi$，将自变量降到 $\cosh\xi-c'$，如[并联核的有界虚移](saddle.md#有界虚移)。

确有 $\xi\le u$，因为 $X$ 属于半轴为 $\cosh u,\sinh u$ 的闭椭圆。对 $u>0$，$X$ 的椭圆范数至多
$$
        r_i r_j+|w_i||w_j|/\cosh u
            \le 1-\tfrac12(1-1/\cosh u)(|w_i|^2+|w_j|^2).
$$
另一方面该范数至少是 $\sinh\xi/\sinh u$，故 $u\ge1$ 时
$u^2-\xi^2\ge c u(|w_i|^2+|w_j|^2)$。令 $y=(\Re X)/\cosh u$，有
$$
 \begin{aligned}
       1-y&\ge r_i r_j(1-\cos(\theta+v))
                  +\tfrac12(1-1/\cosh u)(|w_i|^2+|w_j|^2),\\
       1-y&\ge\tfrac14|s_i-\mathcal R_v s_j|^2 .
 \end{aligned}
$$
第二式由 $w_i\cdot w_j$ 的正负分开，负时用 $|w_i\cdot w_j|\le1-r_i r_j$。又
$$
       1-y\le 1-\cos\psi+1-\cosh\xi/\cosh u
                         \le C(\psi^2+u^2-\xi^2).
$$
于是 $B\le C(\psi^2+u^2-\xi^2)$。$u=0$ 时直接读实角即可。$P(\xi)/P(u)\le e^{C(u^2-\xi^2)}$ 由对数导数在零点消失得到。缩小 $t$ 即证 (1)。

## 局部

存在固定小数 $\delta>0$，在 $|v|,|\theta|,|w_i|,|w_j|<\delta$ 上令 $\zeta$ 满足 $\cosh\zeta=X$。在零点附近只读 $\zeta^2$，从 $\theta=w_i=w_j=0$ 连续选取。则
$$
 \begin{aligned}
   \zeta^2={}& z^2+2\mathrm i z\theta-\theta^2
       -z\coth z\,(|w_i|^2+|w_j|^2)
       +2g(z) w_i\cdot w_j+E ,\\
     |E|\le{}& C(|\theta|+|w_i|+|w_j|)
                       [\,\theta^2+(1+u)(|w_i|^2+|w_j|^2)\,],\\
    k_t(X)={}& c_t t^{-a} P(z)^a e^{\zeta^2/(4t)}
                         [1+O(t+|\theta|+|w_i|+|w_j|)] .
 \end{aligned}                                                       \tag{2}
$$
$g(z)=2P(z)$。在 $u$ 有界时用 $\phi$ 在正实线段附近的解析性及 Taylor，$4\phi'(\cosh z)=2g(z)$。$u$ 大时写 $Z=z+\mathrm i\theta$，并用 $\cosh\zeta=\cosh Z(1+b)$，
$$
       b=-\tfrac12(|w_i|^2+|w_j|^2)
              +w_i\cdot w_j/\cosh Z+O((|w_i|+|w_j|)^4).
$$
$\operatorname{arcosh}((1+b)\cosh Z)-Z$ 在固定 $b$ 小圆盘解析且一致有界，一次项为 $b\coth Z$。平方后余项只多一个 $1+u$。将横向二次项的 $Z$ 换成 $z$ 只付所列误差。最后用单核渐近，$P(\zeta)/P(z)$ 由有界对数导数估计，零点附近用偶解析。这证明 (2)。
