# 三荷的共同辅助方向与有限远端的背景开迹

**研究推导，待复核。** 三维零场最近邻铁磁 XY，取 $\beta_\chi$ 自由态。记 $C(P)$ 为整数荷矩，点名表示单位正荷，$G(x)=C(x-0)$，
$$
 k_j(t)=C(j\cdot0-jt e_1),\qquad g_t=k_1(t),\qquad
 b_t=\sqrt{k_2(t)},\qquad d_t=b_t/g_t,\qquad
 \gamma_t=\sqrt{k_3(t)g_t}/k_2(t).
$$
用最大范数。称 $t$ 合格，指固定 $3/2<\rho<3,\ C_0<\infty$ 后有
$\max_{l\le t}(l/t)^\rho b_l\le C_0 b_t$。在这样的尺度，[普通、二荷及一访的比较](../../embedding/association/residence-power.md#结论)可用，$g_t\asymp X_t/t^3$，$X_t=\sum_{Q_t}G$。$g,b$ 在 $t$ 的固定倍率上有双向比较。下面的界**不要求三荷本身有倍增性**。常数只依赖固定几何及合格常数。

## 三枚方向任意的负腿

有绝对常数 $c_*>0$，记 $t^-=\max(1,\lfloor c_* t\rfloor)$。若 $t$ 合格，$|a|,|b|,|c|\ge t$，则
$$
 \boxed{\qquad
   C(3\cdot0-a-b-c)
       \ \lesssim\ \sqrt{k_3(t^-)}\,g_t^{3/2}
       \ \lesssim\ \gamma_{t^-} b_t^2 g_t .
 \qquad}                                                          \tag{1}
$$
三点可重合，可在原点的相反方向，也不设外径上界。

从 $(3,2,1)$ 的带号置换中均匀取 $D$。给定 $z\ne0$，若能找到一个格点镜面法向 $n$（带号坐标或带号的两坐标之和），使
$$
             n\cdot z\ge |z|/2,\qquad n\cdot D\ge1 ,
$$
就称方向可用。记 $J=\{i:|z_i|\ge |z|/2\}$，$m=|J|$。有任何 $i\in J$ 满足 $D_i z_i>0$ 即可用。若 $|D_l|=3$ 的坐标 $l\notin J$，取 $|z_i|=|z|$，则
$n=\operatorname{sgn}(D_l)e_l+\operatorname{sgn}(z_i)e_i$ 可用。故失败概率至多 $(m/3)2^{-m}\le1/6$。对 $a,b,c$ 取同一个可用的 $D$，法向允许不同。

写 $x=0,\ p=tD,\ q=2tD,\ H(i,j)=C(2x-i-j)$。由[有限桥下界 (1)](../../embedding/association/harmonic-bridge.md#结论)，$H(p,q)\gtrsim b_tg_t$。对任意两枚原负腿 $z,z'$，由[一访三角 (2)](../drift/cone.md#小锥和两端)得
$$
 H(z,z')\le G(z)A(z')+A(z)G(z')\lesssim g_t b_t ,
$$
其中 $A$ 为普通无限臂一访。最后一步用[一访平滑上界 (1)](../../embedding/association/residence-power.md#结论)，在 $s\ge t$ 上 $\max_{l\le s}(l/s)^\rho b_l\lesssim b_t$。

把 $3x-a-b-c$ 与 $2x-p-q$ 作[开迹交换](../../large-charge/dipole.md)，从差向的 $x$ 出发，则
$$
  C(3x-a-b-c)H(p,q)
       \le\sum_{z\in\{a,b,c\}} H(z',z'') C(3x-p-q-z) ,
$$
按标签求和，$z',z''$ 为余下两枚。三个输出各有一个可用法向。以 $n\cdot w=\lfloor t/4\rfloor$ 为镜面，三枚负腿在同侧，相对原点的镜距、每枚负腿与任意负腿镜像的距离都至少为 $c_* t$。反射 Cauchy 后对三负腿侧用复 Wick，上界即 $\sqrt{k_3(t^-)}\,C g_t^{3/2}$，其中三荷镜像二点用[轴向位置比较](../../large-charge/pointmirror.md)。这给出 (1)，小的 $t$ 用常数补齐。特别，处理相反方向时没有用三荷轴值的相对平移估计。

## 两枚同点负腿及反射平方

在 $|u|\ge t,\ |y|\asymp t$ 时，缩小前面的 $c_*$ 以容纳固定几何，则
$$
  L_y(u):=C(3x-u-2y)\lesssim
                \sqrt{k_3(t^-)}\, b_t\sqrt{g_t}.                  \tag{2}
$$
取 $p=2y$，将 $3x-u-2y$ 与 $2x-p-y$ 交换，
$$
          L_y(u) H(p,y)
                 \le H(y,y) C(3x-u-p-y)+ H(u,y)L_y(p) .
$$
第一项用 (1) 和 $H(y,y)\lesssim b_t^2$。第二项中的 $p,y$ 在同一方向，取 $y$ 最大坐标法向以镜面隔开 $x$ 与 $p,y$。反射 Cauchy 后用[镜后加一枚同号端 (5)](../../embedding/association/harmonic-chart.md#反射后多放一个标签)，得 $L_y(p)\lesssim\sqrt{k_3(t^-)}b_t\sqrt{g_t}$。再用 $H(u,y)\lesssim b_tg_t,\ H(p,y)\gtrsim b_tg_t$ 即证。

设 $y=\vartheta x,\ v=\vartheta u$，$x,u$ 在镜面同侧，且 $|u|\ge t,\ |y|\asymp t,\ |v-u|\ge t$。可取坐标整面、半整面或面对角镜面。则
$$
 \boxed{\qquad
              C(3x-3y-u+v)\lesssim k_3(t^-)\,g_t .
 \qquad}                                                          \tag{3}
$$
事实上写 $T_j=C(j(x-y)-u+v),\ k_j=C(j(x-y))$，则
$$
 k_{j-1}T_j\le k_j T_{j-1}+C(jx-(j-1)y-u)^2 .
$$
这是对 $T_j,k_{j-1}$ 从差向 $x$ 出发交换，落在 $y$ 或 $u$，后者给出两个反射读数。由普通 Wick，$T_1\lesssim g_t^2$。先在 $j=2$ 用 $H(u,y)\lesssim b_tg_t$，得到 $T_2\lesssim b_t^2 g_t$。再在 $j=3$ 用 (2) 即得 (3)。

## 有限远端的望远镜

取二进 $r\le R/8$，暂设 $[r,R]$ 内所有二进尺度合格。置
$$
  y=4Re_1,\qquad F_y(i,j)=C(3x-i-j-y),\qquad
  E(r,R)=\frac1{d_r}
     \sum_{\substack{r\le t\le R\\ t\ {\rm 二进}}} d_t\gamma_{t^-}.
$$
若 $|u|=r,\ 2r\le |v|\le3r$，则
$$
  \boxed{\qquad
           F_y(u,v)\lesssim g_R b_r^2 E(r,R) .
  \qquad}                                                          \tag{4}
$$
这里保留实际远腿 $g_R$。[远端系数的分端比较 (3)](../../embedding/association/third-series.md#保留两枚不同的负端)在送远以前给
$$
  F_y(i,j) H(p,q)\le H(i,j)F_y(p,q)
       + C(3x-i-j-p)H(y,q)+C(3x-i-j-q)H(y,p).
$$
确实两表相减后从负端 $y$ 读回，起点只可能是 $x,p,q$。在尺度 $t$ 取第一对为 $te_2,2te_2$，第二对为 $2te_2,4te_2$，在第一步也可取第一对为 $u,v$。两项 $H$ 分母均 $\gtrsim g_t b_t$，而 $H(y,q),H(y,p)\lesssim g_R b_t$，用[近腿估计 (1)](../../embedding/association/residence-power.md#结论)。所以由 (1)
$$
       \frac{F_y(i,j)}{H(i,j)}\le
             \frac{F_y(p,q)}{H(p,q)}+C g_R d_t\gamma_{t^-}.
$$
在 $t=R$ 用 (1) 结束，乘回 $H(u,v)\lesssim g_r b_r$ 即得 (4)。若 $d_t/d_r\lesssim(r/t)^\delta$，则 (4) 的 $E$ 可换成
$C_\delta\max_{r\le t\le R}(r/t)^{\delta/2}\gamma_{t^-}$。

## 只剩一条有背景的开迹

仍取上述位置和合格性。要求 $d_R/d_r$ 小于固定的充分小常数，令
$$
  B=2x-u-y,\quad
  \theta_y(u)=\frac{L_y(u)}{b_r\,k_2(4R)},\quad
  S_r=\{v:2r\le|v|\le3r\}.
$$
在[背景开迹 (1)](../../switch/background.md#定理)中用 $B$ 及 $x\to y$，按总质量归一，写 $p(v)$ 为访问 $v$ 的概率，$N_r=\sum_{v\in S_r}p(v)$。在有限盒定义开迹，单点访问及 $N_r$ 均取自由穷竭极限。则
$$
 \boxed{\qquad
       \max(g_r\gamma_{4R},\gamma_{4R}^2)\lesssim\theta_y(u)\lesssim1,\qquad
       \theta_y(u) N_r\lesssim X_r E(r,R) .
 \qquad}                                                          \tag{5}
$$
第一组按[一枚反号标签](../winding/third.md#只有一枚反号标签留在内端)的两端反射。该处 $I_3\lesssim(d_r\gamma_{4R})^{-1}$，$J_2=L_y(u)/k_2(4R)\ge J_3$。用 $I_3J_3\ge G(u)^2\gtrsim g_r^2$ 得 $J_2\gtrsim g_r b_r\gamma_{4R}$，另由 $J_2\le J_1$ 得上界。若 $u$ 有法向分量，反射所需的两团直径仍至多 $r$，同一双端裂腿界适用。另按[经另一端的一访 (1)](../endpoint/shell.md#经另一端的一访)，$J_2\ge k_3(4R)H(u,y)/k_2(4R)^2$，给出 $\gamma_{4R}^2$ 这一项。第二组从精确的一访
$$
            p(v)=\frac{F_y(u,v)\, C(2x+v-u-2y)}
                               {L_y(u) H(u,y)}
$$
出发。由[无穷远三角 (2)](../drift/cone.md#小锥和两端)，$H(u,y)\gtrsim g_R b_r$，因为 $A(u)/G(u)\asymp d_r$ 而 $A(y)/G(y)\lesssim d_R$。交换给出
$$
 g_{4R} C(2x+v-u-2y)
        \le k_2(4R) C(x+v-u-y)+H(u,y) C(2y-x-v).
$$
右侧第一项用 Wick 至多 $C k_2(4R)g_R g_r$。第二项用[远点二荷和近团的逐点上界](../pole/exponent.md#两端的逐点上界)
$C(2y-x-v)\lesssim k_2(4R)/d_r$，以及 $H(u,y)\lesssim g_R b_r$，同样足够。由此 $p(v)\lesssim g_r E(r,R)/\theta_y(u)$，求和得到 (5)。

因而，在 $d_t/d_r\lesssim(r/t)^\delta$ 的区间，若能在上述背景下证明 $N_r\gtrsim X_r$，则
$$
       \max(g_r\gamma_{4R},\gamma_{4R}^2)\lesssim\max_{r\le t\le R}
                          (r/t)^{\delta/2}\gamma_{t^-}.
$$
背景在两个有限端不对称，且含有一枚额外的近负腿。零背景的同一壳求和确实与 $X_r$ 可比，因为一访为 $G(x-v)G(v-y)/G(x-y)$。一般背景仅凭开迹连通性立刻有 $N_r\ge r$，这尚未达到需要的下界。
