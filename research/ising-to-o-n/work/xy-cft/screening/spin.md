# 每个大偶角频率上两份磁对谱的首个差

**研究推导，待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的任一[共形不动场](../oddgain/fixed.md)，用单位磁二点及 $h=\Delta\in(1/2,3/4)$。对[单轴读数](../hitting/axis.md)中的中性和二荷对，下面在**每一个**大偶数平面角频率上读出真角流造成的谱差。论证在[径向四点展开](../stress/contour.md#两个正通道)内用交叉对称和系数提取。大自旋扭率聚集的背景见 [Pal、Qiao、Rychkov](https://arxiv.org/abs/2212.04893)。本页的量按平面谐波计，包含后裔，没有假设单条初级轨道的渐近展开。

## 谱和式

在过原点的一张二维平面，以 $u$ 作复坐标。写
$$
       V_{IJ}(u)=|2u|^{2h}[I(-u)J(u)],
       \qquad S=(V_{XX}+V_{YY})/2,\qquad
                 T=(V_{XX}-V_{YY})/2 .
$$
取 $V_{IJ}(u)=\sum u^a\bar u^b v_{a,b}^{IJ}$，其中 $d=a+b$ 是径向能量，$m=b-a$ 是本页的角频率。对 $S,T$ 也用同一约定。相应系数的模平方测度记为 $\mu_{IJ},\mu_S,\mu_T$。在 $b-a=m$ 上的限制简记为 $\mu_{IJ,m}$ 等，只写剩下的 $a$ 变量。$\mu_S+\mu_T=\mu_{XX}=\mu_{YY}$。$V_{XX},V_{YY}$ 的系数内积给有号测度 $\mu_S-\mu_T$，因 $S,T$ 的内部荷正交。

对 $0<\rho<1$ 写
$$
 \begin{aligned}
       q&=2h,\qquad
       A(\rho)=\left(\frac{4\rho}{1-\rho^2}\right)^q,\qquad
       x=\left(\frac{1-\rho}{1+\rho}\right)^2,\\
       H_l(x)&=x^{l+1/2}
               \sum_{p\ge0}\frac{(l+1/2)_p(1/2)_p}
                                    {p!(l+1)_p}\,x^{2p},\\
       g_1&=\mu_{XY}\{(3/2,1/2)\},\qquad
       g_2=\mu_{XX}\{(5/2,1/2)\} .
 \end{aligned}
$$
上升阶乘记为 $(\cdot)_p$。$g_1,g_2$ 严格正。沿正偶数 $m\to\infty$ 有
$$
 \boxed{\begin{aligned}
  \int \rho^{2a}\,d(\mu_{S,m}-\mu_{T,m})
    &=\frac{A(\rho)g_1 H_1(x)}{2\Gamma(q-1)}
                             m^{q-2}+o(m^{q-2}),\\
  \int \rho^{2a}\,d(\mu_{S,m}+\mu_{T,m})
    &=2 A(\rho)\left\{
       \frac{m^{q-1}}{\Gamma(q)}
       +\frac{m^{q-2}}{\Gamma(q-1)}
           \left[\frac q2+\frac{q\rho^2}{1-\rho^2}
                              +\frac{g_2}4 H_2(x)\right]\right\}
                                +o(m^{q-2}).
 \end{aligned}}                                                     \tag{1}
$$
余项在 $0<\rho<1$ 的紧区间一致，可对 $\rho$ 作任意固定阶微分。对于绝对差，还有严格加强
$$
 \boxed{\qquad
         m^{2-q}\int \rho^{2a}\,d|\mu_{S,m}-\mu_{T,m}|
                            \longrightarrow+\infty .
       \qquad}                                                       \tag{2}
$$
这里先在固定 $(a,b)$ 上合并全部重数和后裔，再作差。若先按空间初级族分开，绝对差只会更大。

## 交叉通道中恰为半次的权

沿用[四点径向坐标 (1)](../stress/contour.md#两个正通道)。在 $b=1/2$ 上，
$$
         \int x^a\,d\mu_{XY}(a,\{1/2\})=g_1 H_1(x),\qquad
         \int x^a\,d\mu_{XX}(a,\{1/2\})=g_2 H_2(x).                  \tag{3}
$$
确实两腿均为内部半周转动偶，除真空外标量能量至少 $2h>1$。自旋 $l>0$ 的初级能量至少 $l+1$。任一次平移不能减小 $a,b$。故 $b=1/2$ 只来自能量 $l+1$、平面极端自旋的守恒初级及其一直沿该方向的平移。由[守恒初级的筛选](../oddgain/conserved.md)，在 $XY$ 只可能是角流，在 $XX$ 只可能是应力。两者的两磁点系数都非零，见[真通量 (1)](../oddgain/fixed.md)。取平面内的分离向量，方向的 $l$ 次无迹幂在极端角频率上的投影非零，故 $g_l>0$。

给出后裔的系数。对这一极端分量，令 $p=l+1/2$ 为其 $a$ 权，$\xi$ 为该分量的单位态。取平面上的升元 $P$ 使 $a$ 增一、$b$ 不变，降元 $K=P^*$。具体在点词上 $P$ 是各 $z$ 导数之和，$K$ 的位置作用为 $\sum (z_j^2\partial_{z_j}+h z_j)$，$z$ 为平面的复坐标。由[截能生成元](../stress/radial.md#截能生成元)有 $[K,P]=2D_a$，$D_a$ 是 $a$ 权，$[D_a,P]=P$。故 $\|P^n\xi\|^2=n!(2p)_n$。

用 $K$ 移过去算 $\langle P^n\xi,V_{IJ}(u)\rangle$。在平面上，未乘 $|2u|^{2h}$ 的两点与 $\xi$ 的配对正比于
$$
                  (z_2-z_1)^{p-h}
                       (\bar z_2-\bar z_1)^{1/2-h} .
$$
共同平移的导数因 $\xi$ 初级而消失，次数由两权确定。按 $K$ 的形式参数 $s$ 演化，$z_j$ 换成 $z_j/(1-s z_j)$，每点乘 $(1-sz_j)^{-h}$。原来的归一因子留在导数外。在 $z_1=-u,z_2=u$ 处，配对多出 $(1-s^2 u^2)^{-p}$。因此只有 $n=2j$ 的系数，每项的模平方相对首项为
$$
      \frac{(2j)!\,(p)_j^2}{(j!)^2(2p)_{2j}}
           =\frac{(p)_j(1/2)_j}{j!(p+1/2)_j}.
$$
这证明 (3)。只需逐有限阶使用升降，未取无界生成元的复群作用。

## 两个边界奇点

置 $z(r)=4r/(1+r)^2,\ H(r)=((1-\sqrt r)/(1+\sqrt r))^2$，根号取主值。写 $\mathbf G^{IJKL}$ 为四点函数先乘两对距离的 $2h$ 次幂，再用两份径向变量的表示。对 $B=Y$ 或 $X$ 取
$$
              F_B(\zeta)=\mathbf G^{XXBB}(\rho^2/\zeta,\zeta).
$$
在 $\rho^2<|\zeta|<1$，其 Laurent 级数只有偶次项，$m$ 次系数正是 (1) 首行或次行的左端。将四点循环一次，交叉式给
$$
     F_B(\zeta)=(1-\zeta)^{-q}
       \left(\frac{4\rho\zeta}{\zeta-\rho^2}\right)^q
       \int H(\rho^2/\zeta)^a H(\zeta)^b\,d\mu_{XB}(a,b).           \tag{4}
$$
先沿实区间使用，再延拓。对 $|\zeta|=1$ 上除 $\pm1$ 以外的每个点，两个 $H$ 的模严格小于一且均非零。由两份正谱的绝对收敛，(4) 在这些点的邻域全纯。接近 $+1$ 时 $H(\rho^2/\zeta)\to x$，$H(\zeta)=(1-\zeta)^2/(1+\sqrt\zeta)^4$。在避开从一向右切线的任一固定闭角域，分支均可由圆内实轴选定。

提取 $b=0$ 的真空及 $b=1/2$ 的 (3)，其余为 $o(|1-\zeta|)$。确实把各余项除以 $|1-\zeta|$ 后逐项趋零，且共同受固定正半径小于一的两份径向变量的可和上盖。这里不需要 $b>1/2$ 的部分与半次有统一间隙。因此
$$
 \begin{aligned}
      F_Y(\zeta)&=\tfrac14 A(\rho) g_1 H_1(x)(1-\zeta)^{1-q}
                         +o(|1-\zeta|^{1-q}),\\
      F_X(\zeta)&= A(\rho)(1-\zeta)^{-q}
            + A(\rho)\left[\frac{q\rho^2}{1-\rho^2}
                              +\tfrac14 g_2 H_2(x)\right]
                              (1-\zeta)^{1-q}
                         +o(|1-\zeta|^{1-q}).
 \end{aligned}                                                       \tag{5}
$$
负端由偶性取 $\zeta\mapsto-\zeta$。对紧 $\rho$ 区间还可在各点取共同小复邻域，故余项在固定阶 $\rho$ 导数下保留。这里在负实轴旁直接用偶性，不要求 (4) 的根号跨过自己的切线。

说明从 (5) 到系数的误差。减去两端的已列幂项。在每端用半径 $1/m$ 的小圆、开向外侧且同径向成固定锐角的两条线段，将系数积分的圆周移至稍大于一的地方。避开两端的小段外只付指数小量。小圆上余项的积分是 $o(m^{q-2})$。线段上令 $r$ 为到端点的距离，$|\zeta|^{-m-1}\le C e^{-cmr}$，积分
$\int_{1/m}^{r_0}o(r^{1-q})e^{-cmr}\,dr=o(m^{q-2})$。这里 $1<q<3/2$，来自另一端的有界项也可吸收。内侧可能有负次 Laurent 项，不影响所用环上的挪动。最后
$$
       [\zeta^m]\,(1-\zeta)^{-q}
          =\frac{m^{q-1}}{\Gamma(q)}
             \left(1+\frac{q(q-1)}{2m}+O(m^{-2})\right)
$$
由阶乘比得。负端对偶数的系数相同，相加得 (1)。

## 不能由有界变差的一阶谱修正产生

由 (3) 中的阶乘比，
$$
       H_l(x)=
           \frac{\Gamma(l+1)}{\sqrt\pi\,\Gamma(l+1/2)}
                   \log\frac1{1-x^2}+O(1)\qquad(x\uparrow1).
                                                                    \tag{6}
$$
的确第 $j\ge1$ 项除去 $x^{l+1/2+2j}$ 后是所示常数除以 $j$ 加 $O(j^{-2})$。因此 (1) 第一行除去 $m^{q-2}$ 的极限，在 $\rho\downarrow0$ 时为
$$
                      c\,\rho^q\log(1/\rho)+O(\rho^q),\qquad c>0 .
$$
这迫使 (2)。否则固定 $\rho_0\in(0,1)$，在一列偶 $m$ 上把
$$
              m^{2-q}\rho_0^{2a}\,d(\mu_{S,m}-\mu_{T,m})
$$
推到 $y=e^{-2a}\in[0,1]$，可抽得有限有号测度的弱极限 $\omega$。对每个正整数 $n$，用 (1) 的 $\rho=\rho_0 e^{-n}$ 先送 $m$ 再看 $n\to\infty$，得
$$
           \int y^n\,d\omega(y)
                         =e^{-n q}\big(c\rho_0^q n+O(1)\big).        \tag{7}
$$
这些矩的指数增长率使 $\omega$ 的支撑在 $[0,e^{-q}]$。说明有号情形。取 $\int(z-y)^{-1}d\omega(y)$，在 $|z|>1$ 展开的矩级数由 (7) 可延至 $|z|>e^{-q}$，且在该处的正实轴上实值。对支在 $(e^{-q},\infty)$ 内的连续紧支函数，将负虚部在高度 $\epsilon>0$ 积分再除以 $\pi$，由 Poisson 核近似得到该函数对 $\omega$ 的积分。解析延拓使它为零。于是 (7) 绝对值至多 $\|\omega\|_{\rm TV}e^{-nq}$，矛盾。

## 真正投到第一色

用[第一色投影](../hitting/axis.md#第一色空间中的投影) $\Pi$，记 $\mu_\parallel$ 为 $\Pi V_{YY}$ 的系数模平方测度，仍按 $b-a=m$ 作限制。由 (1)、(2) 有
$$
 \boxed{\qquad
      m^{3-q}\int \rho^{2a}\,d\mu_{\parallel,m}\longrightarrow+\infty
                      \qquad(0<\rho<1).
        \qquad}                                                     \tag{8}
$$
事实上 $\Pi$ 与能量及角频率对易，且保留 $V_{XX}$ 的各项。在每个 $(a,b)$ 对其与 $\Pi V_{YY}$ 用 Cauchy，再对这些位置的正权和用一次，就有
$$
  \left(\int\rho^{2a}\,d|\mu_{S,m}-\mu_{T,m}|\right)^2
     \le \int\rho^{2a}\,d\mu_{XX,m}
                     \int\rho^{2a}\,d\mu_{\parallel,m}.
$$
得 (8)。另由 (1) 的首行，也能按 $\mu_S,\mu_T$ **分别**在任一固定 $\rho_0$ 权下取得如下必要的总变差结论。两者各自扣掉下面这份共同首项，
$$
         \frac{m^{q-1}}{\Gamma(q)}\,
                4^q\sum_{j\ge0}\frac{(q)_j}{j!}\,
                                    \delta_{h+j}(da).
$$
对所得任一有号余量乘 $m^{2-q}$，若对应的对数项系数不为零，其加权变差趋于无穷。证明同 (6)–(7)，对数系数正比于
$$
       g_2\frac{\Gamma(3)}{\Gamma(5/2)}
                    \ \pm\ g_1\frac{\Gamma(2)}{\Gamma(3/2)} ,
$$
中性取正号。特别中性必有此结论。对数项在有限角频率上无需被解释为某一枚移动的扭率原子。

(8) 是可见质量的下界。与[未读磁对的必要下界 (1)](../hitting/light.md#正测度)比较，目前仍容许绝大部分质量在未读部分。即使知道 (1) 中每个固定阶导数的极限，也不能把有号首项的展开直接换成两测度在各个共同点上的重叠上界。
