# 纯二次场间断的切向压强

**原格推导，待复核。** 三维最近邻铁磁 XY 在 $\beta_\chi$ 先取自由穷竭，沿用[混合压强](bulk.md)和[轴上右导数](edge.md)的记号。取使零场归一磁场律收敛于 $\Phi$ 的任一格距列 $s\to\infty$。无需 W。置
$$
 p(t,u)=p_\Phi(t,u),\quad q(u)=\partial_t^+p(0,u),\qquad
 v^\pm(u)=\partial_u^\pm p(0,u),\qquad
 q^-(u)=q(u-),\quad q^+(u)=q(u).
$$
这里 $t,u$ 为一次、二次场的归一剂量。固定 $u_0>0$，以下不写自变量的 $q^\pm,v^\pm$ 都取在 $u_0$。

## 结论

有如下**间断与不可微的等价关系**
$$
                 q^-<q^+\ \Longleftrightarrow\ v^-<v^+ .           \tag{1}
$$
在任一这样的间断，定义
$$
       F(z)=\lim_{\delta\downarrow0}
            \frac{p(\delta z,u_0-\delta)-p(0,u_0)}{\delta}.
$$
$F$ 在 $\Re z>0$ 解析。令 $m=F',\ v=zm-F$。在正实轴，
$$
 \boxed{\qquad
 \begin{aligned}
   \lim_{\delta\downarrow0}(\partial_t p,\partial_u p)
                         (\delta z,u_0-\delta)&=(m(z),v(z)),\\
                v'(z)&=z\,m'(z),\\
         (m(0+),v(0+))&=(q^-,v^-),\\
         (m(+\infty),v(+\infty))&=(q^+,v^+).
 \end{aligned}
 \qquad}                                                            \tag{2}
$$
$m,v$ 都严格递增，且 $\Re m(z)>0$ 在整个开右半面成立。必有
$$
         \boxed{\qquad \liminf_{z\to+\infty}
                  \frac1z\log\frac1{q^+-m(z)}<\infty .\qquad}       \tag{3}
$$
这些只是间断的必要条件。本页还未排除间断。

## 两个正侧状态的比较

先取两张有序的齐次格点场表，归一剂量在固定紧集，且**两表的一次场都严格正**，不要求一致远离零。用 $\delta_*$ 表大表减小表。则
$$
       \frac{\delta_* U}{b_s}\to0
             \quad\Longrightarrow\quad
       \frac{\delta_* m_{\rm lat}}{a_s}\to0 ,                        \tag{4}
$$
$m_{\rm lat},U$ 是格点上的 $\langle X_0\rangle,\langle\cos2\theta_0\rangle$。

