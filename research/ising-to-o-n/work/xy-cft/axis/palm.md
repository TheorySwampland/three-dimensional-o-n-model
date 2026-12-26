# 一次时间切口的双臂前缀与换端

**研究推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。沿用[同号点裂](scale.md)的 $T,G,C,\Theta,a_s,b_s,B_s$。固定 $c>0$，令
$$
  R=2^j,\ j\in\mathcal E,\qquad T(p),T(p')\ge cR,\qquad
  r=1\vee|x|\le s\le c_0 R .
$$
$c_0>0$ 充分小，$p,p'$ 也可为无穷远。普通桥 $x\to p$ 在原点选一枚实际时间标记，把标记前的路反向，成为 $0\to x$ 与 $0\to p$ 的**同图指定配对**，见[实际时间切口](../drift/triangle.md#两处时间切口)。以 $\nu_{x,p}$ 表示这对路的未归一测度除以 $G(p)$，故
$$
                  \nu_{x,p}(1)=H_{xp}(0)/(2G(p)),
       \qquad H_{xp}(0)=C(2\cdot 0-x-p).
$$
保留近臂 $0\to x$ 的全部步列和标记，远臂 $0\to p$ 保留到首次到达 $\partial Q_s$ 的步列及此前用去的时间，记为 $\nu^s_{x,p}$。则存在 $\epsilon>0$ 使
$$
   \boxed{\begin{aligned}
    \|\nu^s_{x,p}-\nu^s_{x,p'}\|_{\rm TV}
          &\lesssim B_r(s/R)^\epsilon ,\\
    \nu_{x,p}\{0\to x\text{ 到达 }\partial Q_s\}
          &\lesssim B_r(r/s)^\epsilon .
   \end{aligned}}                                                  \tag{1}
$$
固定 $\kappa>0$，若另有 $B_r\le\kappa b_r$，则总质量可比于 $b_r$，两式对概率归一后均可去掉 $B_r$，此时可按 $\kappa$ 缩小 $c_0$。事实上由[无穷远三角](../drift/cone.md#小锥和两端)、[合格壳的一访 (3)](../../embedding/association/residence-power.md#结论)及[有效半径的一访 (2)](../virial/ratio.md#定向两端)，
$$
   H_{xp}(0)/G(p) \ge P(x)-G(x)P(p)/G(p)
             \gtrsim b_r-C a_r/\Theta_R,
$$
末项由 $a_r/\Theta_R\lesssim B_r(r/R)^\delta$ 吸收。这里 $P$ 是普通无限臂的一访，大小有界的 $r$ 也可直接用局部比较。上界 $H_{xp}(0)/G(p)\lesssim B_r$ 无需合格条件，用同一三角式的另一侧即可。

## 两臂一起截断

先设 $p$ 有限。为比较 $p$ 与 $u=Re_1$，把 $c$ 缩小到也允许 $u$。取 $2r\le h\le c_1R$，$c_1$ 充分小。用两枚带号的正标签从零出发，允许两种终点指派，按固定标签次序各读至首次到达 $\partial Q_h$ 或在 $x$ 结束。未读出口到达后的停留。若两条都出盒，则**不披露**它们最终的配偶。所得测度只除 $G(p)$，记为 $L_{h,p}$，总质量为 $2\nu_{x,p}(1)$。

按[两根活动腿](../amplitude/shadow.md#两根活动腿)逐步披露，记传递权为 $d\alpha$，余图二点为 $D$，荷矩为 $F$，各外腿保留余振幅。
若两条都出盒，写 $A=y+y'-x$，否则写 $A=y$，其中 $y,y'$ 是相应出口。则
$$
                  dL_{h,p}=F(A-p)d\alpha/G(p).
$$
置 $\lambda=(h/R)^{1/4}$，$b=\lfloor R\lambda\rfloor e_1$。在余图上对 $A-p,b-u$ 从差荷 $u$ 出发，[差方向交换](../../large-charge/dipole.md#输入和交换)给
$$
 \begin{aligned}
    F(A-p)D(b,u)
       \le {}&F(A-u)D(b,p)+F(A+b-u-p)\\
             &+\mathbf 1_{\{\text{两条都出盒}\}}
                       F(y+y'-p-u)D(b,x).
 \end{aligned}                                                       \tag{2}
$$
用[单侧换元 (2)](exchange.md#一侧换元)，
$D(b,u)\ge(1-C_1\lambda)G(u),\ D(b,p)\le(1+C_1\lambda)G(p)$。
积分末两项，可分别以上界
$$
            C(2\cdot0+b-x-u-p),\qquad H_{pu}(0)G(b,x)                 \tag{3}
$$
替代。第一项在六点中从零读同样两枚标签，允许余下的 $b$ 端与任一未配负腿相接；近臂在 $x$ 结束的前缀也包括在内。第二项先将 $D(b,x)$ 放大到原格，再从 $2\cdot0-p-u$ 读两个出口即可。有限图上这些积分均为指定前缀事件的质量，预先固定位置后取自由极限用非负性和[有限条同图桥紧性](../drift/triangle.md#两处时间切口)。

## 六点保留原点的双荷

这一步不能先对两枚原点腿作普通 Wick。取背景 $0-u$，先消共同的 $u$，再从差荷中剩下的一枚原点腿出发，得
$$
 \begin{aligned}
    C(2\cdot0+b-x-u-p)G(u)
       \le{}& C(0+b-p-u)H_{xu}(0)\\
             &+ C(0+b-x-u)H_{pu}(0).
 \end{aligned}                                                       \tag{4}
$$
若 $x=0$ 可保留中性外腿，此时首项足够。由[同号点裂 (2)](scale.md)及 Wick，
$$
    C(0+b-p-u)\lesssim\lambda^\eta G(p)G(u),\qquad
    C(0+b-x-u)\lesssim a_r G(u).
$$
又 $H_{pu}(0)\lesssim G(p)G(u)/\Theta_R$，且 $G(b,x)\lesssim a_r$。故 (3) 两项除以 $G(p)G(u)$ 后均至多
$$
                  C B_r[\lambda^\eta+(r/R)^\delta] .
$$

因此在任意前缀事件 $E$ 上积分 (2)，有
$$
       L_{h,p}(E)\le L_{h,u}(E)+ C B_r(h/R)^{\epsilon_1}
$$
对某个 $\epsilon_1>0$ 成立。两份总质量也相差至多同阶量。事实上对未读前缀的原格直接用 (2)，取 $A=2\cdot0-x$，两个方向均可交换，因为在原格中 $G(b,p)/G(p),G(b,u)/G(u)$ 均为 $1+O(\lambda)$。误差仍用 (3)–(4)。故在补事件上应用同一上界，即得
$$
           \|L_{h,p}-L_{h,u}\|_{\rm TV}
                         \lesssim B_r(h/R)^{\epsilon_1}.             \tag{5}
$$

## 一条臂的迟返

先取 $u=Re_1$。当 $C_2 r\le h\le c_1R$ 时，
$$
    \nu_{x,u}\{0\to x\text{ 到达 }\partial Q_h\}
                        \lesssim\sqrt{B_r B_h}.                      \tag{6}
$$
用[首达之后的时间 (3)–(6)](../amplitude/first.md#只把一条臂读到小盒外)的镜像与双份 Ginibre。这里说明如何撤去该文的全格距假设。只读 $0\to x$ 到首次距零 $\lfloor r/4\rfloor$ 的出口 $z$，小 $r$ 直接用空前缀，记传递权为 $d\beta$，余二点为 $D$。由该文 (3)，
$$
            \int D(z,0)\,d\beta\lesssim B_r ,
$$
因为根闭迹触面用六个方向的反射上界和 $b_{\lfloor r/4\rfloor}\lesssim B_r$ 即可。再按该文 (4)–(5) 将到达 $\partial Q_h$ 的整条续路在镜像另一侧恢复，保留原点邻域削弱。左侧乘 $G(u)$ 后至多为若干
$$
               J_w=\int D(z,w)D(0,u)\,d\beta
$$
的和，其中 $w$ 为 $x$ 的镜像，$|w|\asymp d$，$|w-u|\gtrsim d\vee R$，$d$ 从 $h$ 的固定倍率起按比值至少 $3/2$ 递增，每档至多常数项。由该文双份 Ginibre 及 Wick，
$$
        J_w^2\le H_{wu}(0)\,[J_w+C B_r G(w,u)] .
$$
用[单远端和二荷包络 (1)](../../embedding/association/residence-power.md#结论)及[滑动比较 (4)](../virial/charge.md#所有尺度)，
$$
 H_{wu}(0)\lesssim a_{d\vee R} B_{d\wedge R},\qquad
 B_l\lesssim(t/l)B_t,\qquad a_l\lesssim(t/l)a_t\quad(l\ge t).
$$
于是 $J_w\lesssim a_{d\vee R}\sqrt{B_r B_{d\wedge R}}$。在 $d\le R$ 和 $d>R$ 分别几何求和，除以 $G(u)\asymp a_R$ 得 (6)。

$t\ge 2r$ 时，近臂到达 $\partial Q_t$ 当且仅当两条都出 $Q_{t-1}$。因此对任意有限 $p$，用 (5) 与 (6)，先取 $h=\lfloor\sqrt{rs}\rfloor$，得到
$$
 \nu_{x,p}\{0\to x\text{ 到达 }\partial Q_s\}
     \lesssim B_r\big[(r/h)^{1/2}+(h/R)^{\epsilon_1}\big].
$$
这里 $s/r$ 有界时直接用总质量即可。这给 (1) 次行。

最后取 $h=\lfloor\sqrt{sR}\rfloor$，可设 $s/R$ 足够小。在近臂未到达 $\partial Q_h$ 的事件上，两份 $L_{h,p},L_{h,p'}$ 都能辨认哪条终止于 $x$，将它们除以二，远臂截短至 $s$，即得 $\nu^s$ 在这部分的测度。由 (5) 经共同的 $u$ 比较，再用刚证的次行支付其余事件，即得 (1) 首行，允许减小 $\epsilon$。

## 无穷端

对固定 $x,s$，取 $R$ 沿 $\mathcal E$ 增大。由 $T(p)\to\infty$，(1) 首行说明有限 $p$ 的测度在全变差中有唯一极限，各 $s$ 相容，(1) 次行亦传到极限。这是[普通无限臂](../../xy-threshold/arm.md)从 $x$ 出发在零选取一枚时间标记的测度。确实在固定步数内选标记并要求标记后至 $\partial Q_s$ 的前缀也在该步数内完成，只用有限步的带标记收敛和 $G(p-x)/G(p)\to1$。逐步放开步数，有限 $p$ 取极限一侧已在含完整近臂的空间上全变差收敛，无穷臂一侧按标记积分单调收敛。

平移原点并对 $x$ 求和，可把 (1) 的首行用于普通单臂在一盒内按实际时间读出的标记。盒距起点至多 $s$ 时，全部误差至多 $C s^3 B_s(s/R)^\epsilon$，由 $B_r\lesssim(s/r)^\rho B_s,\ \rho<3$。平移后的远腿须满足同一有效半径条件，若取 $\mathcal E_*$ 及原远端距起点至少 $R$ 则自动满足。按 $G(p-x)$ 而非 $G(p)$ 归一时，相对梯度给出的附加相对误差为 $O(s/R)$。
