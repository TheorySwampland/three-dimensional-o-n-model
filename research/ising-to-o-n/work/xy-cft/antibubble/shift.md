# 在两壳间加入一枚差向偶极

**研究推导，待复核。** 取[实际交点](annulus.md)的三维临界 XY、非零全格距磁场极限及齐次正场。仍记 $c_* a_s\le m\le\epsilon_0 a_s$，$g_r=a_r^2,\ d_r=b_r/g_r,\ X_r=r^3g_r$，$U\asymp b_s$。$x$ 为交点，$\star$ 为场端，$P=2x-2\star$。以 $C$ 表增广图上的磁矩。对局部位置 $i,j$ 写
$$
       K_{ij}=C(P+i-j)/U,\qquad r_i=1\vee|i-x|_\infty .
$$
只在 $r_i,r_j\le c_0s$ 用这些比较，$c_0$ 取固定小常数。先在大环面计算，固定 $h,s$ 送体积，各项磁矩取全格值。

## 改变两份物理荷

固定 $\kappa>0$。取两个位置 $a,b$，半径 $r=r_a,\ R=r_b$，$r\ll R$，假设
$$
                    K_{ab}K_{ba}\ge\kappa g_r g_R.                 \tag{1}
$$
把两份物理荷由 $P,P$ 改为 $A,-B$，其中
$$
             A=P+b-a,\qquad B=-P+b-a .
$$
和方向仍有四条 $x\to\star$ 的迹，在 $\star$ 也配对，全部四迹在 $i$ 的总时间记 $\widetilde T_i$。仅差方向增加 $2(b-a)$。期望 $E_{A,B}$ 按两份物理荷各自的配分归一。

对任意 $\epsilon>0$ 有常数 $L_0<\infty,\ t_0>0$，只依赖 $\kappa,\epsilon$ 及上述固定参数，使 $R/r\ge L_0$ 时
$$
 \boxed{\qquad
   \limsup_{\rm vol}\Pr_{A,B}\!
       \left\{\sum_{r\le |i-x|_\infty\le R}
                          \widetilde T_i\le t_0 X_R\right\}
                                    \le\epsilon .
         \qquad}                                                    \tag{2}
$$
在 (2) 的阈值中使用外半径 $R$，$L_0,t_0$ 允许同时依赖所需精度。本页不要求所有两壳都满足 (1)。

## 中间半径的有向核

令 $D_{ij}=C(A+i-j)/C(A)$，$E_{ij}=C(B+i-j)/C(B)$。对
$r\ll l=r_i\le t=r_j\ll R$ 有
$$
 \begin{aligned}
  D_{ij}D_{ji}&\ge C(i-j)^2,\\
  D_{ij},D_{ji}&\lesssim_\kappa G_\infty(i,j)+g_t
                                           &&(l\asymp t),\\
  D_{ij}+E_{ji}&\lesssim_\kappa b_t/d_l,\qquad
                   D_{ji}\lesssim_\kappa g_l &&(l\ll t).
 \end{aligned}                                                       \tag{3}
