# 一般角权的双通道方差比较

## 结论

固定 $d=N-1\ge6$。令 $x=1+t$，在 $[-1,1]$ 上考虑
$$
     d\nu(t)=\mathrm{const}\cdot(1-t^2)^{d/2-1}K(x)\,dt,\qquad
     H=(\log K)' .
$$
$K$ 可以是任意有限零场球面铁磁网络的两端有效权，假设两端由正权路径连通。更一般地，以下只需 $H$ 非零，且在 $[0,2]$ 上为
$$
             J+\sum_i c_i/(x+r_i),\qquad J\ge0,\quad c_i,r_i>0
$$
的 $C^2$ 极限。铁磁网络满足该条件，见[外端角权](shift.md#外端角权)。置
$$
  g=\mathbb E_\nu t,\quad m=1+g,\quad n=1-g,\qquad
  d\rho=\frac{2-x}{n}\,d\nu,\qquad
  \beta=\frac{\operatorname{Cov}_\rho(x,xH)}
                   {\operatorname{Var}_\rho x}.
$$
则 $\beta>0$。取[指数角权](uniform-tilt.md)的和、差两个通道 $M_+,M_-$，以这里的 $\nu$ 计算。对每个实 $f\in L^2(\nu)$ 有
$$
       \boxed{\quad M_+(f,f)+M_-(f,f)
                     \le\frac{2d}{\beta}\operatorname{Var}_\nu f .\quad}   \tag{1}
$$
若 $H$ 非常数，只有常数函数取等号。若 $H$ 恒等于 $J>0$，等号恰为仿射函数，且此时 (1) 在 $d\ge2$ 即成立。

回归斜率 $\beta$ 对给定 $\rho$ 随 $H$ 线性相加。每份非恒定角权的贡献为正。特别地，若有直边 $e^{Jt}$，即使另有任意背景也有 $\beta\ge J$。还可将右侧的方差换成[协方差积分权](angular-matrix.md#一个外积压缩)下的 $\int W(s)f'(s)^2\,ds$。本结论要求两个通道用同一个函数。任意两组独立函数适用的增广比较还需要控制它们的相互关系。

## 角权与矩

下文以 $E$ 表示 $\nu$ 期望。$H$ 不增，$a(x)=xH(x)$ 递增且凹。这些性质由单根即得。$a(0)=0$，$a$ 非常数，故所给 $\beta>0$。有 $0<g<1$。写
$$
 \begin{gathered}
  \delta=t-g,\quad W_0=mn,\quad v=E\delta^2,\quad k=E\delta^3,\quad
  z_0=\frac{W_0-v}g,\quad z=\frac d\beta ,\\
  A_+=\frac n{d+m},\quad A_-=\frac m{d+n},\quad
  B_+=A_+m^2-v,\quad B_-=v-A_-n^2,\\
  e=\frac{(d+n)B_-}{d n v},\qquad
  k_0=-(2g+z_0)v+\frac{g z_0^2}d,\qquad
  \lambda=\frac{k_0-k}v .
 \end{gathered}
$$
令 $\mu=E_\rho x=m-v/n$，$V=\operatorname{Var}_\rho x$。用
$$
              E[(1-t^2)F']=E[(dt-(1-t^2)H)F]                         \tag{2}
$$
分别代入 $1,x$，可得
$$
 \bar a=E_\rho a=\frac{dg}{n},\qquad
      C=\operatorname{Cov}_\rho(x,a)
          =\frac{(d+n)B_-}{n^2}=\frac{d e v}n>0.
$$
因此 $B_->0$，又
$$
      z=\frac{n V}{e v},\qquad
      n V=n v-k-\frac{v^2}n,\qquad
      \lambda=e(z-z_0).                                             \tag{3}
$$
最后一式由前两式代入。另一方面，令 $d\omega=(1-t^2)d\nu/(W_0-v)$，(2) 给出
$$
 E_\omega H=d/z_0,\qquad
 (W_0-v)\operatorname{Cov}_\omega(t,H)
     =dv-(W_0-v)+\frac d{z_0}(2gv+k)
     =-\frac d{z_0}v\lambda .
$$
故 $z\ge z_0$，且若 $H$ 非常数则严格。

## 两个同均值比较

下面将用
$$
            0<e<\min\left(g,\frac{d+2}{2d}\right).                   \tag{4}
$$
先说明一般的一维比较规则。两个连续概率密度若零阶与一阶矩相同，并且密度差依次为 $-,+,-$，则前者方差较小。将差乘以在两变号点为零的首一二次多项式再积分即可。若两密度不同，匹配低阶矩会强迫至少两次变号。同理零至二阶矩相同时，变号次序 $+,-,+,-$ 给出三阶矩较小。允许有零区间，切点在其中任选。

先比较 $U=2-x$ 与相同均值 $n$、形状参数 $d/2$ 的 Gamma 分布。前者密度除以后者，所得比的对数在 $(0,2)$ 上是凹函数，因为 $\log K$ 凹，且 $d\ge2$。在右侧区间 $(2,\infty)$ 前者为零，故密度差按 $-,+,-$ 变号。因此
$v<2n^2/d$，等价于 (4) 的第二个上界。

再比较 $K$ 与同均值的 $e^{Jx}$。从 $J=0$ 增至无穷，指数族的均值由一严格增至二，故能匹配。由 $\log K$ 凹，原方差不大于指数族的。当以 $g$ 为变量时，指数族方差 $v_*$ 满足
$$
 v_*\frac{dv_*}{dg}=-(2g+z_*)v_*+g z_*^2/d,\qquad
                z_*=(W_0-v_*)/g .
$$
这是 (2) 在指数族的应用。取 $v_0=nW_0/(d+n-dng)$，并将 $z_*$ 也换成 $(W_0-v_0)/g$。方程左侧减右侧等于
$$
       \frac{d g n^3 m}{(d+n-dng)^3}
              [\,d(1-ng)^2+n^3-2\,]>0 .
$$
这里 $1-ng\ge3/4$。在零处 $v_0,v_*$ 都取值 $1/(d+1)$，一次导数均为零，二次展开给
$$
     v_0-v_*=\frac{d(d-1)}{(d+1)^2(d+3)}\,g^2+O(g^3).
$$
此系数也可用均匀球面的二、四阶投影矩直接计算。故首次接触比较给 $v\le v_*<v_0$，即 (4) 的第一个上界。特别地，$v<W_0/(d+1)$，故 $B_+>0$，并且 $z_0>n$。

## 反向倾斜与三阶矩

为控制 $V$，令 $d\sigma$ 正比于 $d\rho/x$，因而
$$
       d\sigma=\mathrm{const}\cdot x^{d/2-2}(2-x)^{d/2}K(x)\,dx .
$$
记 $r=E_\sigma x,\ u=2-r,\ w=\operatorname{Var}_\sigma x$。先证
$$
         w\le\frac{r u^2}{4+u},\qquad
                     E_\sigma[(x-r)^3]\ge-2w^2/u.                      \tag{5}
$$
对第一式，仍以匹配 $r$ 的指数权比较方差。指数族由 $J=0$ 的 $r=1-2/d$ 起，至 $r=2$。它的方差 $w_*$ 满足
$$
  w_*=ru-\frac{dr-d+2}J,\qquad
   w_*\frac{dw_*}{dr}=(2-2r)w_*-\frac{d w_*}J+\frac{dr-d+2}{J^2}.
$$
这是对 $x(2-x)$ 乘密度做分部积分再求导所得。在第二式代入
$w_0=ru^2/(4+u)$ 与 $1/J=(ru-w_0)/(dr-d+2)$，左侧减右侧为
$$
   \frac{4 u^2 r}{(u+4)^3(dr-d+2)}
              [\,d(5u^2-8u+8)+2u^2-8u-16\,]>0 .
$$
方括号在 $d=6$ 已严格正。在起点 $w_*/(ru)=1/(d+1)<u/(4+u)$，故由首次接触比较得到第一式。

对第二式，仍考察 $U=2-x$，这次在 $\sigma$ 下取律。令 $D=d/2+1$。先与形状 $D$、均值 $u$ 的 Gamma 分布比较，因剩余因子 $(2-U)^{d/2-2}K(2-U)$ 对数凹，得 $w<u^2/D$。再用 Gamma 分布同时匹配 $u,w$，其形状 $\alpha=u^2/w>D$。两密度之比的对数 $L$ 满足
$$
        U^2 L''(U)=\alpha-D-\Big(\frac d2-2\Big)
                 \frac{U^2}{(2-U)^2}+U^2 H'(2-U) .
$$
最后一项不增，逐个单根可见。因此 $L$ 先凸后凹。密度差至少有三次变号，且从正开始，在 $U\ge2$ 上为负。故恰为 $+,-,+,-$，原律三阶中心矩至多为 Gamma 的 $2w^2/u$。改回 $x$ 得 (5)。

考虑双份积分
$$
        T=\operatorname{Cov}_\rho((x-\mu)^2,a).
$$
$T/C$ 是 $x+y-2\mu$ 在下列权下的均值，
$$
    \mathbf1_{x>y}(x-y)^2
             \frac{a(x)-a(y)}{x-y}\,d\rho(x)d\rho(y).
$$
除以 $\mathbf1_{x>y}(x-y)^2d\sigma(x)d\sigma(y)$ 后，重权因子逐坐标不减。确实，略去常数，它是 $xy[a(x)-a(y)]/(x-y)$，对指数项为 $Jxy$，单根项为
$c_i r_i x y/[(x+r_i)(y+r_i)]$。故重权只会提高所求均值。这里使用[单极比较](slope.md#单极比较)中同一双份权的正关联，它直接来自 $(x-y)^2\mathbf1_{x>y}$ 的保序二阶子式非负。

将未重权的均值展开，用 $\mu=r+w/r$ 得
$$
  \frac TC
    \ge 2(r-\mu)+\frac{E_\sigma[(x-r)^3]}w
    \ge-\frac{4w}{ru}
    \ge-(2-\mu).
$$
最后一步把 (5) 第一式代入 $2-\mu=u-w/r$。在 $\rho$ 下对 $(x-\mu)x(2-x)$ 乘密度作一次分部积分，即有
$$
       (d+2+\bar a)V=\mu(2-\mu)+(2-\mu)C-T .
$$
从而 $V\le (2-\mu)(\mu+2C)/(d+2+\bar a)$。

综上，写 $D_0=d(1-ne)+n$，将 $v=n W_0/D_0$ 代入，得到所需的有限区间
$$
 \begin{aligned}
        z_0&=\frac{d W_0(1-ne)}{g D_0}\le z\le z_1,\\
        z_1&=\frac{d n(1+ne)[d(1-ne)+2]}{e(d+2n)D_0}.
 \end{aligned}                                                       \tag{6}
$$

## 两次 Schur 补

令 $M=M_++M_-$。因常数是零方向，可设 $Ef=0$。置
$$
  A=E(\delta f),\quad f=A\delta/v+u_0,\quad
  E u_0=E(\delta u_0)=0,\quad B=E(\delta^2u_0),\quad
  K_0=\frac{2 B_+ B_-}{B_++B_-}.
$$
恒有
$$
    \frac{M(f,f)}2
        =(z_0+\lambda)\frac{A^2}v
                           +E(\delta u_0^2)+\frac{(B-\lambda A)^2}{K_0}. \tag{7}
$$
确实，由[两个通道的显式展开](angular-matrix.md#增广条件的两个算子)，其左侧为
$$
 \begin{aligned}
   E(\delta f^2)+\tfrac12(A_--A_+)A^2
     &+\frac{(E\delta^2 f+(1-A_+)m A)^2}{2 B_+}\\
     &+\frac{(E\delta^2 f-(1-A_-)n A)^2}{2 B_-}.
 \end{aligned}
$$
代入 $E\delta^2 f=B+(k_0/v-\lambda)A$ 即得 (7)。其中 $k_0$ 只由 $g,v$ 决定，不要求 $K$ 为指数角权。

设 $q=g+z>1$。由 (3)、(4)，$z-z_0-\lambda=(1-e)(z-z_0)\ge0$。又设 $b_0$ 为 $\delta^2$ 在 $\{1,t\}^\perp$ 上的正交投影，$L$ 是乘以 $t$ 在该空间的压缩。对 (7) 的最后一项用带权 Cauchy 不等式，其余项分别为 $A^2,u_0$ 提供权。于是 (1) 等价于
$$
     \langle b_0,(q-L)^{-1}b_0\rangle+
                          \frac{v e^2(z-z_0)}{1-e}\le K_0.            \tag{8}
$$
$z=z_0$ 时 $A$ 列完全消去，(8) 中第二项按零解释。

记 $R=E[1/(q-t)]$。按[预解式的两次分块](uniform-tilt.md#两次-Schur-补)，(8) 的第一项等于
$$
                   v(z-k/v)-\frac{v^2}{z-1/R} .
$$
纯代数恒等式
$$
         v z_0-k_0-K_0=\frac{v^2}{a_0},\qquad
                        a_0=\frac{g W_0}{d+2g^2}
$$
仅用 $g,v$。结合 $k=k_0-e v(z-z_0)$，(8) 等价于
$$
       R\le R_*=\frac1{z-v/H_*},\qquad
                H_*=\frac v{a_0}+\frac{z-z_0}{1-e}.                  \tag{9}
$$
这里 $z_0>a_0$，例如代入 $v<W_0/(d+1)$ 即可。

## 预解式的回归上界

以 $b=\bar a-\beta\mu=(dg-\beta(W_0-v))/n\ge0$ 记截距。由 $a$ 凹，残差 $a(x)-\beta x-b$ 与 $1,x$ 在 $\rho$ 下正交，对每个凸函数 $\phi$ 都满足
$$
                E_\rho[(a-\beta x-b)\phi]\le0 .
$$
若残差非零，其符号次序为 $-,+,-$，将 $\phi$ 减去通过两切点的直线即得。

在 (2) 中取 $F=1/(q-t)$，用上述回归上界估计
$E[(1-t^2)H F]=n E_\rho[a F]$。再把 $E F^2$ 从下方用 $F$ 在 $\{1,t\}$ 上的投影模平方估计，由 $1-q^2<0$ 得
$$
 \begin{gathered}
       P(R)\ge0,\\
       P(y)=(1-q^2)\left[y^2+(zy-1)^2/v\right]
           +[-(d-2)q+\beta(1-q^2)+b(1-q)]y+d-1+\beta(g+q)+b .
 \end{gathered}                                                       \tag{10}
$$
$P$ 在 $y\ge1/z$ 上严格递减，且 $R\ge1/z$。下面证明 $P(R_*)<0$，遂得 (9) 的严格形式。若 $\lambda>0$，(7) 中所有余下方向都有严格正的权，因此 (1) 仅常数取等号。若 $\lambda=0$，则 $H$ 恒定，仿射项取等号。

## 整系数证书

把 $g,e,d$ 固定，将 $z$ 视作变量。用
$$
 \begin{gathered}
      H_1=(1-e) D_0 H_*
              =D_0 z-n[d(1+eg)-2g(1-e)],\\
      R_1=z H_1-(1-e)n W_0,\qquad R_*=H_1/R_1,\qquad
      \mathcal P(z)=z D_0 R_1^2 P(R_*) .
 \end{gathered}
$$
在 $P$ 中按定义取 $\beta=d/z$ 及相应的 $b$。$\mathcal P$ 是整系数多项式，关于 $z$ 为三次，首项系数和常数项分别是
$$
           eW_0(d+2n-ne)D_0^2,\qquad d^2e(1-e)n^5 m^2(2-ne),
$$
都严格正。故其在 $z>0$ 上严格为负的集合至多是一个区间。只需证明 $\mathcal P(z_0)$ 和 $\mathcal P(z_1)$ 均严格负。

对 (6) 中的两个端点，分别用原式的分子、分母 $w,h$，展开
$$
             - h^3\mathcal P(w/h)/d^2 .
$$
置 $a=(d+2)/(2d)$。按 (4) 将区域分两部分，$s,r,u$ 均非负，取 $d=6+u$，另取
$$
 \begin{aligned}
       g<a   &\qquad g=\frac{a s}{1+s},\quad e=\frac g{1+r},\\
       g\ge a&\qquad g=\frac{a+s}{1+s},\quad e=\frac a{1+r}.
 \end{aligned}
$$
清去正分母，所得四个多项式的非零系数全正。在 $u=r=0$ 时仍有正系数项，第二种代入在 $s=u=r=0$ 时也严格正。完整的[整数展开程序](tilt-check.py)直接构造 $\mathcal P$ 并断言两个端点系数及所需符号。依次给出以下次数、项数与最小非零系数。

| 端点 | 区域 | 次数 $(u,s,r)$ | 项数 | 最小非零系数 |
|---|---|---|---|---|
| $z_0$ | $g<a$ | $(24,20,7)$ | 3975 | 3888 |
| $z_0$ | $g\ge a$ | $(25,10,7)$ | 2288 | 7776 |
| $z_1$ | $g<a$ | $(31,24,8)$ | 6624 | 56700 |
| $z_1$ | $g\ge a$ | $(31,10,8)$ | 3167 | 56700 |

这就证明了 $P(R_*)<0$，从而完成 (1)。

## 维数门槛

对本页开头放宽的角权，整数 $d=2,3,4,5$ 确实不能统一满足 (1)，甚至将 $\beta$ 换成直边强度也不行。先允许一个根位于零，取
$$
             K(x)=x^c e^{Jx},\qquad c\in\mathbb N,\quad J>0 .
$$
显然 $a(x)=c+Jx$，故 $\beta=J$，$B_-=n^2 J V/(d+n)$。令下标零代表 $J=0$ 的极限，试取
$$
                      f=(2-x)(\mu_0-x).
$$
有 $E_0 f=0$ 且 $\operatorname{Var}_{\nu_0}f>0$。在 (7) 前后给出的通道展开中，用中心化的 $f-E f$。当 $J\downarrow0$ 时，除分母为 $B_-$ 的一项外，各项都有界。由于 $B_-(0)=0$，有 $\mu_0=m_0-v_0/n_0=2-(1+A_-(0))n_0$，从而剩下一个秩一项。具体为
$$
  \lim_{J\downarrow0}\frac{J M(f,f)}{2d\operatorname{Var}_\nu f}
     =\frac{(d+n_0)E_0 f^2}{2d n_0^2 V_0}
     =\frac{d+n_0}{2d n_0}
         \left[2-\mu_0-\frac{E_{\rho_0}(x-\mu_0)^3}{V_0}\right].
$$
这里 $n_0=d/(d+c)$，$x/2$ 在 $\rho_0$ 下服从参数
$(d/2+c,d/2+1)$ 的 Beta 分布。代入其前三矩，极限是
$$
                   \frac{d+2}{2d}+\frac{2(c-1)}{d(d+c+3)} .
$$
只要 $(6-d)c>d^2+d-2$，这个数就超过一。例如四个维数都可取 $c=30$。先固定充分小的 $J>0$，再将 $x^c$ 换成 $(x+\epsilon)^c$，充分小的 $\epsilon>0$ 保持严格反例，并使角权落入本页所给的一般类。这一步利用 $B_\pm$ 对固定正 $J$ 严格正及积分的连续性。

这些反例只检验由根位置刻画的角权类。尚未证明它们能由实际球面铁磁网络实现。若把方差另换为积分梯度能量，以上秩一测试也需重新计算。
