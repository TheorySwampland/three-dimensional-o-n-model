# 高自旋上的扭度变换和对数项

**研究推导，待复核。** 在[定半径高自旋](legendre.md)的同一基场，$l\ge1$，按奇偶性取实矩阵 $X^t=(-1)^l X,\ \|X\|=1$。本页用[统一扭度隙](twist.md)给出容许 $r$ 下降的量化误差。取正测度
$$
       \mu_l=\frac{h_l}{l^5}
                  \sum_{\lambda} b_{\lambda,l}(X)
                          \delta_{\lambda-l},\qquad
                  h_l=4^{-l}\binom{2l}l .
$$
$\tau=\lambda-l$ 称为扭度，含后裔。令 $\tau_n=6+2n,\ n=0,1,\ldots$。则存在 $\kappa>0,C<\infty$，对充分小的固定 $r_0>0$ 和所有 $0<r\le r_0$，
$$
 \boxed{\quad
   \int r^\tau d\mu_l(\tau)
      =\sum_{n\ge0}r^{\tau_n}
          \left\{p_{l,n}+\frac{\alpha_n-\beta_n\log r}{l}\right\}
                        +O(l^{-1-\kappa}r^{-C}).
       \quad}                                                       \tag{1}
$$
常数对本场的单位矩阵一致。三个实系数序列按 $n$ 至多指数增长，对 $l$ 可取共同界。对每个固定 $n$，
$$
 \begin{aligned}
      p_{l,n}&=p_n+O_n(l^{-1}),\qquad
                  p_n=\frac{1024}{15}\frac{(11/2)_n}{n!},\\
      \beta_n&=\frac{4608}{\pi^3 C_T}
                         [x^n]\,\frac{f(x)}{\sqrt{1-x}}>0 ,\\
       f(x)&=\sum_{j\ge0}f_jx^j,\qquad f_{-1}=0,\quad f_0=1,\\
      (j+1)^2 f_{j+1}&=(8j+20)f_j+(j+4)^2 f_{j-1} .
 \end{aligned}                                                      \tag{2}
$$
$\alpha_n$ 的数值不参与下页的[谱窗偏移](shift.md)。式 (1) 的对数项是渐近展开的系数，并不在原始谱中出现广义本征向量。

## 对复角边界展开定量

