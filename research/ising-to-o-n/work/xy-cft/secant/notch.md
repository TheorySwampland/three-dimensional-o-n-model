# 用一条短弦读盘内两处变化的条件信息

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。使用[同弦圆盘](crescent.md)、[局部初斜率 (1)](uniform.md#局部初斜率)及[原格两端余量](rim.md)。这里先把两处向内变化放在稍小的盘外，只留原盘上两处角宽趋零的小缝。用短弦分别支付两处缝的条件费用，得到[一阶模相消](average.md)的向内版本。全程不需要伸缩不动或圆反演。

## 短弦处的一份小帽

固定 $0<a<b$，取 $r\in[a,b]$，$D_r$ 是半径 $r$ 的盘。给定方向用 $-e_1$，取 $C_0,c_0>0$ 为任意固定常数。取小的 $g,h>0$，要求 $h/g^2$ 充分小。设 $U_r,Y_r$ 是盘内两片，
$$
 \begin{gathered}
        U_r,Y_r\ \subset\ \{r-C_0 h<|z|<r\},\\
        \angle(U_r,-e_1)\le C_0 g,\qquad
                         \angle(Y_r,-e_1)\ge c_0 .
 \end{gathered}
$$
角度限制逐点读取。只要求各开片按[物理曲线拼合](../cofinal/conditional.md#平面曲线的拼合)允许的方式拆合。对所有磁聚点的同一物理网，有
$$
    \boxed{\quad
        \int_a^b\delta_{D_r\setminus(U_r Y_r)}(U_r:Y_r)\,dr
                                      \lesssim h g\log(e/h)+h^2 .
          \quad}                                                     \tag{1}
$$
这里和下文各积分可用上积分，实际读数只须有相应可测上盖。$U_r$ 可为整只缝，$Y_r$ 可同时含几个远处角段。

像[同弦的两个增量](crescent.md#同弦的两个增量)一样，取固定半弦长 $p=C_1 g$，$C_1$ 充分大。设 $c=\sqrt{r^2-p^2}$，把盘移到圆心 $(c,0)$。新坐标为 $(x,y)$，盘方程 $x^2+y^2<p^2+2cx$，左、右两部分为 $L_c,R_c$。在 $x<0$，记
$$
           \xi_c(y)=c-\sqrt{c^2+p^2-y^2},\qquad q=p-|y|.
$$
$L_c$ 为 $|y|<p$ 内 $\xi_c(y)<x<0$ 的部分。取固定 $0<c_-<a/2$、$c_+>2b$，再取 $c_*>c_+$。在 $c_-\le t\le c_*$ 上一致有
$$
       -\xi_t(y)\asymp p q,\qquad
             |\xi_t'(y)|\lesssim p,\qquad |\xi_t''(y)|\lesssim1 .
                                                                    \tag{2}
$$
整个 $U_r$ 位于 $L_{c_-}\setminus L_*$，其中 $L_*=L_{c_*}$。确实 $|y|\le b C_0 g\le p/4$，且
$$
    x\le c-r+C_0 h+C_2 g^2\le-c_2 p^2
$$
由 $p^2=(r-c)(r+c)$，先取 $C_1$ 大，再取 $h/g^2$ 小。$c_*$ 充分大便有 $U_r\cap L_*=\varnothing$；又 $U_r\subset L_c\subset L_{c_-}$。对 $Y_r$，有 $x\ge c_3>0$，$c_3$ 与小参数无关，由角余量及 $c/r\to1$。故
$$
                Y_r\subset R_c\setminus R_{c-C_3h}
$$
取固定充分大的 $C_3$。确实向下改 $c$ 时，盘方程的右边减少 $2 C_3hx$，超过带内径向余量。

### 截住弦的两端

取 $\epsilon\asymp h^4$，使 $p/\epsilon$ 为二的整数幂。把 $L_c\setminus L_*$ 内 $q<\epsilon$ 的两端合记为 $Z_c$。取光滑 $0\le\chi\le1$，在 $(-\infty,1/2]$ 为零，在 $[1,\infty)$ 为一，置
$$
   E=\{|y|<p,\quad \xi_{c_*}(y)
          +\chi(q/\epsilon)[\xi_{c_-}(y)-\xi_{c_*}(y)]<x<\xi_{c_*}(y)\}.
$$
$E$ 含 $U_r$ 及 $L_c\setminus(L_*Z_c)$，且与整个右半面有正距。给定中先去掉 $Z_c$，再把去掉后 $L_*R_{c-C_3 h}$ 以外的左、右两部给定分别加给两端。由链式，
$$
 \begin{aligned}
   \delta_{D_r\setminus(U_r Y_r)}(U_r:Y_r)
       &\le
          \delta_{L_*R_{c-C_3h}}(E:R_c\setminus R_{c-C_3h})
                  +\delta_{D_r\setminus(Y_r Z_c)}(Z_c:Y_r)\\
       &\le J(c)-J(c-C_3h)+C\sqrt\epsilon,\qquad
         J(t)=\delta_{L_*R_{c_-}}(E:R_t\setminus R_{c_-}) .
 \end{aligned}                                                      \tag{3}
$$
移掉 $Z_c$ 的首步是把 $U_r,Z_c$ 一起读取，按先读 $U_r$ 的次序给出上盖。最后的误差只用**实际** $Y_r$ 的角余量。把 $U_r$ 放回条件后，在以 $(-r,0)$ 为中心的原盘坐标的固定小框中，$Z_c$ 只在盘边的 $C\epsilon$ 厚带内。可取一个框同时含两份 $Z_c$，因弦长已趋于零。将框外条件并给 $Y_r$，在框内的给定是下方盘图扣去 $Z_c$，有精确对偶。具体地，换成 $\xi_{c_*}$ 的两段在弦端与右半盘边相交成角，截于 $q=\epsilon$ 处为有限直截线，给定片所有角对固定参数均非退化。可在同一切向框选横截盘边的两侧。因此由[物理单侧传递 (3)](../cofinal/conditional.md#有隙条件信息)和[原格余量 (1)](rim.md#结论)，平均成本至多 $C\sqrt\epsilon$。几何对偶只在固定参数上定性使用，故不需角度对 $\epsilon$ 有共同下界。

### 每一档都带一份弦长

有
$$
                         J(c_+)\lesssim p\log(e p/\epsilon).        \tag{4}
$$
照[左端的分档](crescent.md#左端的对数上界)，在原格上从 $\xi_{c_*}$ 向左把 $E$ 按 $y$ 方向加入，每档 $s\le q\le2s$ 均分固定多份。说明本次的两个改进。

* 右端 $R_{c_+}\setminus R_{c_-}$ 虽然在 $x>0$，它在 $|y|<p$ 的部分必有 $x\ge2c_-$，因为 $0<x<2c_-$、$|y|<p$ 的点已全在 $R_{c_-}$。所以左带这一档和右端的距离至少是 $s$ 的固定倍，即使左带离 $x=0$ 只有 $O(ps)$。框的半宽仍可取 $s$ 的固定小倍数。在整个局部框内，给定图形沿增大的 $x$ 方向伸展，穿过 $x=0$ 后并无第二条边。
* 由 (2)，活动高度至多 $Cps$。两侧余量的斜率是 $O(p)$，缩为局部单位后导数 Lipschitz 常数至多 $Cp$。在 $q\asymp\epsilon$ 时截断的一、二阶导数各付 $C/\epsilon,\ C/\epsilon^2$，所乘的图差只有 $Cp\epsilon$，导数差至多 $Cp$，故缩放后的界仍为 $Cp$。

于是用固定分段参数读原格余量公式，每档至多付 $Cp$。首尾截点只在高度已经平滑降到零之后才出现。底片 $L_*R_{c_-}$ 按同弦的角几何有精确对偶，故单侧传递给出 (4)。由 $dr/dc=c/r\le1$，(3) 的积分至多为 $C h J(c_+)+C\sqrt\epsilon$，得 (1)。

## 两处向内的薄口

取盘内两份高至多 $Ch$ 的测试 $A_r,B_r$，方向分别紧含于一对相反开半圆，距分界点各有一份固定角余量。则
$$
 \boxed{\quad
     \int_a^b
       \delta_{D_r\setminus(A_r B_r)}(A_r:B_r)\,dr
                                         \lesssim h^{1+1/82}.
          \quad}                                                     \tag{5}
$$

令 $D'=D_{r-C_4 h}$，$C_4>C$。从 $D_r\setminus D'$ 中截出分界两点各自角距小于 $g$ 的窄缝 $Z_1,Z_2$，记 $Z=Z_1 Z_2$。对充分小的 $g$，这些缝与 $A_r,B_r$ 均有共同角间隙。由链式，
$$
 \begin{aligned}
   \delta_{D_r\setminus(A_r B_r)}(A_r:B_r)
   &\le
       \delta_{D_r\setminus(A_r B_r Z)}(A_r:B_r)
           +\delta_{D_r\setminus(B_r Z)}(Z:B_r).
 \end{aligned}                                                      \tag{6}
$$
第二项先读 $Z_1$ 再读 $Z_2$。第一步把 $Z_2$ 并到远端，与 $B_r$ 一起用 (1)，第二步只对 $B_r$ 用 (1)。两次可分别将对应缝旋到负水平轴。总积分不超过 $C h g\log(e/h)+Ch^2$。

首项把 $D'$ 以外的两段剩余半环各自连同其中已给条件全并入测试。两段可分别由小盘向相反方向平移长度 $C_5h/g$ 的两条直臂上盖。确实两侧距相应开半圆端点至少 $g$，法向内积至少 $c g$，而平移平方 $O(h^2/g^2)$ 小于所需的固定倍 $h$，取 $C_5$ 大再令 $h/g^2$ 小即可。于是 (6) 首项的积分至多
$$
   C\int_{a-C_4h}^{b-C_4h}
          c_{S_{\log s}P}(C_6 h/g,C_6 h/g)\,\frac{ds}s
                             \lesssim (h/g)^{1+1/40},
$$
用[相切直臂的等号 (5)](../cofinal/conditional.md#两根直臂直到相切点)与[平均割线 (1)](uniform.md#局部初斜率)。令 $g=h^{1/81}$，两项之和至多 $C h^{1+1/81}\log(e/h)$，得到 (5)。这里取整数分母 $82$ 只为吸收对数。
