# 一近两远的真三荷在零比时也有相对极限

**研究推导，待复核。** 用[三荷传递](../replica/cube.md#结论)的全部假设，特别是有限 $N\ge3$、三维最近邻球面、偶周期磁化率端点、W 及[两端和三荷内向界](../replica/majorization.md#假设与结论)，先送热力学极限。本页不需要[接入臂三荷](retain.md)的额外频率假设。记 $c_l=b_l/(\sqrt2 g_l),\ \tau_l=\sqrt{k_l}/(\sqrt6 g_l^{3/2})$，
$$
 B_m(f_1,\ldots,f_m)
       =\frac1{m!}\left\langle z_0^m
                                \prod_{i=1}^m\bar z_{f_i}\right\rangle,
 \qquad h_l(i)=\frac{\phi(i/l)}{l^3 g_l}.
$$
$\phi$ 非负光滑，支于 $(2,3)^3$，满足 $(G*\phi)(0)=1$。可在各档将 $h_l$ 再除以 $V(0,h_l)$，不改变相对极限。

## 结论

若 $r\ll s$ 是上述二进两尺度，$s g_s/(r g_r)\to1$，则
$$
 \boxed{\qquad
        \frac{B_3(h_r,h_s,h_s)}{\tau_r(c_s/c_r)}
                                  \longrightarrow 1 .
   \qquad}                                                         \tag{1}
$$
正极限比的情形已由[一近两远式 (2)](../replica/cube.md#结论)得到，下面专证 $c_s/c_r\to0$。只用到该页给出的**绝对**误差及三荷比的乘法性。此处不将极限为零的两个读数直接相除。

## 半平面和传递的三个输入

对非负窗 $p_i$，令 $f=\sum_i z_i p_i$。在每个 $\operatorname{Im}z_i>0$ 时
$$
                      \operatorname{Im}\frac{B_3(f^3)}{B_2(f^2)}
                                                       \ge0 .
                                                                    \tag{2}
$$
确实在原图冻结两枚 $z_0$，加反端源 $-\mathrm i\bar z_f$ 及额外正端源 $-\mathrm i u z_0$，在 $u=0$ 处常数与一阶分别是 $-B_2(f^2)$、$B_3(f^3)$。用[额外一对的交错证明](../arrival/slab.md#额外一对与根交错)或直接用该稳定函数的对数导数即得。非负窗可有重叠。允许给分子、分母各乘任意正常数，按系数取极限后在分母不为零处仍成立。对其余变量取实值，只须先加小正虚部再去掉。因此关于单一变量的实轴单极点，其留数都非正。

对区间中任意两档 $p\ll q$，用[单远端 (4)](../replica/majorization.md#一根远磁腿)及[三荷传递 (1)–(2)](../replica/cube.md#结论)，记 $\lambda_{pq}=c_q/c_p$。则
$$
 \begin{aligned}
     B_2(h_p^2),\ B_2(h_p,h_q)&\sim c_p,\\
     B_3(h_p^3),\ B_3(h_p^2,h_q)&\sim\tau_p,\qquad
     B_3(h_p,h_q^2)/\tau_p=\lambda_{pq}+o(1),\\
     \tau_q/\tau_p &=\lambda_{pq}^3+o(1).
 \end{aligned}                                                       \tag{3}
$$
后三个重复腿式在有界倍率时按固定倍率读数成立。区间覆盖由[共同纪录的延续](../replica/majorization.md#向外延续三荷纪录)，任意子区间仍有该页的共同常数。所有子区间的 $\lambda_{pq}\le1+o(1)$，且相邻比一致趋一。因而当 $\lambda_{pq}\to0$ 时，还有
$$
                           \tau_q/\tau_p\le C\lambda_{pq}^{5/2}.
                                                                    \tag{4}
$$
确实把区间在相对当前首档的 $c$ 比首次不超过 $1/2$ 处逐个切开。每段完整步的比一致趋向 $1/2$，故第三行对全部完整步逐个给 $\tau$ 比至多相应 $\lambda^{5/2}$。余段的 $\lambda$ 有正底，付一次固定常数。相乘即得，无须对 $o(1)$ 求和。

## 先排除相对比无界

设
$$
          A_{p,q}=\frac{B_3(h_p,h_q^2)}{\tau_p\lambda_{pq}} .
$$
反设 $A_{r,s}$ 无界，在 $[r,s]$ 中选择使 $A_{p,s}$ 最大的一档，以它改称 $r$。沿子列 $A_{r,s}\to\infty$，由 (3) 必有 $c_s/c_r\to0$。先取固定 $x=1/2$，令 $t$ 为 $c_t/c_r$ 首次不超过 $x$ 的二进档，写 $y=c_s/c_t$。于是
$$
       r\ll t\ll s,\quad c_t/c_r\to x,\quad y\to0,\qquad
         D_{r,t,s}=\frac{B_3(h_r,h_t,h_s)}{\tau_r}=O(1) .
$$
末项用三次式的实根性，$B_3(h_r,(h_t+h_s)^2)$ 按第一项系数由三根的算术平均上控，见[两枚外腿上界 (6)](../replica/majorization.md#交错后的乘积比较)。

代 $f=X h_r+Y h_t+(T/y)h_s$ 入 (2)。将三次式乘 $y/(3\tau_r A_{r,s})$、二次式乘 $y/(2 c_r)$，取子列 $A_{t,s}/A_{r,s}\to a\in[0,1]$。由 (3)、(4) 约去两式共有的 $T$ 后，极限商是
$$
                         \frac{T(x X+x^3 a Y)}{X+xY+xT/2}.
$$
确实三次式的 $T^3$ 项只须 $\tau_s/\tau_r=o(y^2)$，两枚 $h_s$ 的项用实际的 $A$，一枚 $h_s$ 的项除以 $A_{r,s}$ 后消失。取实 $Y,T$，作为 $X$ 的函数，极点留数为
$$
                   T\big[(x^3a-x^2)Y-x^2 T/2\big]\le0 .
$$
这迫使 $xa=1$，矛盾。因此 $A_{p,s}$ 对区间内所有 $p$ 一致有界。

## 三枚不同尺度

取子列 $A_{r,s}\to A$，对任一固定 $0<x<1$ 按相同方法选 $t$，再取子列，使
$$
                     D_{r,t,s}\to D,\qquad A_{t,s}\to B .
$$
$D,B$ 可以依赖 $x$，但有共同上界。先用
$f=Xh_r+Yh_t+Zh_s$ 及 (2)，将分子除 $\tau_r$，分母除 $c_r$。所得极限为
$$
       \frac{X^3+3X^2Y+3xXY^2+x^3Y^3+3Z(X^2+2DXY+x^3Y^2)}
            {X^2+2XY+xY^2+2Z(X+xY)} .
$$
对实 $X,Y$，关于 $Z$ 的实分式行列式非负，即
$$
  3(X^2+2DXY+x^3Y^2)(X^2+2XY+xY^2)
             -2(X^3+3X^2Y+3xXY^2+x^3Y^3)(X+xY)\ge0 .
$$
取 $Y=1,\ X=u x$，令 $d=D/x$，除以 $3x^3$ 得
$$
 (u^2+2du+x)(1+2u+xu^2)
               -\tfrac23(3u^2+3u+xu^3+x)(1+u)\ge0 .
$$
取 $u=-1/4$ 得 $d$ 在 $x\downarrow0$ 时有界，因 $d\ge0$。对任一极限 $d_*$，有
$$
             (4d_*-3)u^2+2(d_*-1)u\ge0\qquad(u\in\mathbb R).
$$
故
$$
                 D/x\longrightarrow1\qquad(x\downarrow0).           \tag{5}
$$

## 再看很大的最远窗

仍用 $f=Xh_r+Y h_t+(T/y)h_s$，这次不除 $A_{r,s}$。与上次大窗的计算相同，由 (4) 及共同有界性，得到
$$
             \frac{X^2+2DXY+x^3Y^2+T(xAX+x^3 BY)}
                          {X+xY+xT/2}.
$$
作为 $X$ 的函数，取实 $Y,T$，在 $X=-xY-xT/2$ 的留数必须非正。除以 $x^2$ 是
$$
         (1-2d+x)Y^2+(1-d-A+xB)YT+(1/4-A/2)T^2\le0 .
$$
由 (5) 令 $x\downarrow0$ 得
$$
                     A^2\le 2A-1 .
$$
所以 $A=1$。这证明了 (1)。

## 一枚三荷加一枚近反腿的远镜方向

取 $p_r=\sqrt{g_r} h_r$，$y=se_1$，$\Sigma$ 为第一坐标 $s/2$ 的整面。记 $\eta=g_s/g_r,\ \lambda=c_s/c_r$，
$$
                  U=\frac{z_0^3\bar z_{p_r}}{\sqrt{k_r}\,\eta},
                       \qquad V=\frac{z_0^2}{b_s} .
$$
则在 $\lambda\to0$ 时，
$$
                 \boxed{\qquad
                   \|U/\lambda-\sqrt3\,V\|_\Sigma\to0 .
                     \qquad}                                       \tag{6}
$$
确实 $H=\langle U,V\rangle_\Sigma$，$\|V\|_\Sigma=1$。由[近反腿式 (7)](../replica/majorization.md#一枚三荷和一枚近磁腿的远镜范数)和 (4) 得
$$
       0\le\|U\|_\Sigma-H\lesssim(\tau_s/\tau_r)/\lambda
                             =O(\lambda^{3/2}) .
$$
用同一页的普通径向窗 $u$ 替换 $y$ 的真二荷，误差 $o(\|U\|_\Sigma)$。两枚 $u/V(0,u)$ 可以按[外窗相对替换](../reconnect/interlace.md#只留一根近腿时换外窗)换成两枚 $h_s$，该证明在此只需三荷的普通单点投影和固定标签后的实根性，不限分量数。故由 (1)，
$$
           H=\sqrt3\,\lambda(1+o(1))+o(\|U\|_\Sigma).
$$
吸收即得 (6)。特别
$$
   \langle z_0^3\bar z_{p_r}\bar z_y^2\rangle
         \sim\sqrt3\sqrt{k_r}\,\frac{b_s^2}{b_r}.
$$
