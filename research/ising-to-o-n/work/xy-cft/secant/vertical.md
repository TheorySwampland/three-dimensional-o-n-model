# 把有隙光滑双肩的竖直读数换成尖角读数

**原格定理，研究推导待复核。** 三维自由 XY 的 $\beta_\chi$，在真空上作[共同转角与格胞平移](../modular/mean.md)。转矩中的弧段有 $\sin\phi$ 和 $\cos\phi$ 两份投影。下面的第二份直接用横坐标作[双侧力平衡](../modular/force.md#平面轮廓)的变量。

## 两次固定一侧

取实连续边界图 $g$，由有限条线段、射线和圆弧拼成，各处按 $y<g(x)$ 取图形。设 $g(0)=0$。记原图为 $J$，右侧换成 $0$ 后的图为 $A$，左侧换成 $0$ 后为 $B$。沿图上点取根增量 $p$。定义
$$
  \begin{aligned}
      V(g)
        &=\int_{x<0}(p_A-p_J)\,dx+\int_{x>0}p_A\,dx\\
        &=\int_{x>0}(p_J-p_B)\,dx-\int_{x<0}p_B\,dx .               \tag{1}
  \end{aligned}
$$
每个差都在两图相同的边上取。按[互补和两端的斜率](../modular/complement.md#无限轮廓的互补增量和两端的斜率)，等式只是
$\int p_J\,dx=\int p_A\,dx+\int p_B\,dx$，因水平图的根增量为零。每个积分都绝对收敛，末端直线用半圆盘尾即可。

若 $g_1\le g_2$ 在 $x<0$，$g_1\ge g_2$ 在 $x>0$，则
$$
                              V(g_1)\ge V(g_2).                      \tag{2}
$$
事实上固定左段时用 (1) 第一行，右段增高使 $p_J$ 下降。固定右段时用第二行，左段降低使 $p_J$ 增大。因此 (2) 也允许同时改变两段。$g$ 在左方非正、右方非负时即有 $V(g)\ge0$。

## 留一段水平直边

取 $a>0,\ 0<b\le1/16$。右侧在 $0<x<a$ 为零，在 $x\ge a$ 为
$q_{R,b}(x-a)$，用[同向和反向的图形](join.md#两种力)的记号，左侧以 $g(-x)=-g(x)$ 确定。$R=0$ 即为斜率 $\tan b$ 的射线，记该图为 $g_0$，其它为 $g_R$。有
$$
                             V(g_R)\le V(g_0).
$$
这是因为 $q_{R,b}(z)\le z\tan b$。在左曲线上从接点向外读弧长 $l$，切线与水平线夹角为 $\phi$，在射线上恒为 $b$。记
$$
       d(l)=p_A-p_J,\qquad
       K^R(u)=p_A(-a+u),\qquad p^R(u)=p_J(-a+u)
$$
其中 $K^R$ 定义于 $u>0$，$p^R$ 只在 $0<u<a$ 使用。则
$$
  V(g_R)=\int_0^\infty \cos\phi\,d(l)\,dl
                    +\int_0^\infty K^R(u)\,du-\int_0^a p^R(u)\,du .
$$
且 $0\le p^R\le K^R$。上界用反单调性即可。沿中央从左至右读取根时，下方条件在根坐标系中递增，因为 $g_R$ 不减，且关于中点根增量换号，由半周转动和互补即知。因此左半中央段的读数非负。

用[两折点](../selection/straight.md#共线起步)的 $F_b$，令 $K_b(u)=K(\pi-b,u)$，$m_b(t)=\int_0^{e^t}uK_b(u)\,du$。在 $R=0$ 时上式第一项正是 $\cot b\,F_b(2a)$，由[两侧力的相同积分](join.md#两种力)或沿中心反射即得。$K^0=K_b$。故有
$$
  \boxed{\begin{aligned}
      &a\int_0^\infty\cos\phi\, d(l)\,dl+
         a\int_0^\infty K^R(u)\,du-\int_0^a(a-u)p^R(u)\,du\\
      &\quad \le a\cot b\,F_b(2a)+a\int_a^\infty K_b(u)\,du
                         +a\int_0^a[K_b(u)-p^0(u)]\,du
                         +\int_0^a uK^R(u)\,du .
  \end{aligned}}                                                    \tag{3}
$$
前三项是 $aV(g_0)$，最后一项只用了 $p^R\le K^R$。它也至多 $m_b(\log a)$，因为孤立左肩图包含左侧尖角且右段相同。

特别，(3) 消去了光滑肩在 $\phi\downarrow0$ 时不带角权的 $d$。剩余的中央段
$$
                  Q_b(a)=\int_0^a [K_b(u)-p^0(u)]\,du
$$
仍可能来自紧邻左折点的根。由[角的局部式](corner.md#局部式)有 $aQ_b(a)\le C L(\log a)$ 于 $a\ge1$ 成立。若须保留随 $b$ 下降的尺度费用，还需加强这一项。此处没有以 $K_b(u)$ 的总积分代替其局部差的衰减。