事实上，对每一表设 $T(x)=\langle X_0 X_x\rangle$。固定格距和场时，$T(x)-m_{\rm lat}^2$ 非负可和，见[正场射线的求和](order.md#沿平行射线求和)。坐标整面、半整面及面对角反射正都不受齐次点权影响。故[反射预测 (1)](../../continuity/prediction.md#结论)可用于 $X_0-m_{\rm lat}$，该证明只需这一单点函数无零能量原子，即用可和性。由[有场初值 (5)](full.md#盒熵与强轴)在距离 $2s$ 处定标，得对整数 $L\ge1$，
$$
             0\le T(2Ls e_1)-m_{\rm lat}^2\lesssim g_s/L .
$$
常数不依赖一次场的下界或行和。由[二荷取等 (2)](equal.md#结论)，固定 $L$ 后两表的 $T(2Ls e_1)$ 只差 $o(g_s)$。先送格距再令 $L\to\infty$，即得 (4)。

在二次剂量有正下界的区间内，$m_{\rm lat}\gtrsim a_s$，这时 (4) 的逆向由[一枚腿的取等](edge.md#在小支撑上用单点强轴磁化)成立，取归一二荷窗的均值即可。因[正一次剂量时的收敛 (2)](bulk.md#结论)，两条比较也都适用于 $p$ 的两偏导。具体对每一对严格正一次剂量先选同一充分细格距使两偏导均由格上磁化逼近，再对这些剂量取列极限。若两表不直接有序，以下只在有序上下包络中应用比较。

在 $u_0$ 的两侧各取一列 $q$ 的连续点逼近它。[轴上极限](edge.md#结论)给出在这些点先送一次场到 $0+$ 的两偏导。随后两列偏导分别趋于 $(q^-,v^-)$ 和 $(q^+,v^+)$，用 $q$ 的右连续性及凸函数左右导数的单调性。一次场可共同取相同的足够小正数。代入 (4) 及其逆向即证 (1)。

## 斜率与端点

正实 $z$ 的方向导数由凸性存在。它关于 $z$ 的导数可在开右半面求。事实上每个有限自由盒的一次场配分为偶整函数，在正实轴严格正，指数型，零点全在虚轴，见[锥稳定性](record.md#正的一次场与连续性)。故其对数导数在右半平面实部非负，由 Hadamard 分解将共轭的虚零点成对求和即得。此性质传给热力学及格距极限中的 $\partial_t p$，用[压强与导数的收敛](bulk.md#结论)。在实 $z=1$ 处的导数由一荷磁化上界一致控制，故 $z\mapsto\partial_t p(\delta z,u_0-\delta)$ 在开右半面为正规族。差商本身在 $z=1$ 处有界，积分及实轴上的方向导数极限即给 $F$ 的解析性和首个偏导的收敛。正实轴的统一正下界给 $\Re m>0$。

固定实 $z>0$，沿射线对 $\delta$ 微分，用凸函数的右导数，得到
$$
     \lim_{\delta\downarrow0}
        (z\partial_t p-\partial_u p)(\delta z,u_0-\delta)=F(z).
$$
故第二个偏导的极限为 $v(z)$，且 $v'=zm'$。$m$ 非减由凸性，$v$ 也非减。由 $p$ 在所考察小邻域的统一 Lipschitz 性，
$$
                  F(0+)=-v^-,\qquad F(z)/z\longrightarrow q^+
                                                  \quad(z\to\infty).
$$
前者与 $m$ 有界给 $v(0+)=v^-$，后者与 $m$ 单调给 $m(+\infty)=q^+$。

要定另一端的分量，在两条射线端取对角列即可。对 $z_n\downarrow0$，取 $\delta_n$ 充分小，剂量 $(\delta_n z_n,u_0-\delta_n)$ 的两偏导逼近 $(m(z_n),v(z_n))$。另取连续点 $u_n^-<u_0$ 趋向 $u_0$，预先固定这些点，再选上面的 $\delta_n$，可使 $u_n^-<u_0-\delta_n$ 且在 $(\delta_n z_n,u_n^-)$ 的两偏导趋于 $(q^-,v^-)$。两表二次偏导已取等，用 (4) 即得 $m(0+)=q^-$。同理在 $z_n\uparrow+\infty$ 时取 $u_n^+>u_0$ 的连续点，已知一次偏导取等，用 (4) 的逆向得 $v(+\infty)=v^+$。在有间断时两函数非常值，解析和单调使它们严格递增。证得 (2)。

## 右半面的衰减限制

置 $f(z)=(q^+-m(z))/(q^++m(z))$。它解析且模不超过一，正实轴上为正且非增。若 (3) 不成立，则
$$
             \sup_{R/2\le x\le 3R/2}\log|f(x)|
                                \le -R\,c_R,\qquad c_R\to\infty .
$$
同样的上界损失绝对常数后在 $|z-R|\le R/8$ 仍成立。具体在 $|x-R|\le R/2,\ 0\le y\le R/2$ 取调和函数
$$
         \cos\!\left(\frac{\pi(x-R)}R\right)
                \frac{\sinh(\pi(1/2-y/R))}{\sinh(\pi/2)} .
$$
其余三边为零，底边在零和一间，小半圆盘内有绝对正下界。将 $\log|f|$ 与此函数乘 $-Rc_R$ 比较，负半边同理。

去掉该小圆盘，在剩余右半面用正调和函数
$$
                   G_R(z)=\log\left|\frac{z+R}{z-R}\right|.
$$
它在小圆周上有绝对上界，在虚轴及无穷远为零。由最大值原理 $\log|f(z)|\le-c R c_R G_R(z)$。固定 $z=1$，有 $R G_R(1)\to 2$，与 $f(1)>0$ 矛盾。这证明 (3)。

## 一个仍缺的充分条件

只考察归一一次场相异且严格正、**二次场完全相同**的有序表，后者的剂量在任意正实紧集。若两表的归一一次剂量均趋零、二次剂量趋于某个正数，记
$$
             A=\delta_*m_{\rm lat}/a_s,\qquad B=\delta_*U/b_s .
$$
若能证明在 $A\downarrow0$ 时
$$
                    B=o\big(A\log(1/A)\big),                        \tag{5}
$$
则全部正二次剂量都无间断。确实按 (2)，同一 $\delta$ 下比较方向 $z$ 和 $z'>z$，先在正一次剂量送格距，再送 $\delta\downarrow0$，再送 $z'\to\infty$，可由一列格点表实现
$$
                A\sim q^+-m(z),\qquad B\sim v^+-v(z)
                                      \quad(z\to\infty).
$$
每一步精度均可先按固定 $z$ 的两个严格正缺口给定。由 $v'=z m'$，有 $v^+-v(z)\ge z(q^+-m(z))$，于是 (5) 违反 (3)。

反之若有间断，则必有这样的同二次场格点表列，满足 $A\to0$ 而 $B\gtrsim A\log(1/A)$。已有的 (4) 及其逆向只比较取等，未给 (5) 的模。
