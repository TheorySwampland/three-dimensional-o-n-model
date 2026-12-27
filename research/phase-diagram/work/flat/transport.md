# 双肩的真实输运与固定开角上界

研究推导，待复核。三、四分量带内[真实量子平面的逐尺度熵界](budget.md)，包括任意固定开区间内的局部角、直角射线总积分、无限轮廓互补、方环闭口与 (7) 的逐尺度费用。用[真实直臂](arm.md)和[固定截线的角损失 (1)](tilt.md#结论)。本页取得原单元 [secant/local (1)、(2)](../../../ising-to-o-n/work/xy-cft/secant/local.md#结论)，采用其双肩图和统一角度范围，不使用实际运动表的下界。主要的改变是先用有光滑余量的接触界控制单位臂，再在任意时间窗口移开平直管截线。

## 读数与结论

$\ell=\log2$。记原格均角的 $X(t)=e^t i(2e^t)$、$F_v(t)=E_{e^t}(ve^t)/v$，$Y$ 按[角积分 (2)](arm.md#长短尺度)。令 $D_*(R)=D(R)-\pi R s_*$。取[双侧力平衡](../../../ising-to-o-n/work/xy-cft/modular/force.md#平面轮廓)中下、上半径 $R,r$ 及同一开角 $b$ 的两肩，$I_b,W_b,G_b$ 分别为[真实水平力、作功及径向项](../../../ising-to-o-n/work/xy-cft/modular/fillet.md#公式)。这里 $G_b$ 只读一个半径。取 $x=\log R,\ y=\log r$，定义
$$
 \begin{aligned}
     U_b(x,y)&=\tfrac12[D_*(R)+D_*(r)]+\pi(R+r)I_b(R,r),\\
     M_b(R,r)&=\int_0^1 U_{zb}(x,y)\,dz,\\
     H_\epsilon(x,y)&=\int_0^1 p z^{p-1}M_{z\epsilon}(R,r)\,dz .
 \end{aligned}
$$
两半径的标签和时间平均用[同一张表](../../../ising-to-o-n/work/xy-cft/selection/transport.md#读数)。即 $\chi$ 为 $[-a,a]^2$ 上任一固定概率，$\varphi$ 为非负紧支 $C^1$ 概率密度，令
$$
 [f]_t=\int\varphi(u-t)\,du\int f(u+\xi,u+\zeta)\,d\chi,\qquad
   \Sigma f(x,y)=f(x)+f(y).
$$
取 $\Lambda=e^{2a}$。$M(t,\epsilon)=[H_\epsilon]_t$，$A=\partial_{\log\epsilon}M\ge0$。$W(t,\epsilon)$ 是 $W_b(R,r)+W_b(r,R)$ 先按 $b=\epsilon z,\ pz^{p-1}dz$ 平均再取 $[\cdot]_t$。$Z(t,\epsilon)$ 是 $[\Sigma Z_\epsilon]_t$，其中
$$
            Z_\epsilon(t)=\int_0^{\pi/2}
             \min\big\{(\theta/\epsilon)^p,\epsilon/\theta\big\}
                                    J_\infty(e^t,\theta)\,d\theta .
$$
可固定充分小的 $p\in(0,1/384]$、$c>0,\ \epsilon_*>0$。令 $\mathcal L(b)=1+\log(1+|\log b|)$。则
$$
 \boxed{\quad
   |M_b(R,r)|+|U_b(x,y)|+|H_b(x,y)|\lesssim_\Lambda\mathcal L(b)
       \quad(\max(R/r,r/R)\le\Lambda,\ 0<b\le\epsilon_*) .
       \quad}                                                       \tag{1}
$$
对每个 $t\in\mathbb R,\ 0<\epsilon\le\epsilon_*,\ 0<v\le1$ 有
$$
 \boxed{\begin{aligned}
       \partial_t M-cA
          &\ge \tfrac\pi2[\Sigma(F_v-X)]_t+
                    \tfrac\pi2 W+p Z\\
          &\quad-C\big\{\epsilon^{1/8}
                    +(\epsilon/v)\log^2(e/\epsilon)
                    +\sqrt\epsilon\log(e/\epsilon)\big\}.
 \end{aligned}}                                                       \tag{2}
$$
$M,A,W,Z$ 在 $(t,\epsilon)$ 取值。特别原来的范围 $\epsilon^{1/16}\le v\le1$ 可用 $C\epsilon^{1/8}$，因而也可用 $C\epsilon^{1/32}$。常数可依赖给定试验，起点时间不依赖角度。对角上不要求两种半径独立抽取。

## 等半径的上盖

说明[同批短边](../../../ising-to-o-n/work/xy-cft/secant/sector.md)及[反角阶梯](../../../ising-to-o-n/work/xy-cft/selection/torque.md)的移用。沿用 $K_b(l)=K(\pi-b,l)$，$m_b(t)=\int_0^{e^t}lK_b(l)\,dl$，$A_b(t)=\int_0^b m_u(t)\,du$。写 $f_n$ 为内切半径 $e^t$ 的正 $2n$ 边形熵扣半周长乘 $s_*$。取 $n=2^j,\ b_j=\pi/n,\ d=e^t/n$，令
$$
                      C_j(t)=f_n(t)+2n A_{b_j}(\log d).
$$
这里 $C_j(t)$ 是短边记号，$C_1(t)$ 由[方形基准](budget.md#每个尺度上的费用)有共同上界及下界。足够大 $j$ 有
$$
  |C_{j+1}(t)-C_j(t)|\lesssim
                2^{-j}+d\int_{c_2d}^\infty K_{b_j}(l)\,dl,\qquad
  |M_{b_j}(e^t,e^t)-C_j(t)|\lesssim1.                               \tag{3}
$$
第一式按[半边同时扣除 (2)–(3)](../../../ising-to-o-n/work/xy-cft/secant/sector.md#半边上的同时扣除)，相邻两档多边形以各支持线的两次分开为变形。每一批朝上的边只用一张凸帽，整体竖向速度一时，在底部保留一块完整同宽矩形给 $s_*+O(e^{-t})$ 的上界。上沿各半边扣去无限角射线，主项由[真实梯形恒等式](budget.md#圆盘扇区和无限角)正好是 $s_*$。跨截线的两端尾积分只付 $O(1/d)$ 一次，其余半边用 $K_{b_j}$ 统一上盖。实际变形时速度 $O(d)$、参数总长 $O(1/n)$，故前两项成为 $O(2^{-j})$。固定多个首档用[逐端转动](../../../ising-to-o-n/work/xy-cft/selection/polygon.md#顶点转动)及逐尺度角式即可。

第二式用[实际双肩转平](../../../ising-to-o-n/work/xy-cft/modular/fillet.md#转平两端)、[圆角](../../../ising-to-o-n/work/xy-cft/secant/cap.md)和[作功公式 (2)](../../../ising-to-o-n/work/xy-cft/secant/work.md#作功的一致公式)。转平后的两截线端各留 $s_*/2$ 乘高度导数，取极限时已由周长项扣去。中段在变形中按有号进入，所需互补及远端支配分别由[无限角 (6)](budget.md#圆盘扇区和无限角)及[半圆盘尾 (8)](budget.md#每个尺度上的费用)给出。每个尖角的三角形替换费用为 $O(b_j)$，因为局部相合的长度 $D=e^t\tan(b_j/2)$，读数差之沿边积分 $O(1/D)$，乘速度 $O(b_jD)$。两个相切圆角的混合项按[逐档移动 (3)](../../../ising-to-o-n/work/xy-cft/secant/cap.md#相切时的混合项)，在 $d_i=2^{-i}D$ 处只付 $C d_i^2 e^{-t}/d_i$，合计 $O(b_j)$。故双肩恢复时除以 $b_j$、正多边形同时圆角时乘边数，都只留常数。把 $A_{b_j}$ 的上端由 $D$ 改回 $d$ 也只用同档的 $l^2 B_0(l)\lesssim1$。这些比较在小于格步时仍可按平均点数和单点熵读。


为在 (3) 求和，令 $b'_j=\min(1/16,\pi 2^{-j})$，
$$
  F_j(m)=\int_{2^m}^{2^{m+1}}lK_{b'_j}(l)\,dl,\qquad
  T_q=\sum_{s\ge0} F_{2s+d_0}(q+s).
$$
此处 $F_j(m)$ 是角矩档，不同于直臂割线。由 (6)、(8) 所引界，$F_j(m)\lesssim\min(1,2^{m-j})$，且对 $j$ 不增。对固定充分大整数 $d_0$，有 $T_q\lesssim 1$ 一致于整数 $q$。[同一阶梯的尾 (1)、(5)](../../../ising-to-o-n/work/xy-cft/selection/torque.md#阶梯和尾部估计)的输入均已齐备。具体地，长 $R=2^q\ge1$ 的一级反角阶梯在两端直线上求一阶矩，用转矩平衡扣去左右两个不同高度半矩形。矩形导数在 $H$ 的固定倍率内为 $s_*+O(1/H)$，对框深在 $[H,2H]$ 平均后的未消项为 $O(R/H)$。先送 $H$，再用真实局部角式使阶梯读数 $k(l)$ 满足 $\int_R^\infty l k(l)\,dl\lesssim1$。以同一只固定角 $1/16$ 的阶梯，在 $[2^sR,2^{s+1}R]$ 对照相合半径 $2^{2s}R$ 的浅角，得到
$$
             F_{2s+d_0}(q+s)
                 \le\int_{2^sR}^{2^{s+1}R}l k(l)\,dl+C2^{-s}.
$$
固定多个首项由 $F_j\lesssim1$，负 $q$ 由角总积分直接控制。

据此 $\sum_{j=0}^J F_j(q-j)\lesssim1+\log(1+J)$。按[区间移位](../../../ising-to-o-n/work/xy-cft/secant/exponential.md#从一侧的区间移到另一侧)设 $w_{m,k}=F_k(m)-F_{k+1}(m)$。第 $(m,k)$ 项被左式计入恰当 $m\le q\le m+\min(k,J)$。当 $N\le\min(k,J)<2N$，取 $N$ 二进且足够大，该权重落在至少 $cN$ 份 $T_s$ 内，$s\in[q-3N,q]$。故每档至多 $C N^{-1}\sum_s T_s\lesssim1$。小 $N$ 只读有界多个位置。对 (3) 的尾积分分段，置 $q=\lfloor t/\ell\rfloor$，以 $C\sum_{i\ge-i_0}2^{-i}F_j(q-j+i)$ 上盖，再对 $j\le J$ 求和，即得 $|C_J(t)|\lesssim1+\log(1+J)$。由 (3) 及开角单调，这给所有小角等半径 $M_b$ 的 (1)。以 $pz^{p-1}$ 平均即可给 $H_b$，因 $\mathcal L(bz)\le\mathcal L(b)+\mathcal L(z)$。

## 两半径微分的原格输入

按[双肩变分](../../../ising-to-o-n/work/xy-cft/modular/fillet.md#公式)记单半径项 $G_b$，有
$$
           \partial_x M_b(R,r)=\tfrac\pi2 G_b(R)+\pi W_b(R,r) .
                                                                    \tag{4}
$$
所需积分均可按固定紧参数段作。两侧水平力相等由[真实无限轮廓](budget.md#圆盘扇区和无限角)，$I_b$ 对开角不减、对各半径不增，$W_b\ge0$。局部支配只须在**固定有界原格半径段**。在两条最终仿射的射线上，远于 $C(R+r)$ 的读数差按[半圆盘 (8)](budget.md#每个尺度上的费用)控制，或直接用[力上界](../../../ising-to-o-n/work/xy-cft/modular/pivot.md)。为说明小角下的支配，不必用斜率趋于无穷的纵坐标作参数。在[转平坐标](../../../ising-to-o-n/work/xy-cft/modular/fillet.md#转平两端)按弧长计，竖直投影速度至多一，距相切点 $l\ge 4(R+r)$ 处各自的边和联合边在以根为心半径 $l/2$ 内均是同一支线。无穷区的两份双侧读数以 $2B_0(l/2)$ 上盖，近处可用单点界。故本处取导与幂平均均可在紧半径段先用有号位移再积分。两半径同时取导按同一截断图形的两段分别积分，允许对角标签。

将[单肩误差](../../../ising-to-o-n/work/xy-cft/modular/solo.md#误差)记作 $\mathcal U_\lambda(t)$ 以区别于实角势。令
$$
 m_\epsilon(\theta)=
       \min((\theta/\epsilon)^p,1)
        -A_0(p+\epsilon^{1/12})
                         \min((\theta/\epsilon)^p,\epsilon/\theta),
 \qquad
 Y_\epsilon^{\rm ret}(t)=\int_0^{\pi/2}m_\epsilon J_\infty\,d\theta .
$$
取 $A_0$ 足够大后再定 $p,\epsilon_*$ 使 $A_0(p+\epsilon_*^{1/12})\le1/2$。按[有号双臂原始函数](../../../ising-to-o-n/work/xy-cft/modular/variation.md#单个开角)及[角输运 (2)](../../../ising-to-o-n/work/xy-cft/modular/angle.md#合并并保留直臂的一部分)，有非负修正 $B_\epsilon(t)=K L_\epsilon^*(t)$，使
$$
 \begin{gathered}
      0\le B_\epsilon(t)\lesssim p\epsilon^{2/3},\qquad
      |\partial_{\log\epsilon} B_\epsilon(t)|\lesssim p\epsilon^{2/3},\\
 \begin{aligned}
    (\partial_x+\partial_y-c\partial_{\log\epsilon})
               (H_\epsilon+\Sigma B_\epsilon)
       \ \ge\ &
         \tfrac\pi2 \Sigma(Y_\epsilon^{\rm ret}-X)
         +\tfrac\pi2 W_\epsilon^* + p\Sigma Z_\epsilon
                          - C p\epsilon^{1/8} .
 \end{aligned}                                                       \tag{5}
 \end{gathered}
$$
$W_\epsilon^*$ 是对应的双向幂平均作功，速度可在 $[0,c]$ 内任取。这里使用了原证合并前的实际负项。具体依赖为

* [长轮廓的两独立端](../../../ising-to-o-n/work/xy-cft/modular/rail.md#几何和结论)只用矩形割线及九格的 $F_d,G_d^+$。本单元[逐尺度费用](budget.md#每个尺度上的费用)使二进 $m,d\ge1$ 情形的上界为 $C u(W/m^2+1/d)$，其中 $W$ 是轮廓长、$u$ 是位移。按[倾斜双臂的夹逼](../../../ising-to-o-n/work/xy-cft/modular/column.md#将前沿夹在两者之间)，取 $m\asymp r,\ d\asymp r b^{3/4},\ u=d/2$，故原式 $2b B_{\lambda,b}(r)\lesssim b^{2/3}+b^{1/4}$。$d<1$ 时单点上界 $C r^2 b^2\lesssim b^{1/2}$ 也足够。
* [两臂共同进入](../../../ising-to-o-n/work/xy-cft/modular/arm.md#两臂共同进入的有号代价)中的熵差 $\Delta$ 是给定圆盘后两臂的条件互信息，$0\le\Delta\le8b^{-1/3}E_{e^t}(e^t)$。共同进入的贡献保留为 $\Delta'$，其余负部只留原文的远端权 $\lambda/\theta$。与前项相加按 $b$ 积分，得[单肩 (1)](../../../ising-to-o-n/work/xy-cft/modular/variation.md#单个开角)及[幂平均 (2)](../../../ising-to-o-n/work/xy-cft/modular/variation.md#幂平均)。此时 $V_*$ 有共同常数上盖，$E_{e^t}(e^t)\lesssim1$ 由[真实短臂](arm.md#长短尺度)。所以 $B_\epsilon$ 及其角导数均有 (5) 第一行上盖。
* 径向变分按 (4)，减去开角导数时用相邻二角的单调差，代价为常数乘两份单肩误差及作功。先将 $c$ 取小保留一半作功，再按[幂平均误差](../../../ising-to-o-n/work/xy-cft/modular/angle.md#合并并保留直臂的一部分)把单肩导数移到左边，选 $A_0$ 吸收 $Z_\epsilon$ 系数并余出 $pZ_\epsilon$。负项只余 $C p(\epsilon X+\epsilon^{1/8}V_*+\epsilon^{2/3} E_{e^t}(e^t))$ 在两半径之和，正好给 (5)。无需把这里的单位臂上盖换成 $Y$。


## 固定窗口的直接估计

在 (5) 取速度零和 $x=y=t$。等半径的上界已得，故对任一固定长度 $T>0$，有
$$
      \sup_s \int_s^{s+T} Y_\epsilon^{\rm ret}(t)\,dt
                                      \lesssim_T\mathcal L(\epsilon).
                                                                    \tag{6}
$$
事实上只须端点处 $|H_\epsilon|$ 及 $B_\epsilon$ 的上界、$W_\epsilon^*,Z_\epsilon\ge0$ 和 $X\lesssim1$。特别在一个固定小角上用 $m_\epsilon\ge \tfrac12\min((\theta/\epsilon)^p,1)$，得 $\mathcal J_p=\int\min(\theta^p,1)J_\infty\,d\theta$ 在每个此类窗内有共同积分上界。

(5) 所引单角原始函数式在相同窗口上直接积分，得
$$
    \int_s^{s+T}\mathcal U_\lambda(t)\,dt
       \lesssim_T 1+\int_s^{s+T}\!\int_{\lambda/128}^{\pi/2}
                                            J_\infty\,d\theta\,dt
                    \lesssim_T\mathcal L(\lambda)
$$
于充分小的正 $\lambda$。确实原始函数在两端至多 $C\lambda^{2/3}E_{e^t}(e^t)$，$V_*$ 有界，$\theta^{1/12}$ 权可用 $\mathcal J_p$，远端权至多 $128$，最后用 (6) 取 $\epsilon=\lambda/128$。由[径向项的下界 (3)](../../../ising-to-o-n/work/xy-cft/modular/angle.md#半径方向)，$G_b(R)\ge -C(1+\mathcal U_{2b}(\log R))$。所以在 (4) 从小对角走到 $(R,r)$，再走到大对角，每段下降至多 $C_\Lambda\mathcal L(b)$。两端的对角夹逼就给全部 $M_b$ 的 (1)。对 $H_b$ 再幂平均，对 $U_b$ 用单调性 $M_b\le U_b\le 2M_{2b}-M_b$，必要时缩小角度门槛。

最后把 (5) 同时作时间平滑和双标签平均。$\Sigma B_\epsilon$ 的时间导数移到 $\varphi'$ 后只付 $O_\varphi(p\epsilon^{2/3})$，角导数同阶。按[真实角积分 (2)](arm.md#长短尺度)有
$$
                  Y_\epsilon^{\rm ret}(t)
                           \ge F_v(t)-L_{\epsilon,v}(t) .
$$
上述 $m_\epsilon$ 在 $\theta\ge\epsilon$ 时满足 $1-m_\epsilon\le\epsilon/\theta$，其余角用 $0\le m_\epsilon\le1$ 即可。于是[截线角损失](tilt.md#结论)直接给出 (2)。在固定正开角的紧段内按[已平滑的斜率](../../../ising-to-o-n/work/xy-cft/selection/transport.md#同一张表的斜率)先传有限改变量再取导，$\partial_t$ 可移至试验函数，幂平均对数导数由变上限得到，故每个中心都成立。

另由 (6)、(2) 以前的割线上盖，对 $\epsilon=v^2$ 有
$$
                \sup_{s\in\mathbb R}\int_s^{s+T}F_v(t)\,dt
                          \lesssim_T 1+\log(1+|\log v|).
$$
对负时间也在同一范围有效。上述证明没有假定未删角的 $Y$ 在每个固定宽窗有一致上界。与[原固定开角证明](../../../ising-to-o-n/work/xy-cft/secant/local.md)相比，(5) 后的步骤不需要径向多边形给出的卷积自洽估计或公共顶弧的长短边比较。本页只给输运，未用此式推出所有足够晚的格距上固定割线的下界。
