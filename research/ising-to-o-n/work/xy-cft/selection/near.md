# 在任意时间段比较固定开角和有限割线

**原格定理，研究推导待复核。** 取三维自由 XY 在 $\beta_\chi$ 的共同格胞和转角平均。用[逐尺度的几何费用](bootstrap.md#闭口与局部求和)及[固定角的局部输运](../secant/local.md)。本页对**任意平移**的窗口给出小角一阶矩增量、双肩作功和长薄带的上界。再保留一项有号的端点差，把[圆角的反向割线比较](../secant/round.md#固定边数的圆角)直接写在固定开角的半径变分上。未假设完整条带的下界或场律收敛。

## 一阶矩与作功

写 $\ell=\log2,\ N_b=1+|\log b|$。取 $u\in\mathbb R,\ T\ge0$。对 $0<b\le1/16$ 有
$$
 \boxed{\begin{aligned}
    m_b(u+T)-m_b(u)&\lesssim 1+T/N_b,\\
    \int_u^{u+T}\sup_{|y-t|\le d} W_b(e^t,e^y)\,dt
                               &\lesssim_d 1+T/N_b .
 \end{aligned}}                                                     \tag{1}
$$
$d>0$ 任意固定。$m_b(t)=\int_0^{e^t}lK(\pi-b,l)\,dl$，$W_b$ 是[双肩变分](../modular/fillet.md#公式)中的一侧作功除以角度。

对每个整数 $q$，由[一条阶梯同时读多个角 (5)](torque.md#用一条固定阶梯同时控制所有小角)取 $R=2^q$，$\beta_j=\arctan(2^{-2j-1}\sin(1/16))$，有
$$
         \sum_{j\ge j_0}
            \int_{2^{q+j}}^{2^{q+j+1}} l K(\pi-\beta_j,l)\,dl
                                                    \lesssim1 .
$$
$q\ge0$ 时用[阶梯尾部 (1)](torque.md#阶梯和尾部估计)，各局部误差已是一致常数乘 $2^{-j}$。$q<0$ 时用角总积分，单项至多 $C2^{q-j}$。对 $b$ 足够小，可取 $J\asymp N_b$ 使 $j_0\le j\le J$ 均有 $\beta_j\ge b$。将上式对
$$
       \lfloor u/\ell\rfloor-J\le q\le\lfloor(u+T)/\ell\rfloor
$$
求和。每个所需的距离档至少读了 $J-j_0+1$ 次，由角度单调性得到 (1) 第一式。较大的 $b$ 直接用[半圆盘界 (3)、(11)](bootstrap.md#用一只钝角模板估计半圆盘)，单个距离档的积分一致有界。

对角 $W_b(e^t,e^t)$ 先用[作功的原始函数 (1)](../secant/work.md#作功的一致公式)在两端相减。余项各至多 $C$，角项是
$$
    \frac1b\int_0^b
        [m_c(u+T+\log\tan(b/2))-m_c(u+\log\tan(b/2))]\,dc ,
$$
由第一式即得上界。为移到非对角，记 $\mathcal G_b(t)=G_b(e^t)$ 为同一变分式的单半径读数，置
$$
     P_b(x,y)=\frac1\pi M_b(e^x,e^y)
             -\frac12\left(\int_0^x+\int_0^y\right)\mathcal G_b(t)\,dt.
$$
两个偏导为两侧 $W_b$，均非负。$W_b(R,r)$ 在另一半径 $r$ 增大时不增，因右肩收缩，左侧孤立读数不变而联合读数增大。因此所需积分不超过
$$
 \begin{aligned}
     P_b(u+T,u+T-d)-P_b(u,u-d)
        &\le P_b(u+T,u+T)-P_b(u-d,u-d)\\
        &=2\int_{u-d}^{u+T} W_b(e^s,e^s)\,ds .
 \end{aligned}
$$
沿固定半径比的求导见[半径方向 (4)](../modular/angle.md#半径方向)取幂平均前的等式。由此证明 (1) 第二式。

## 两端都长的测试

沿用[薄带和长斜翼 (8)](band.md#两边都允许跨过参考线)，左带的相对厚度 $0<d\le h$，右带相对斜率 $0<h\le2^{-10}$。则
$$
       \int_u^{u+T}\mathcal B(d,h,e^t)\,dt
                           \lesssim d(1+T/N_h).                     \tag{2}
$$
这里与 (1) 的 $d$ 无关。测试可以沿直线两侧同时变化。

对异侧项，在[两角的水平力 (4)](band.md#两个不同角的水平力)中把两端相减。$0<a\le b/2,\ b\le1/16$ 时
$$
       C_{a,b}(e^u,e^{u+T})\lesssim a(1+T/N_b).
$$
事实上两角的主项分别是 (1) 第一式在 $[0,a]$ 和 $[b-a,b]$ 的积分，而两端误差均为 $O(a)$。若半径小于一，由[同一水平力 (3)](band.md#两个不同角的水平力)直接补上。于是按[从远方移入一根有限高度的翼 (7)](band.md#从远方移入一根有限高度的翼)，取 $a=\arctan(4d 2^{-j}), b=\arctan(16h)$。每个间距在第 $j$ 项内读到的时间长度至多 $\ell$，所及对数间距区间长 $T+\ell$，位置可任意。对 $j$ 求和即得 (2) 的异侧部分。

同侧用[两种角度的积分](band.md#两种角度的积分)的 $q_z(l)$，每项须估计
$$
           \int_L^U\frac{dz}z\int_0^\infty
                           l[q_z(l)-q_{3z}(l)]\,dl ,
                \qquad U/L=e^T .
$$
$L=2^{j-2}e^u$。当 $l\le U$ 时先在 $z$ 上积分，只须保留 $[L,3L]$ 上的 $q_z$。对 $L<l\le U$ 用 $q_z(l)\le K(\pi-8h,l)$ 及 (1)。对 $l\le L$，两图形在左折点半径为 $cL$ 的邻域中与同一角相合，由[局部角式 (2)](../secant/corner.md#局部式)及其余直段上的半圆盘上盖，
$$
                   \int_0^L l q_z(l)\,dl\lesssim1\qquad(L\le z\le3L).
$$
在 $l>U$ 时用[支线平移](same.md#两条折线的比较)，$q_{3z}(l)\ge q_z(l+2z)$，故加权距离积分至多
$$
          C z\int_{U/2}^\infty K(\pi-8h,l)\,dl\lesssim z/U .
$$
按 $dz/z$ 积分至多付常数。对每个 $j$ 还要积一段长度 $4d 2^{-j}$ 的左角，合计即得 (2)。

## 不含整盘增量误差的反向比较

对非负 $\psi\in C_c^1(\mathbb R)$，写 $\langle f\rangle_s=\int\psi(t-s)f(t)\,dt$。取 $n$ 为充分大整数，$b=\pi/n$，$0<v\le b^8$。令 $\mathcal C_{n,v,b}$ 为[两次同高外包 (2)、(3)](../secant/extension.md#从直臂到正多边形)中 $\eta=b$ 时两份条件互信息之和除以 $v$。有
$$
 \boxed{\qquad
     \langle F_v-X\rangle_s
        \ge \langle \mathcal C_{n,v,b}+\mathcal G_b\rangle_s
                               -C_\psi\sqrt b
                   \qquad(s\in\mathbb R).
 \qquad}                                                            \tag{3}
$$
$C_\psi$ 只需支撑半径及 $C^1$ 范数的上界。关键是把同一圆角处的导数配在一起，再移时间窗。若先分别移动整盘读数，需要控制未截角的 $Y$ 在每个局部窗的积分。

写 $m=\tan(b/2),\ T_b=2m/b,\ d_n=2nm=\pi T_b$，$q=e^t,\ r=(1-b)q,\ Q=\lambda q,\ \lambda=1+v/(2m),\ c=\log(1-b)$。取[圆角多边形](../action/polygon.md#径向导数的共同主项)的扣周长熵 $\mathcal P_n$，令
$$
                D(t)=D_*(e^t),\qquad
                J(t)=\mathcal P_n(Q,r)-D(t+c).
$$
按[径向端点比较 (3)](../action/polygon.md#径向导数的共同主项)，半径 $r$ 的圆盘包含于圆角图，圆角图又在同一只孤立角为 $b$ 的肩内。按各弧所读增量的反单调性，折回前半弧，得
$$
    \partial_{\log r}\mathcal P_n(Q,r)
         \le n\Delta_b(r)-(d_n-\pi)(Y-X)(t+c).
$$
这里偏导固定 $Q$，因 $w(\theta)=\cos\theta-1+\tan(b/2)\sin\theta$ 关于 $b/2$ 对称，且 $\Delta_b$ 的整弧系数为 $2r^2$，故右侧系数恰为 $n$。再用 $D'=\pi(Y-X)$，得到
$$
   q\partial_1\mathcal P_n(Q,r)
        \ge \lambda^{-1}[J'(t)+\pi\mathcal G_b(t+c)] .              \tag{4}
$$
此处 $n\Delta_b=\pi\Delta_b/b$，与 $d_n(Y-X)$ 正好合成单肩变分。

说明两项的局部代价。固定 $d>0$，有
$$
       \int_{s-d}^{s+d}|J(t)|\,dt\lesssim_d \sqrt b,\qquad
       \int_{s-d}^{s+d}|\mathcal G_b(t)|\,dt
                                    \lesssim_d1+\log N_b .           \tag{5}
$$
先用[径向误差 (4)、(7)](../action/polygon.md#径向导数的共同主项)，将 $J$ 写成半径从 $r$ 到 $Q$ 时两张图的径向导数之差的负积分。在 $z=\log Q-\log\rho$，$0<z<\log(Q/r)\lesssim b$，所需的非负量为
$$
      C\big[R(2m(e^z-1),\log\rho)
              +n^p Z_p(\log\rho)+U_{2b}(\log\rho)+X(\log\rho)\big].
$$
$R$ 是整角的剩余直臂，$Z_p$ 是角幂读数，$U_{2b}$ 为单肩误差。按[局部固定角 (5)、(7)](../secant/local.md#在一张固定表内吸收双臂误差)及[单肩局部上界](../secant/local.md#两个任意紧比半径)，这四项在固定长度时间窗的积分合计至多
$$
                 C_d[(bz)^{-1/4}+b^{-p}+1+\log N_b].
$$
这里 $R(w,\cdot)\le F_w$，$p\le1/384$，固定指数核在所需窗上有正下界。再积 $z$ 得第一式。第二式的负部由[半径方向 (3)](../modular/angle.md#半径方向)以 $U_{2b}+X$ 的局部上界支付。正部用
$$
          \frac1\pi\frac d{dt}M_b(e^t,e^t)
                         =\mathcal G_b(t)+2W_b(e^t,e^t)             \tag{6}
$$
和[固定角势的双侧上界 (1)](../secant/local.md#结论)，因 $W_b\ge0$。这证明 (5)。

现在将 (4) 除以 $d_n$，代入[同高外包 (3)](../secant/extension.md#从直臂到正多边形)。直段误差至多 $C v n^3 b^{-2}\lesssim b^3$，由半圆盘的逐尺度界。对时间窗积分，$J'$ 分部积分，$\mathcal G_b$ 的平移改为移动 $\psi$，$|c|\lesssim b$ 且 $\lambda T_b=1+O(b^2)$。由 (5) 总误差至多 $C_\psi\sqrt b$，即得 (3)。

## 未截角的一项端点差

以下 $\psi$ 的积分取一。置 $H_b(t)=[M_b(e^t,e^t)-D(t)]/\pi$。这是非负的双肩力均值，与[良时刻](good.md#一份可和的局部费用)的 $H_b(t,t)$ 一致。由 (1)、(3)、(6)，
$$
 \boxed{\begin{aligned}
     \int_u^{u+T}\langle Y-F_v+\mathcal C_{n,v,b}\rangle_s\,ds
           &\le \langle H_b\rangle_u-\langle H_b\rangle_{u+T}
                           +C_\psi(1+T/N_b),\\
     \int_u^{u+T}\langle F_v-X-\mathcal C_{n,v,b}\rangle_s\,ds
           &\ge -C_\psi(1+\log N_b+T/N_b).
 \end{aligned}}                                                     \tag{7}
$$
第一式用 $Y-X-\mathcal G_b=2W_b-H_b'$，第二式直接积 (6) 后以固定角势上盖两端。$\sqrt b\lesssim1/N_b$。同理，不限于 $b=\pi/n$ 时有
$$
        \int_u^{u+T}\frac{\Delta_b(e^t)}b\,dt
              \le T_b[H_b(u)-H_b(u+T)]+C(1+T/N_b).                  \tag{8}
$$
确实 $\Delta_b/b=T_b(Y-X)-\mathcal G_b$，积分后再用 (6)。余下的 $(T_b-1)M_b/\pi$ 在两端只付 $C b^2(1+\log N_b)$。左侧还控制[小角的直臂积分](tip.md#圆角的单侧上界)。这说明局部窗口的代价可以只多一项力的下降量。并未将有号差当作有界误差。

对 $0<v\ll1$ 及 $T\ge1$，可取 $b=\pi/n$ 使 $v\le b^8$ 且 $N_b\asymp\min(T,N_v)$。例如令 $n$ 为不超过 $\min(e^T,v^{-1/8})$ 的最大整数，再用一个固定足够大的整数作下限，$v$ 的小量门槛随此下限选取。故
$$
        \int_u^{u+T}\langle F_v-X-\mathcal C_{n,v,b}\rangle_s\,ds
                   \ge-C_\psi[1+\log(1+T)+T/N_v] .                   \tag{9}
$$
于是对于任意趋于无穷的窗长 $T$ 和同时趋零的 $v$，有
$$
     \liminf\ \inf_{u\in\mathbb R}
        \frac1T\int_u^{u+T}
                   \langle F_v-X-\mathcal C_{n,v,b}\rangle_s\,ds
                      \ge0 .
$$
这个平均下界不保证[逐个晚期中心的下极限条件](endpoint.md#三项条件与选择)，也不排除短窗负部与正部相消。