在[复角的两个边界点](legendre.md#复角的两个边界点)取 $v=rw$，沿 $|v|=1-1/j$ 的圆，$j$ 为足够大的正整数。只需处理 $\operatorname{Re}v\ge0$，另一半按奇偶性。使用该文最后的交叉道对称变量
$$
           q_+=\frac{1-\sqrt v}{1+\sqrt v},\qquad
           q_-=\frac{1-r/\sqrt v}{1+r/\sqrt v}.
$$
有 $|q_+|\le c_0<1,\ |q_-|\le1-c r$，且 $q_+=O(|1-v|)$。在 $v$ 近一处用[应力塔以上的隙](twist.md)分开 $q_+$ 的零、一次幂和其余部分。除真空项及完整一次项，余项绝对值至多 $C r^{-C}|1-v|^{1+\kappa}$，此处尚未乘外面的六次奇因子。确实 $q_+$ 的剩余次数均至少 $1+\kappa$，可取 $0<\kappa<\min(1,\delta)$。抽掉此幂后以 $p=1-c' r$ 上盖两个模，级数代价至多固定倍的 $\sum_{\lambda,l'} b_{\lambda,l'}p^{2\lambda}$，混合端先用 Cauchy。该和由[对称两对](paired.md)在半径 $p^2$、同向角的四点值上盖，按[交叉双碰撞](matrix.md#两对分别碰撞时的恒等算子)至多 $C r^{-12}$。需要一次导数时把 $p$ 略增仍只多付 $r^{-1}$ 的固定次幂。以上足以将一次项系数冻在 $v=1$，也控制远离端点的整个半圆。

故[复角式 (5)](legendre.md#复角的两个边界点)中的余量可取 $O(r^{-C}|1-v|^\kappa)$。一次项系数与该式一致，因为对每个固定 $r$ 都是同一函数在 $v=1$ 的极限。取 [Laurent 系数](legendre.md#从-laurent-系数转回-legendre-系数)时，去主部后的角积分为 $O(r^{-C}j^{4-\kappa})$。记该文的 $d_{l,m}$ 为回到 Legendre 系数的矩阵元，则
$$
            h_l d_{l,m}=[x^m]\,\sqrt{1-x}
                              + O((m+1)^2/l).                      \tag{3}
$$
确实 $|h_{l+k}/h_l-1|\le k/(2l)$，由相邻比直接望远镜。代入该文的三角递推式，$h_l d_{l,m}$ 和 $h_m$ 的卷积在第 $n$ 项等于 $\mathbf1_{n=0}+O((n+1)^2/l)$，因为 $h_l d_{l,m}$ 一致有界。乘以逆卷积 $\sqrt{1-x}$ 时，其系数绝对可和，误差界保留。

于是[定半径主项](legendre.md)除以 $l$ 后给
$$
 \frac{h_l}{l^5 r^l}\widetilde B_l(X;r)
 =\frac{\Psi(r)}l+O(l^{-1-\kappa}r^{-C}),\qquad
 \Psi(r)=\frac{54}{\pi^2 C_T}
          \frac{r^6 H(((1-r^2)/(1+r^2))^2)}
                  {(1-r^2)^{1/2}(1+r^2)^5} .                      \tag{4}
$$
这里求和时误差多乘 $(1+2m)^4(1+m)^2 r^{2m}$ 仍可一致吸收。

## 断开谱权

扣掉的断开部分除去常数后，由
$(1-rw)^{-6}(1-r/w)^{-6}$ 及 $w\mapsto-w$ 给出。正的 $l$ 使常数无贡献。取 Fourier 次数 $l+2m$，再用 (3) 转回，得 (1) 中的
$$
        p_{l,n}=\frac{2\cdot4^6}{l^5}
             \sum_{m=0}^n h_l d_{l,m}
                   \binom{l+m+n+5}{5}\binom{n-m+5}{5}.
$$
其关于 $n$ 的增长至多固定多项式。对每个固定 $n$ 令 $l\to\infty$，主系数为 $2\cdot4^6/5!$ 乘 $\sqrt{1-x}(1-x)^{-6}$ 的第 $n$ 个系数，即为 (2)。

## 所有对数系数严格同号

把 $H$ 定为[应力主项](legendre.md)中的幂级数。设 $y=1-z$，$a=5/2$。直接代入系数得 $U(y)=H(1-y)$ 满足
$$
       y(1-y)U''+\{1-(2a+1)y\}U'-a^2 U=0 .
$$
在 $y=0$ 处的正则解 $V$ 归一为 $V(0)=1$，有
$$
           V(y)=\sum_{m\ge0}\frac{(a)_m^2}{(m!)^2}y^m,\qquad
           U(y)=-\frac{\Gamma(5)}{\Gamma(5/2)^2}
                                  V(y)\log y+V_1(y)
$$
且 $V_1$ 解析。确实用一份正则解降阶，第二解是 $V(y)$ 乘 $y^{-1}(1-y)^{-2a} V(y)^{-2}$ 的一份原函数，只有一个对数。$H$ 在 $z=0$ 的第 $m$ 项系数为 $\Gamma(5)/(\Gamma(5/2)^2 m)+O(m^{-2})$，故对数前系数如此。

令 $x=r^2$，则 $y=4x/(1+x)^2$。把上式代入 (4)，因 $\log y=2\log r+\log 4-2\log(1+x)$，得
$$
       \Psi(r)=\sum_{n\ge0}r^{6+2n}(\alpha_n-\beta_n\log r),
       \qquad f(x)=(1+x)^{-5}V(4x/(1+x)^2).
$$
这些都是在零点附近收敛的普通幂级数与一次对数的组合。上面 $V$ 的微分方程在新变量上给
$$
                x(1-x^2) f''+(1-8x-11x^2)f'-(20+25x) f=0 .
$$
读出系数即 (2) 的正递推。最后 $\Gamma(5)/\Gamma(5/2)^2=128/(3\pi)$，与 (4) 前因子及 $2\log r$ 配成 $\beta_n$ 的定标。
