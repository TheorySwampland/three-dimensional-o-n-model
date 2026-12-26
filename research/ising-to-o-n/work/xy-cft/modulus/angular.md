# 在每个有限截面读同一枚整锥测试

**研究推导，待复核。** 取三维零场自由 XY 在 $\beta_\chi$ 的 [W](../normalization.md)。选[实际内部磁词截锥](../atlas/cone.md#将锥尖移回原点)，或[外楔交](../atlas/detector.md#结论)。以下 $G_L$ 表锥尖在原点、截面在 $u=-L$ 的相应实空间，$P_L$ 是实正交投影。上标 $1$ 表一次实空间。$G_L$ 和 $G_L^1$ 分别随 $L$ 递增。采用[实轮廓](profile.md#有限截锥的实轮廓)的记号，$d=\Delta-1/2\in(0,1/4)$，$R$ 是所选半径，$J$ 是一次半径嵌入。设
$$
   \ell(L)=1-\|\mathfrak u(iL)\|^2,\qquad
   A_1=\mathbf1_{R\le1}J\mathbf1_{x>0},\qquad
   D_L f(x)=\sqrt L f(Lx)\mathbf1_{x>0}.
$$
$\mathfrak u$ 是所选半径的[解析嵌入向量](../atlas/causal.md#有方向的嵌入)，$x$ 在 $J$ 的输入端是对数半径。对右半轴 $W^{1,1}$ 函数置
$$
            N(f)=\|f\|_1+\|f'\|_1+|f(0+)|.
$$
由[指数窗及误差 (8)](profile.md#用一小片轮廓下控半径亏损)，在任意 $L>0$ 有
$$
 \begin{aligned}
      \|A_1 D_L e^{-\cdot}\|^2&=\ell(L)/2,\\
      \|A_1 D_L f\|^2&\le\tfrac12\ell(L)\,N(f)^2 .                 \tag{1}
 \end{aligned}
$$
第二式将原估计中的常向量改为 $\mathfrak u(iL)$，用
$|\widehat{D_L f}(\tau)|^2\le L N(f)^2/(2\pi(L^2+\tau^2))$ 即可。

## 结论

下文给出一组与 $L$ 无关的一次向量 $\zeta$，每个都在一次整过去锥实空间的实正交补。它们在每个有限截面有实轮廓 $f_L(Y,q,x)$，$Y\in\mathbb R,\ q,x>0$，满足
$$
 \boxed{\begin{aligned}
       \|P_L\iota\zeta\|^2
          &=\int_{\mathbb R}\!\!\int_0^\infty
             \|A_1 D_L f_L(Y,q,\cdot)\|^2\,q^{2d-1}dq\,dY,\\
       \sup_{L\ge1}\int_{\mathbb R}\!\!\int_0^\infty
              N(f_L(Y,q,\cdot))^2\,q^{2d-1}dq\,dY
          &\le C_{\zeta,d}<\infty .
 \end{aligned}}                                                      \tag{2}
$$
故对任意 $1\le l\le L$，
$$
          \|P_l\iota\zeta\|^2\le\|P_L\iota\zeta\|^2
                                   \le C_{\zeta,d}\ell(L) .         \tag{3}
$$
常数只由下述测试和 $d$ 决定，不随高阶磁场或选用的截锥变化。关键是 $l$ 与 $L$ 可任意相隔，不用先将 $L$ 送到无穷。

## 测试空间

在[贴边换元 (3)–(6)](../atlas/cone.md#一个强收敛的换元)中取
$$
      2^\Delta p^d\zeta(p,2pY,2pq)= e^{-i\pi d/2}\,g(p)h(Y,q)
                                           \qquad(p>0).
                                                                    \tag{4}
$$
变量 $p=P_v$，$k=2pY$，$m=2pq$，故测度是 $dp\,dY\,q^{2d-1}dq$。$h$ 取任意实 $C_c^\infty(\mathbb R\times(0,\infty))$，特别在 $q=0$ 附近为零。固定 $n=64$。$g$ 取下列两类及其实线性组合。

* 取 $a,b>0$，令 $g(p)=(a-ip)^{-1}((-ip)/(b-ip))^n$。
* 令 $g(p)=(-ip)^{-\Delta}\int_0^\infty e^{ip\tau}w(\tau)d\tau$，取实 $w\in C_c^\infty(0,\infty)$，且 $\int \tau^j w(\tau)d\tau=0$，$0\le j<n$。取 $-ip$ 的右半平面支。

在实轴给 $g$ 赋值，满足 $g(-p)=\overline{g(p)}$。这些向量都有有限范数，以下也允许有限实线性组合 (4)。

## 保留全部有限尺度的积分式

在 $dY\,q^{2d-1}dq$ 上取
$$
           A=-\tfrac14\big(\partial_Y^2+\partial_q^2+
                                      (2d-1)q^{-1}\partial_q\big)
$$
为 $Y$ 的 Fourier 变换和 $q$ 的[一次 Hankel 对合](../atlas/causal.md#标量的一次坐标)送至 $(k^2+m^2)/4$ 的那一份。对 $L\ge1$ 令
$$
      K_L(t,Y,r)=\frac1{2\sqrt\pi}
           \int_{\mathbb R}e^{-ipt}g(p)
                       \big(e^{-iA/(Lp)}h\big)(Y,r)dp .             \tag{5}
$$
该实函数在 $t<0$ 为零。事实上 $g(p)e^{-iA/(Lp)}$ 在上半平面全纯，除标量 $g$ 外的一项是收缩，$g=O(|p|^{-1})$ 于无穷，且在零端有界。对 $t<0$ 按标量配对将轮廓闭至上半平面，大小半圆的贡献均趋零。先按 $L^2$ Fourier 变换理解 (5)，下节给出 $t\ge0$ 上从右连续的代表。

对 $q>0$ 定义
$$
 \boxed{\qquad
    f_L(Y,q,x)=\sqrt2\,q\,e^{d x/L}
           K_L\big(Lq^2(e^{2x/L}-1),Y,q e^{x/L}\big),\quad x>0 .
       \qquad}                                                      \tag{6}
$$
为核对 (5)–(6)，记
$$
 H_L(s,y,r)=\mathcal H_{2d}\left[
        \frac1{2\pi}\int_{p>0}p^{-1/2} e^{isp-iky}
                 e^{iL(k^2+m^2)/(4p)}\zeta(p,k,m)\,dp\,dk
                                   \right] (r) .
$$
有精确等式
$$
  \sqrt2\Re\!\left(e^{-i\pi/4}L^\Delta
        H_L(L(Y^2+r^2)-t,LY,Lr)\right)=K_L(t,Y,r) .                \tag{7}
$$

这里说明换元没有舍去余项。设
$$
       j_{d-1}(z)=\sum_{j\ge0}
                   \frac{(-z^2/4)^j\Gamma(d)}{j!\,\Gamma(d+j)} .
$$
一次 Hankel 核是 $j_{d-1}(mr)/(2^{d-1}\Gamma(d))$，对高斯逐项积分即与原定义相同。对实 $p\ne0$ 有
$$
 \begin{aligned}
  (e^{-iA/(Lp)}h)(Y,r)
       ={}& \frac{2(-ipL)^\Delta}{\sqrt\pi\,\Gamma(d)}
           \int e^{ipL((Y-Y')^2+r^2+r'^2)}
                j_{d-1}(2pLrr') h(Y',r')\,
                                   dY'\,r'^{2d-1}dr' .
 \end{aligned}                                                      \tag{8}
$$
先取 $\Im p>0$。在 $Y'$ 高斯和 $r'$ 高斯的乘积上，用普通 Fourier 热公式和 Hankel 高斯公式两次即可核对。此类测试在两变量上全备，固定 $Y,r$ 的两边都是输入的连续泛函。为见收敛，可用
$$
 j_{d-1}(z)=j_d(z)+\frac{z}{2d}j_d'(z),\qquad
 j_d(z)=\frac{\Gamma(d+1)}{\sqrt\pi\,\Gamma(d+1/2)}
                  \int_{-1}^1 e^{-izc}(1-c^2)^{d-1/2}dc ,
$$
两式由幂级数和 Beta 积分即得。因此核增长至多为 $C_d(1+|z|)e^{|\Im z|}$。取实边时用 $h$ 紧支，左侧按谱定理强收敛，右侧在紧片一致收敛。这也证明 (8) 对实边成立。

现在对 $H_L$ 代入 $k=2pY',m=2pr'$，并代入 (4)。与 (8) 比较，$L^\Delta H_L$ 在 (7) 点恰为
$$
       \frac{e^{i\pi\Delta/2-i\pi d/2}}{\sqrt{2\pi}}
            \int_0^\infty e^{-ipt}g(p)
                     \big(e^{-iA/(Lp)}h\big)(Y,r)dp .
$$
可先截在 $p$ 的正紧段再以等距撤去。因 $\Delta-d=1/2$，取 (7) 左侧的实部即得 (5)。

由[实半轴投影](../coboundary/real.md#压缩实投影)，一次截锥的实投影仅保留 $Ls>y^2+r^2$，这正是 (7) 的 $t<0$。故 $P_L^1\zeta=0$，递增穷竭也给整锥结论。对实际投影，$Ls\le y^2$ 的区域无贡献，其余取
$$
        y=LY,\qquad s=L(Y^2+q^2),\qquad r=Lq e^{x/L}.
$$
由 $t\ge0$ 只需 $x\ge0$。用[轮廓投影公式 (7)](profile.md#用一小片轮廓下控半径亏损)的同一换元，把阈值 $Lq$ 伸缩到一。因 $ds\,dy=2L^2 q\,dq\,dY$，$r^{2d-1}dr=L^{2d-1}q^{2d}e^{2d x/L}dx$，(7) 还给因子 $L^{-2\Delta}$，合起来正给 (2) 第一式和 (6)。$R=0$ 的泄漏已计入 $A_1$。

## 轮廓的一致控制

设
$$
             k_g(t)=\frac1{2\sqrt\pi}
                         \int_{\mathbb R}e^{-ipt}g(p)dp .
$$
则在 $t\ge0$ 上有
$$
 \begin{aligned}
   |K_L-k_g h|+|\partial_t(K_L-k_g h)|
                 +|\partial_r(K_L-k_g h)|
         &\le \frac{C}{L}(1+t)^{-4}(1+|Y|+r)^{-8},\\
                   |k_g|+|k_g'|&\le C(1+t)^{-4}.
 \end{aligned}                                                      \tag{9}
$$
值及导数在零端都取右值。给出具体界的理由，以便用于紧片下界。第一类 $g$ 和 $(-i/p)g$ 的逆 Fourier 变换在正侧均为指数衰减的多项式组合，由部分分式或指数卷积即得。第二类直接用零端消失阶及无穷远的快降，按分部积分得到相同的四次幂界。对 (5) 在参数 $1/(Lp)$ 展开常数、一次两项后，余下积分的乘子为
$$
          -\frac{g(p)}{L^2p^2}
                    \int_0^1(1-\theta)e^{-i\theta A/(Lp)}A^2 h\,d\theta .
$$
这份乘子及其再乘 $p$ 或施以 $\partial_r$ 的版本，在带权 $(1+|Y|+r)^8$ 的一致范数中都有至四阶的 $p$ 导数可积，上界 $C/L^2$。以下给出检验。

对 $0\le j\le6$，$e^{-izA}A^j h$ 及其一次 $r$ 导数的该带权范数至多为 $C_h(1+|z|)^{12}$，$z$ 实。确实 $h$ 的 Fourier–Hankel 变换是末变量光滑偶的快降函数。由紧支且离零，用径向 Laplace 算子反复分部积分；微分核时可用 (8) 后的 $j_d$ 积分表示，任一固定阶导数在实轴上至多线性增长。反变换时把 $(1+Y^2+r^2)^6$ 移至谱变量，用
$(1-\partial_k^2-\partial_m^2-(2d-1)m^{-1}\partial_m)^6$
作用于谱高斯相位与快降函数的乘积。末变量光滑偶保证零端无边界项，所得加权积分上界为 $C_h(1+|z|)^{12}$。反变换核及其一次 $r$ 导数至多再付 $(1+r)$ 及固定谱多项式，足够给上述八次权。因而余项在 $p\to0$ 的至四阶导数中，群项至多付 $C |p|^{-20}$，而 $g$ 及其 $j$ 阶导数为 $O(|p|^{n-\Delta-j})$ 或更好。$|p|\ge1$ 时乘 $p$ 后仍有 $O(|p|^{-2})$ 的可积尾。由此按四次分部积分得到 (9)。

回到 (6)，令 $r=(q^2+t/L)^{1/2}$，则 $dx=dt/(2r^2)$。所以
$$
 \begin{aligned}
      N(f_L(Y,q,\cdot))\le C q |K_L(0,Y,q)|
      + C q^{1-d}\int_0^\infty\big(&r^{d-2}|K_L|
              +r^d|\partial_t K_L|\\
                          &+ L^{-1}r^{d-1}|\partial_r K_L|\big)dt .
 \end{aligned}                                                      \tag{10}
$$
对 $q\ge1$，由 $r\ge q$ 及 (9)，右侧至多为 $C(1+|Y|+q)^{-5}$。对 $q<1$，可用 $C(1+|Y|)^{-4}q^{1-d}$。具体地，在 $r$ 有固定正下界时直接用 (9)，而在 $h$ 恒为零的小 $r$ 区间，最奇异的一项只需
$$
       L^{-1}\int_0^\infty(q^2+t/L)^{d/2-1}(1+t)^{-4}dt
               \le L^{-d/2}\int_0^\infty t^{d/2-1}(1+t)^{-4}dt .
$$
因 $d>0$，此式一致有限。上述两段平方可积，完成 (2)。

同一上界还说明 $f_L$ 随 $(Y,q)$ 在 $q>0$ 按 $N$ 连续，并且在这些变量的紧片上一致有
$$
       f_L(Y,q,\cdot)\ \longrightarrow\,
            \sqrt2\,q\,h(Y,q)\,k_g(2q^2\,\cdot)
                                      \quad\text{按 }N .           \tag{11}
$$
确实在 $x$ 紧段用 (6)、(9)，函数和一阶导数均收敛；在大 $x$ 段按 (10) 估计，用 $t\ge2q^2 x$ 即有一致小尾。
