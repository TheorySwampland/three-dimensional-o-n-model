# 球内体积公式有严格正的双曲卷积模型

**独立推导，待复核。** 取[临界稀有球面 (1)、(4)](../oddgain/volume.md)给出的体积等式和二点核。本页构造同时满足这两组读数的正函数族。它说明单用体积饱和及二点核不能排除三能逃逸。下文不把这族函数认作 XY 的实际球面角记录，不预设它有全部子球算子的正性。

## 归一

在实单位球 $B$ 上用曲率 $-1$ 的双曲距离 $d$，
$$
 \begin{aligned}
      t=d(0,z)&=2\operatorname{artanh}|z|,\\
      \cosh^2(d(z,w)/2)
          &=\frac{1-2z\cdot w+|z|^2|w|^2}
                  {(1-|z|^2)(1-|w|^2)},\\
      d\omega(z)&=\frac{d^3 z}{\kappa(1-|z|^2)^3},\qquad
             \kappa=|B|=4\pi/3 .
 \end{aligned}                                                      \tag{1}
$$
此测度对保球共形变换不变，径向边缘为 $\frac38\sinh^2t\,dt$。例如用双曲面坐标
$x=((1+|z|^2)/(1-|z|^2),\,2z/(1-|z|^2))$，双曲度量的线元是 $2|dz|/(1-|z|^2)$，(1) 的测度是其体积除以 $8\kappa$。置
$$
 \begin{aligned}
 K(t)&=\operatorname{sech}^6(t/2),\\
 F(p)&=\left(\Gamma(2+\mathrm i p)\Gamma(2-\mathrm i p)/2\right)^{1/2},
                       \qquad p\in\mathbb R,\\
 q(t)&=\frac1{2\pi}\int_{\mathbb R} e^{-\mathrm i pt}F(p)\,dp,\qquad
 \phi(t)=-\frac{16}{3}\frac{q'(t)}{\sinh t}.
 \end{aligned}                                                      \tag{2}
$$
$\phi$ 在零点取连续延拓。则 $\phi$ 是偶的光滑正函数，在 $[0,\infty)$ 严格递减，且
$$
  \boxed{\begin{aligned}
   \int_B\phi(d(x,z))\,d\omega(x)&=1,\\
   \int_B\phi(d(x,z))\phi(d(x,w))\,d\omega(x)&=K(d(z,w)).
  \end{aligned}}                                                   \tag{3}
$$
在一维 Fourier 变换 $\widehat h(p)=\int e^{\mathrm i pt} h(t)\,dt$ 下有
$$
           \widehat{\sinh(t)\phi(t)}(p)=16\mathrm i p F(p)/3 .
                                                                    \tag{4}
$$
带 $|\Im p|<2$ 内取 (2) 的解析正根，(4) 在此带保持成立。

取 $\sigma=\omega$、$v(x)=\phi(d(x,0))$，
$$
                 v_z(x)=(1-|z|^2)^{-3}\phi(d(x,z)).
$$
则 $\int v\,d\sigma=\|v\|_2^2=1$ 且
$$
       \frac1\kappa\int_B v_z(x)\,d^3 z=1,\qquad
       \langle v_z,v_w\rangle=(1-2z\cdot w+|z|^2|w|^2)^{-3},\qquad
       \int v_z\,d\sigma=(1-|z|^2)^{-3}.
$$
第一、三式由 (3) 首行，第二式由 (1) 和 (3) 末行。这一实现中的 $v$ 不是指标的倍数。

## 一维正根

由 $\Gamma$ 的 Euler 乘积，或对 $\Gamma(2\pm\mathrm i p)$ 同时用递推至 $n+1\pm\mathrm i p$ 再取极限，
$$
                \sqrt2 F(p)=\prod_{j=2}^\infty(1+p^2/j^2)^{-1/2}.
$$
取独立标准实高斯 $Z_j$，令 $A=\sum_{j\ge2} Z_j^2/j^2$。该和几乎处处正且有限。右端即 $E e^{-p^2 A/2}$，故
$$
         q(t)=\frac1{\sqrt2}E\!\left[
                   (2\pi A)^{-1/2} e^{-t^2/(2A)}\right].            \tag{5}
$$
任取足够多的起始项下盖 $A$，由有限维高斯的径向积分得所有负矩有限，故 (5) 可任意求导，Fourier 积分绝对收敛。$E e^{bA}<\infty$ 于 $b<2$，由乘积可直接看出。因此对于每个 $k\ge0$ 和 $0<a<2$，
$$
                         |q^{(k)}(t)|\le C_{k,a} e^{-a|t|}.
$$
实际先把导数的多项式吸收进任意小比例的高斯指数，再用
$(1-\epsilon)t^2/(2A)\ge a|t|-a^2 A/[2(1-\epsilon)]$。这也给 (4) 的解析带。由 (5)，$-q'(t)/t$ 在非负轴严格正、严格递减且光滑偶延拓，乘 $t/\sinh t$ 仍有这些性质，得到 $\phi$ 的正性与单调性。直接分部积分得 (4)。

## 径向乘积

对径向可积函数 $h$ 写
$$
          \mathscr F h(p)=\frac38\int_0^\infty h(t)
                       \frac{\sin(pt)}{p\sinh t}\sinh^2t\,dt .
$$
零点按极限取值。实 $p$ 时中间因子绝对值至多一，$p=\mathrm i$ 时它恒等于一。对 $\phi$，指数尾给可积性。由 (2) 分部积分得到 $\mathscr F\phi=F$，特别 $F(\mathrm i)=1$。对 $K$，有
$$
      \sinh t\,K(t)=-\frac{d}{dt}\operatorname{sech}^4(t/2).
$$
再用 $y=e^t$ 作一维积分，得到
$$
 \begin{aligned}
    \mathscr F K(p)&=\frac{3}{16}\int_{\mathbb R}
                \operatorname{sech}^4(t/2)e^{\mathrm i pt}\,dt\\
       &=3\int_0^\infty y^{1+\mathrm i p}(1+y)^{-4}\,dy
         =F(p)^2 .
 \end{aligned}
$$
径向卷积的变换相乘可直接核对。固定两条长度 $r,s$，夹角的余弦 $a$ 在 $[-1,1]$ 均匀，另边 $t$ 满足
$\cosh t=\cosh r\cosh s-\sinh r\sinh s\,a$。则
$$
    \frac12\int_{-1}^1\frac{\sin(pt)}{p\sinh t}\,da
           =\frac{\sin(pr)}{p\sinh r}\frac{\sin(ps)}{p\sinh s}.
$$
由不变性和平移中心，先在一次积分的角方向用此式，再用另一次径向积分，就得到 (3) 左下式的变换为 $F^2$。两边连续、在原点有界、按双曲体积可积，因而乘 $\sinh t$ 后奇延拓是一维可积函数。正弦变换单射给 (3)。

## 临界尾

还有精确渐近
$$
     q^{(k)}(t)\sim (-2)^k\sqrt{3/\pi}\,t^{-1/2}e^{-2t},\qquad
     \boxed{\quad
          \phi(t)\sim\frac{64}{3}\sqrt{3/\pi}\ t^{-1/2}e^{-3t}
                  \quad(t\to\infty).
     \quad}                                                        \tag{6}
$$
给出细节，因为第一指数矩处的收敛性在此是临界的。令 $Z'_j$ 再为一组独立标准高斯。$\sqrt2 q$ 是 $\sum_{j\ge2} Z_jZ'_j/j$ 的概率密度，由 (5) 即得。去掉 $j=2$ 后，余项的密度 $h$ 及所有导数可按上文用每个 $a<3$ 的指数上盖，并有
$$
     \int e^{2t} h(t)\,dt=\prod_{j=3}^\infty(1-4/j^2)^{-1/2}=\sqrt6 .
$$
$j=2$ 一项的密度为
$$
                    g(t)=\frac2\pi\int_0^\infty
                                      e^{-2|t|\cosh u}\,du .
$$
确实固定一枚高斯后作变量代换 $x^2=2|t|e^u$ 即得。对 $t>0$ 送 $t\to\infty$，将积分变量改为 $w/\sqrt t$，由 $\cosh u\ge1+u^2/2$ 和支配收敛得 $g(t)\sim(\pi t)^{-1/2}e^{-2t}$。现用 $\sqrt2\,q^{(k)}=g*h^{(k)}$，在卷积中 $y\le t/2$ 时 $g(t-y)/g(t)\le C e^{2y}$，故这一段除以 $g(t)$ 的极限为
$\int e^{2y}h^{(k)}(y)\,dy=(-2)^k\sqrt6$。余段用 $|h^{(k)}(y)|\le C e^{-a y}$，$2<a<3$，再分 $|t-y|\le1$ 和其余部分，用 $g$ 局部可积及在远处的指数上界，贡献为 $o(g(t))$。这就证明 (6)。

所以 $\phi(d(x,0))d\omega(x)$ 的距离正指数矩在指数严格小于一时有限，在一处已发散。球内密度 $v_z(x)$ 在固定 $x$ 下趋向边界时反而趋零，因为 $d(x,z)$ 与 $d(0,z)$ 只差有界量而 (6) 还有 $t^{-1/2}$。因而不能从体积饱和和二点核直接推断某个正的逐记录边界密度。
