# 任意一批末端上的实际割线与方环

**原格定理，研究推导待复核。** 三维自由 XY 在 $\beta_\chi$，以[实际周期压强](../modular/mean.md)记 $P_k,\sigma$，令
$$
       \ell=\log2,\qquad q=1,\qquad
       \omega(v)=(1+|\log v|)^{-q},\qquad \delta=q/(1+q).
$$
使用[转矩给的割线估计](../selection/torque.md#直臂力和有限割线)、[相切圆角](cap.md)和[方环闭口](ring.md)。本页的所有读数都是原格共同旋转及平移平均，不要求压强均值有界或其增长率为零。

## 有号公式和取等

给定 $k\ge1$，$0<v\le1/16$。对任意可测 $I\subset[0,k\ell]$，$m=|I|\ge1$，记 $\mathbb E_I$ 为在 $I$ 上均匀取末端 $t$。有
$$
 \boxed{\begin{aligned}
   \mathbb E_I\, |D_*(e^t)+N(2e^t)/2|
                 &\lesssim m^{-\delta}P_k,\\
   \mathbb E_I\left|
        \int_0^t [F_v(s)-X(s)]\,ds+\frac{N(2e^t)}{2\pi}
                               +\frac{D_*(1)}\pi\right|
                 &\lesssim [m^{-\delta}+\omega(v)]P_k .
 \end{aligned}}                                                     \tag{1}
$$
这里 $F_v=E_r(vr)/v$ 是[有限长度割线](extension.md#从直臂到正多边形)，$X=r[s_*-s(2r)]$ 用完整条带率。$D_*$ 是扣周长后的圆盘熵。$N$ 是[方环中的两个相离横梁、给定两侧竖臂](ring.md#方环只剩闭口)的条件互信息。

因此在任何 $m\to\infty$、$v\to0$ 的选取上，将有号积分除以 $P_k$，与 $-N(2e^t)/(2\pi P_k)$ 的差在这些末端的 $L^1$ 中趋零。尤其该积分的正部自动趋零，负部与 $N/(2\pi P_k)$ 的差也趋零。要使有号均值渐近非负，恰须 $\mathbb E_I N(2e^t)=o(P_k)$。在 $P_k=O(k)$ 且末端取在 $c k\le t\le k\ell$ 时可以改成除以 $t$，因为 $P_k\gtrsim k$。由[方环开缝](../guard/ring.md)及[逐档几何费用 (11)](../selection/bootstrap.md#闭口与局部求和)已有 $N(a)=O(1)$，故该项消失。上式不把局部时间窗的积分负部等同于整前缀有号积分的负部。

## 每次将边数加倍

用[正多边形变分](../selection/polygon.md#结论)的 $f_n,C,A_b$。对于 $n=2^j$，$j\ge1$，记
$$
             z_j=t-j\ell,\qquad C_j(t)=f_n(t)+2n A_{\pi/n}(z_j).
$$
存在与 $j$ 无关的[可用费用](corner.md#局部式) $L$，在负时间延为常数，使得
$$
               |C_{j+1}(t)-C_j(t)|\lesssim L(z_j).                  \tag{2}
$$
关键是先把角的一阶矩截到边长的尺度。若在每次都积到整个外径，便会重复付中间各级的误差。

具体取 $b=\pi/n$，将每根支线的法向角 $\theta$ 换为两根 $\theta\pm u/2$，$0\le u\le b/2$，支线均切于半径 $R=e^t$ 的圆盘。按[分边路径](../selection/polygon.md#一条边分成两条)，新边长为
$R[\tan(u/2)+\tan((b-u)/2)]$，与 $R/n$ 同阶。每个顶点到两邻点的距离、局部相合半径与中段直线余量都可取 $R/n$ 的固定倍数。为看统一性，每个顶点的径向角在两法向中间，相邻顶点的径向角间隔恰为 $b/2$。沿连接两顶点的边其径向角单调，径向距离在 $[R,\sqrt2R]$；故非邻接的边不能进入顶点处半径 $c R/n$ 的盘，边的中部也有同一比例余量。零端有平角标记。法向角速度有界，顶点半径 $R/\cos(b_i/2)$ 的导数为 $O(R/n)$，平分线方向不动。

因此逐边应用[角度变分](corner.md#角度变分)的证明。每一半边速度为 $O(R/n)$，局部式的误差每半边为 $O(L(z_j))$，角的总积分延长到无穷及一阶矩的上端换到 $R/n$ 也只用这一级费用。边数为 $4n$，参数区间长度 $b/2$，故整段只付 $O(L(z_j))$，主项给
$$
  f_{2n}(t)-f_n(t)
          =2n A_b(z_j)-4n A_{b/2}(z_j)+O(L(z_j)).
$$
把后一项截到 $z_{j+1}$，用 $K(\pi-u,l)\le B_0(l)$，只需再付 $O(L(z_j))$，从而得 (2)。同理 $|C_1-C|\lesssim L(t)$。因各级余量比例已固定，$L$ 允许对有界的自变量位移预先取共同上盖。

## 转回圆盘与方环

取充分大的固定下限 $j_0$。对 $j\ge j_0$、$n=2^j$ 和 $b=\pi/n$，由[一直圆到内切盘 (5)](cap.md#同向的圆角一直圆到内切盘)，
$$
         D_*(e^t)- f_n(t)= 2n E_b(t)+O(L(z_j)).
$$
确实 $\tan(b/2)$ 与 $1/n$ 之比有共同正上下界。由[角矩的可和上界](../selection/torque.md#用一条固定阶梯同时控制所有小角)及[圆角费 (3)](../selection/tip.md#圆角的单侧上界)，
$$
       n A_b(z_j)+n|E_b(t)| \lesssim j^{-q} P_k
                    \qquad (0\le t\le k\ell).
$$
结合 (2) 和[方形基准 (4)](ring.md#方环只剩闭口)，得到逐个末端、逐个边数的式子
$$
 \boxed{\quad
        |D_*(e^t)+N(2e^t)/2|
                 \lesssim j^{-q}P_k+\sum_{i=0}^j L(t-i\ell).
 \quad}                                                             \tag{3}
$$
右侧的有限和只用过去和当前的局部费用。在 $I$ 上积分再除以 $m$，费用和至多为 $C(j+1)P_k/m$，负时间部分用 $m\le k\ell$ 和 $P_k\gtrsim k$。令 $j=j_0+\lceil m^{1/(1+q)}\rceil$ 得 (1) 第一行。最后是[真实圆盘和有限臂](../modular/sweep.md)的恒等式
$$
       \int_0^t(F_v-X)
          =\frac{D_*(e^t)-D_*(1)}\pi-\int_0^t(Y-F_v).
$$
末项非负且不超过 $C\omega(v) P_k$，见[短臂 (6)](../selection/torque.md#直臂力和有限割线)。这证明第二行。
