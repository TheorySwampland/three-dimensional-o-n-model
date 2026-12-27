# 截去一段平直管控制割线的角损失

研究推导，待复核。这里给[真实直臂 (1)–(2)](arm.md#长短尺度)的一项原格推论。用固定横截线改变平直管的长度，另让半径在一只固定倍数窗内移动，可直接作[小角损失](../../../ising-to-o-n/work/xy-cft/secant/local.md#真实割线少掉的小角)的比较。仅用[角总积分、局部端角及逐尺度费用](budget.md#每个尺度上的费用)，无须先作长平带的近光推进。尺寸均取原格单位。

## 结论

对 $t=\log r$，$0<\eta\le1,\ 0<w,v\le1$，写
$$
        R_\eta(w,t)=\int_0^\eta
                   [J_\infty(r,\theta)-J_w(r,\theta)]\,d\theta .
$$
设任意权 $0\le m_\epsilon(\theta)\le1$ 满足
$1-m_\epsilon(\theta)\le C_0\epsilon/\theta$，$0<\epsilon\le1/2$，并令
$$
   L_{\epsilon,v}(t)=\frac1v\int_0^v\!\!\int_0^{\pi/2}
       (1-m_\epsilon(\theta))
            [J_\infty(r,\theta)-J_w(r,\theta)]\,d\theta\,dw .
$$
有一致于 $s\in\mathbb R$ 的上界
$$
 \boxed{\begin{aligned}
   \int_s^{s+\log2} R_\eta(w,t)\,dt
        &\lesssim\min\{w^{-1/2},\ \eta/w+\sqrt\eta\log(e/\eta)\},\\
   \int_s^{s+\log2} L_{\epsilon,v}(t)\,dt
        &\lesssim_{C_0} (\epsilon/v)\log^2(e/\epsilon)
                         +\sqrt\epsilon\log(e/\epsilon) .
 \end{aligned}}                                                       \tag{1}
$$
因此当 $\epsilon^{1/16}\le v\le1$，右端为 $O(\sqrt\epsilon\log(e/\epsilon))$。可在任意固定紧支有界密度、紧参数的两份标签、或任一固定正指数的双侧指数核下使用。$w^{-1/2}$ 项来自[短臂](arm.md#长短尺度)，$J_\infty-J_w$ 的全角积分按 $w$ 单调不增，故不超过 $E_r(wr)/w$。本页不把 $w=0$ 直接代入第一行。

## 两条固定的竖直截线

取 $R\ge1$，$R\le r\le2R$。令
$$
       F_b(r)=T_{r,\infty}\cap\{x>-b\},\quad
       H_b(r)=S(F_{2b}(r))-S(F_b(r))\qquad(b>0).
$$
$F_b$ 的右半侧为真半圆，左侧为开矩形 $(-b,0)\times(-r,r)$，取拼合后的开内部。比较时 $b$ 以格步长度指定，**不随 $r$ 移动**。由[条带及矩形割线 (1)、(3)、(7)](budget.md#矩形和固定方向的条带)，
$$
          |H_b(r)-b s_*|\lesssim r/b+b/r .                          \tag{2}
$$
事实上新增左条是长 $b$ 宽 $2r$ 的完整矩形，已有条件包含同高长 $b$ 的矩形并含在同高长 $b+r$ 的矩形中。下界为 $b s(2r)$。上界为 $S(2b,2r)-S(b,2r)$。在 $1\le b\le2r$ 时由长矩形割线和向下取固定倍数的二进长度上盖为 $bs_*+C r/b$，因 $2r$ 可以任意长。在 $b\ge2r$ 时由凹性及 $b\asymp r$ 处的割线上盖为 $bs_*+C b/r$。若 $b<1$，单点熵乘平均面积 $2br$ 已够用。

写 $h_b(z)=h(F_b(r),z)$，$z_\theta=r(\sin\theta,\cos\theta)$。沿半径上升时竖直截线不动，两个水平边及右圆弧的向外法向速度均为一，故
$$
       \frac d{dr} S(F_b(r))
          = r\int_0^\pi h_b(z_\theta)\,d\theta
                   +2\int_0^b h_b((-u,r))\,du .
$$
各个熵在紧段绝对连续，由对称差平均点数及单点熵。上式对几乎每个 $r$ 成立，用[进入公式](../../../ising-to-o-n/work/xy-cft/modular/trapezoid.md#刚性移动)即可。圆弧和平直边同时经过两个格点时，固定非零格位移，平移和转角的例外集为零测。静止截线本身不作根计数。

令 $\Delta h=h_b-h_{2b}\ge0$，$a=\min(b,r)/8$。有
$$
 \begin{aligned}
       2\int_b^{2b} h_{2b}((-u,r))\,du
                &\le s_*+ C/a+ C b/a^2 ,\\
       2\int_0^b \Delta h((-u,r))\,du
                &\ge s_*- C/a .                                    \tag{3}
 \end{aligned}
$$
第一行从 $u=2b$ 端起，到距该角 $c a$ 的一段用[局部直角](budget.md#每个尺度上的费用)。相对无限直角射线积分，误差为 $O(1/a)$。剩余区从根向内有固定倍 $a$ 的半圆盘，根增量至多 $C/a^2$。注意这整段只含**新加的**平边，距右半圆的接点至少 $b$。第二行保留 $u\in[b-a,b]$ 即可。原图在左上角的直角扇区内，故 $h_b((-u,r))\ge K(\pi/2,b-u)$。而 $h_{2b}((-u,r))\le C/a^2$，两侧都有足够的平边余量。由[无限射线及尾 (6)–(8)](budget.md#圆盘扇区和无限角)，$2\int_0^a K(\pi/2,l)\,dl\ge s_*-C/a$。$a<1$ 时以上均可用单点上盖调整常数。故 (3) 的两项主常数**相消**，不需在圆弧相切点附近上估每一个根。

由半径导数的差和 (3)，
$$
     0\le r\int_0^\pi\Delta h(z_\theta)\,d\theta
                  \le-H_b'(r)+C(1/b+b/r^2).
$$
在 $[R,2R]$ 积分，用 (2) 消去常数 $b s_*$，得到不带正弦权的端帽估计
$$
         \boxed{\quad
             \int_R^{2R} r\int_0^\pi\Delta h(z_\theta)
                                    \,d\theta\,dr
                    \lesssim R/b+b/R .
                \quad}                                              \tag{4}
$$


## 逐次移开截线

令 $b_0=wR$，逐次加倍至 $B$ 首次达到 $UR$，$U\ge8$。因 $b_0\le wr$，有 $F_{b_0}(r)\subset T_{r,w}$，而 $T_{r,U/4}\subset F_B(r)$。故在 $R_\eta(w,t)$ 中按下列非负上界拆分，
$$
 \begin{aligned}
  h(T_{r,w},z_\theta)-h(T_{r,\infty},z_\theta)
      \ \le\ &\sum_{b=b_0,2b_0,\ldots,B/2}
                      (h_b-h_{2b})(z_\theta)\\
             &+h(T_{r,U/4},z_\theta)-h(T_{r,\infty},z_\theta).
 \end{aligned}
$$
求和项以 $\sin\theta\le\eta$ 和 $dt=dr/r$ 用 (4)，沿一窗的贡献至多 $C\eta(w^{-1}+U)$。最后一项保留 $\sin\theta$，扩至全角后由[长臂 (1)、(2)](arm.md#长短尺度)上盖为 $4 E_r(Ur/4)/U\lesssim\log(eU)/U$。取 $U=8/\sqrt\eta$ 证第一行。若 $R<1$，整窗上 $r\le2$，直接用单点熵得 $C\eta^2$。

再在 $0<w\le v$ 平均。$w\le\eta^2$ 的贡献用 $w^{-1/2}$，其余用第一行第二项，得
$$
   \frac1v\int_0^v\!\int_s^{s+\log2} R_\eta(w,t)\,dt\,dw
             \lesssim \frac\eta v\log(e/\eta)
                               +\sqrt\eta\log(e/\eta).
$$
角权取 $\eta=\epsilon,2\epsilon,\dots$ 逐档乘 $C 2^{-j}$，至 $\eta$ 超过 $1/2$ 为止，末段角用全角 $C v^{-1/2}$ 乘 $C\epsilon$。即 (1)。在这一论证中 $B$ 一直有限，不用先对无限平直管的熵取导数。
