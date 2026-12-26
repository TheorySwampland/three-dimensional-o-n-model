# 有界压强曲率仍允许大幅负响应

**方法的限度，待复核。** 以下是压强函数的例子，没有构造最近邻自旋模型。目的在于检验[负响应积分](budget.md#温度窗内实际负部的上界)和[一次倒数的变差](level.md#不限倍数的变化)所用的解析输入。全部温度限制在固定正紧区间内，$x$ 是逆温度减一个固定常数。

## 两个限制

写 $p(x,h)$ 为例子的压强，$P=p(x,h)-p(x,0)$，$M=p_h$，$S_h=M/h$，$S=S_{0+}$，$f=S^{-1}$。使用
$$
                    \overline V=\frac{[-\partial_x P]_+}{3P}.
$$
两个例子都满足以下条件。

* $p$ 关于温度和场联合凸，偶于场，$h>0$ 时实解析，$M(x,0+)=0$，$M(x,+\infty)=1$。温度二阶导数在小场及零场有统一上界。
* 有连续的 Lee–Yang 频率表示
  $$
          S_h=\frac{2}{\pi}\int_0^\infty
                  \frac{dv}{\rho_x(v)^2+h^2},
       \qquad |\rho_x(v)-\rho_y(v)|\le C |x-y|.
  $$
  $v\mapsto\rho_x(v)$ 单调。$S<\infty$ 时满足
  $$
        0\le S-S_h-h\partial_h S_h
                      \le C S\min\{1,h^{6/5}S^{11/5}\}.
                                                                    \tag{1}
  $$
* 在发散集上 $M\asymp h^{5/11}$、$P\asymp h^{16/11}$，$0<h\le1$。

**整个温度区间都发散。** 可以使 $p(x,0)=x^2$，且对一个固定区间 $J$ 及所有小场有
$$
           \boxed{\qquad
             \int_J\overline V(x,h)\,dx\asymp h^{-8/11}.
                   \qquad}                                        \tag{2}
$$
这给出[带权平方积分 (6)](budget.md#温度窗内实际负部的上界)只代入弱场下界时的全阶损失。连只要求负部为对数阶也不能由这些条件推出。

**只在一点发散。** 对任意 $1\le p_0<4/3$，可以使发散集只含 $x=0$，而 $f$ 在右邻域有无穷 $p_0$ 次变差。此例在零点两侧的零场压强都实解析，零场一阶导数整体 Lipschitz。

## 频率与场的选取

令 $a=5/11$，固定大整数 $L$，置
$$
        b_n=L^{-11n},\qquad k_n=L^{8n}=b_n^{-(1+a)/2},
        \qquad \Psi(s)=e^{-s}-2e^{-2s}+e^{-3s}.
$$
置 $w(t)=\min(t^a,1)$ 及
$$
    F(R)=\frac1\pi\int_0^\infty w(t)\log(1+R^2/t^2)\,dt .
$$
对 $R>0$，$F$ 实解析。取 $R=\sqrt{Y(x)^2+h^2}$，其中第一个例子 $Y=0$，第二个例子 $Y=x^j$，$j\ge2$ 为充分大的偶整数。定义
$$
   p(x,h)=x^2+F(R)+
          \epsilon\sum_{n\ge1}b_n^{1+a}\cos(k_n x)\Psi(R/b_n).
                                                                    \tag{3}
$$
$\epsilon>0$ 固定且充分小。只要 $R>0$，在局部复邻域可取 $\Re R>c>0$，每项的指数衰减压过 $\exp(k_n |\Im x|)$，故有上述解析性。$\Psi(0)=\Psi'(0)=0$，级数连同一阶导数在实紧集上一致收敛。$F'(0)=0$，故在 $R=0$ 亦为 $C^1$。

由 $\int_0^\infty\cos(ut)/(t^2+R^2)\,dt=\pi e^{-R u}/(2R)$ 对 $u\ge0$ 的公式，有
$$
      S_h=\frac2\pi\int_0^\infty
                       \frac{w_x(t)}{t^2+Y^2+h^2}\,dt,
       \qquad
      w_x(t)=w(t)-\epsilon\sum_n b_n^a\cos(k_n x)\Phi(t/b_n),
$$
其中 $\Phi(u)=\cos u-4\cos(2u)+3\cos(3u)$。因 $|\Phi(u)|\le C\min(u^2,1)$，在 $b_n=t$ 两侧分别求几何级数，得 $w_x\asymp w$。再令 $v=\int_0^t w_x(r)\,dr$，则 $\rho_x(v)=\sqrt{Y(x)^2+t_x(v)^2}$。原函数对温度的导数满足
$$
     \left|\partial_x\int_0^t w_x(r)\,dr\right|
       \le C\epsilon\sum_n b_n^{(1+a)/2}\min((t/b_n)^3,1)
       \le C\epsilon\min(t^{(1+a)/2},1).
$$
第一步用 $\Phi$ 的原函数有界。除以 $w_x(t)$ 得 $|\partial_x t_x(v)|\le C$，所以频率速度有界。

小 $R$ 时 $S_h\asymp R^{a-1}$。$Y\ne0$ 时全部频率至少为 $|Y|$，故 (1) 的左侧至多 $C S\min(1,h^2/Y^2)$，这已足够。$Y=0$ 时即得所述发散点的幂。大场极限由 $F'(R)\to1$ 和级数的指数衰减得到。

## 联合凸性

为完整起见，$F'(R)=(2/\pi)\int_0^\infty w(Rt)/(1+t^2)\,dt$，故
$$
        F''(R)=\frac{2a}{\pi} R^{a-1}
                                \int_0^{1/R}\frac{t^a}{1+t^2}\,dt .
$$
小 $R$ 时 $F'\asymp R^a$、$F''\asymp R^{a-1}$，大 $R$ 时 $F''\asymp R^{-2}$。$Y$ 非负凸，故 $d^2 R\ge0$，这里 $d^2$ 表示沿任意实方向取二阶导数。

对 (3) 的级数去掉 $\epsilon$ 后记为 $H(x,R)$，两个自变量暂时独立。由 $\Psi(s)=O(s^2)$、$\Psi'(s)=O(s)$ 在零点成立，各阶在无穷远指数衰减，有
$$
        |H_{xx}|\le C,\qquad |H_{RR}|\le C F'',\qquad
        |H_R|\le C F',\qquad |H_{xR}|\le C\sqrt{F''}.
$$
确实首项只须估计 $\sum_n|\Psi(R/b_n)|$，其余三项按 $b_n\ge R$ 与 $b_n<R$ 分开，在小 $R$ 得到的幂依次为 $a-1,a,(a-1)/2$。大 $R$ 时全部指数衰减。于是
$$
            |d^2 H(x,R(x,h))|\le C\big[(dx)^2+
                              F''(R)(dR)^2+F'(R)d^2R\big].
$$
这证明 $\epsilon$ 充分小时的联合凸性。经过 $R=0$ 的直线用一阶连续性拼接。小场的 $p_{xx}$ 也有界。确实对 $Y=x^j$，小 $R$ 处 $|R_x|\le C R^{1-1/j}$、$|R_{xx}|\le C R^{1-2/j}$，所以两个 $F$ 项都至多为 $C R^{1+a-2/j}$。这也给出零场一阶温度导数的 Lipschitz 界。

## 负部达到上界

取 $Y=0$ 和 $J=[0,2\pi]$，仍按需平移到正逆温度。对小 $h$ 取 $b_n\le h<b_{n-1}$。$\partial_x P$ 的积分为零，而它在第 $k_n$ 个正弦上的积分绝对值恰为
$$
                \pi\epsilon b_n^{(1+a)/2}\Psi(h/b_n)
                                 \ge c_L h^{(1+a)/2}.
$$
这里 $1\le h/b_n\le L^{11}$，$\Psi$ 在这个固定闭区间严格为正。故负部的积分至少有同一阶。反过来直接对 (3) 求导并分成 $b_m\ge h$ 与 $b_m<h$，有 $|\partial_x P|\le C h^{(1+a)/2}$。结合 $P\asymp h^{1+a}$ 得 (2)。

## 一次倒数的变差

改用 $Y=x^j$。看 $2b_n\le Y\le3b_n$ 的正半轴小区间，长为 $c_j b_n^{1/j}$。$S$ 中第 $n$ 项为
$$
       \epsilon b_n^{a-1}\cos(k_n x)
                     \frac{\Psi'(Y/b_n)}{Y/b_n}.
$$
最后因子在 $[2,3]$ 上严格为负且模有正下界。取 $L$ 充分大，所有其它振荡项的绝对值之和至多为这一个下界乘 $\epsilon b_n^{a-1}/4$。确实较大的 $b_m$ 有 $\sum_{m<n} b_m^{a-1}\le C L^{-6} b_n^{a-1}$，较小的 $b_m$ 有指数衰减。底项 $F'(Y)/Y$ 在相距 $\pi/k_n$ 的两点间的变化至多 $C_j b_n^{a-1}/(k_n b_n^{1/j})$。故对充分大的 $n$，相邻的余弦极值点间 $S$ 的变化至少为 $c\epsilon b_n^{a-1}$。由 $S\asymp b_n^{a-1}$ 知 $f$ 的变化至少为 $c'\epsilon b_n^{1-a}$。

这些区间互不相交，且每段有至少 $c_j k_n b_n^{1/j}$ 个相邻极值对。因此该段对 $p_0$ 次变差至少贡献
$$
              c_{j,\epsilon,p_0}
                  b_n^{1/j-(1+a)/2+(1-a)p_0}.
$$
只要 $p_0\le4/3-11/(6j)$，沿 $n$ 求和便发散。选择 $j$ 即得所述限制。在这个例子上，即便零场压强曲率在发散点附近有统一上界，也无法仅凭这些条件把[格点的 $4/3$ 次变差](level.md#不限倍数的变化)改为一次变差。