$$
$\ll$ 只要求预先固定的充分大倍率。第一式来自[任意荷的乘积下界](../../infrared/charged.md#条件下界)。由[两层有向核 (3)](annulus.md#两层背景的有向核)，
$$
    K_{ab}\lesssim b_R/d_r,\quad K_{ba}\lesssim b_r/d_R,
    \qquad K_{ab}\asymp_\kappa b_R/d_r,\quad
                       K_{ba}\asymp_\kappa b_r/d_R,
$$
后两式用 (1)。在 $P$ 上用[背景配对 (3)](../endpoint/insert.md#带背景的费用)，
$$
 \begin{aligned}
      D_{ij}&\le K_{ij}+K_{bj}K_{ia}/K_{ba},\\
      E_{ji}&\le K_{ij}+K_{aj}K_{ib}/K_{ab}.
 \end{aligned}
$$
当 $l\ll t$，两项分式分别至多
$$
    C_\kappa\frac{(b_t/d_R)(b_r/d_l)}{b_r/d_R},\qquad
    C_\kappa\frac{(b_t/d_r)(b_R/d_l)}{b_R/d_r}.
$$
这给第三行的第一个上界，同壳两个方向也由此得到。第二个上界 $D_{ji}\lesssim_\kappa g_l$ 还需去掉上面方法会多出的因子 $d_l/d_t$。

为此，在普通位置的表中省略补给 $\star$ 的荷，写 $H_{uv}=C(u+v)$。对 $C(2x+b-a+j-i)m$ 的两份表 $2x+b-a+j-i,\ x$，在差方向从 $a$ 交换。伙伴只能是 $x,b,j$，故
$$
 \begin{aligned}
 m C(2x+b-a+j-i)
 &\le C(2x-a) C(x+b+j-i)\\
 &\quad + C(2x+j-i) C(x+b-a)\\
 &\quad + C(2x+b-i) C(x+j-a).
 \end{aligned}                                                       \tag{4}
$$
再在 $x$ 上作背景配对，
$$
   m C(x+b+j-i)
     \le H_{xb} C(x+j-i)+H_{xj} C(x+b-i)
     \lesssim (U/d_R)m g_l.
$$
用了[同号二点比较](split.md)和普通 Wick。故 (4) 的三行依次至多
$$
  C m b_r (U/d_R)g_l,\qquad
  C U(b_l/d_t)m g_r,\qquad
  C U(b_l/d_R)m g_r.
$$
除回 $m C(A)\asymp_\kappa m U b_r/d_R$，后两项分别付 $g_l(d_l/d_r)(d_R/d_t)$ 及 $g_l d_l/d_r$。这就得到 (3)。

## 逐层删圈

取 $I_l=\{l\le |i-x|_\infty\le2l\}$，$J_l=I_{Ll}$，$L$ 是充分大的固定整数。把[一侧稳定的删圈比较](clock.md)中的 $R,S,g$ 分别取为这里的 $D,E,g_{Ll}$。目标亏损门槛取 $\epsilon/4$，可设 $\epsilon<1$。由 (3)，该文 (1) 成立，$\beta$ 可取统一的正常数，且 (2) 左端至多
$$
                          C_\kappa g_{Ll}^2(d_{Ll}/d_l)^2.
$$
$M$ 可依赖 $L,\kappa$。$d_{Ll}/d_l\lesssim L^{-\alpha}$ 对 $0<\alpha<D_2-2\Delta$ 成立，故固定大 $L$ 可满足所需小量。因 $g_{Ll}\asymp_L g_l$，该文 (3)、(4) 在 $g_l$ 单位下只改两个依赖 $L$ 的常数。

对一列从大到小的中间半径 $l_1,\ldots,l_n$，使用各层速度 $\mathbf1_{I_l}/(|I_l|g_l)$，各跑时间 $\lambda>0$。让 $2Ll_1\ll R$，相邻半径之比至少为固定大数 $N\gg L$，并要求 $l_n\gg r$。每一层都在 (3) 的范围。给当前层 $l$，先前层 $u$ 对[时钟条件 (3)](clock.md#两个位置集)的费用至多
$$
      C_{\kappa,L}\lambda
        \frac{g_u(d_u/d_l)g_l}{g_u}
            \le C_{\kappa,L}\lambda (l/u)^\alpha g_l .
$$
确实两段中一段从内走向 $u$，另一段从 $u$ 回来，只在第一段付荷比。当前层跑到任意时刻的费用至多 $C_{\kappa,L}\lambda g_l$，用 (3) 的同壳界及 $\operatorname{av}_{a\in I_l}G_\infty(i,a)\lesssim g_l$。所以只须 $\lambda$ 固定充分小，所需的时钟条件即对任意层数成立。

总的 Laplace 读数从一开始，在达到 $\epsilon/4$ 以前以至少某个 $c_{\epsilon,\kappa}>0$ 的速度下降。由此可固定 $n$ 使末值至多 $\epsilon/4$。先固定 $l_1/R$ 及相邻层比的取整方案，再让 $R/r$ 充分大，即可放齐这些层。速率表的上界为 $C_{\epsilon,\kappa}/X_R$，因为层数及比例都已固定。初始有限图中各磁矩只需固定倍率误差，可使用上述估计的稍松常数。于是所测总时间小于 $t_0 X_R$ 时，被积指数至少 $1/2$，其中 $t_0$ 取充分小。即得 (2)。

## 回到未移荷的重数表

在两份物理荷 $P,P$ 的图上读 $n$ 为有编号边重数。另在同一 $n$ 上取[中性方向的实重叠概率](../../loop/conditional.md#有符号环) $Q_i$，条件于 $n$ 后与和方向配对及其时间独立。对任何只读 $n$、和方向配对及时间的有界量 $F$，有
$$
      E_{P,-P} F Q_a Q_b
             = \tfrac12 K_{ab}K_{ba}\ E_{A,B}F .                    \tag{5}
$$
确实给定 $n$，$Q_a Q_b$ 的平均为 $N_{2(b-a)}(n)/(2 N_0(n))$，其中 $N$ 是定向数。正好将原重数权 $N_{2P}(n)N_0(n)$ 中的第二项换为新的定向数并乘 $1/2$。对所有偶图 $N_0(n)>0$，故没有遗漏新表；新旧配分比为 $K_{ab}K_{ba}$。这里 $a,b$ 不同。和方向始终有同一张外腿表。
