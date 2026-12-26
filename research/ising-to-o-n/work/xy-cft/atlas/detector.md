# 在过去光锥无穷远读取整张光面的能量

**研究推导，待复核。** 三维自由 XY 在 $\beta_\chi$ 满足 [W](../normalization.md)。取[外楔交的光面测度](../action/moment.md)，记
$$
       p=P_v,\quad H=P_u,\quad k=P_y,\qquad
       P_f=\int f(y)\,d\mu(y),\quad Q=P_{y^2},\quad pY=P_y^{\rm cut}.
$$
约定 $T(u,v,y)=e^{i(uH+vp+yk)}$，$H+p$ 为物理能量。此处的极限是把整张光面向负 $u$ 平移，横向坐标按同一长度归一。使用外楔交，未识别为内部磁词代数。

## 结论

记 $\mathcal A_f=e^{-iP_f}M(W)e^{iP_f}$，令
$$
       N_{L,0}=T_u(-L)\mathcal A_{y^2/L} T_u(L),\quad
       N_0=\bigvee_{L>0}N_{L,0},\qquad
       \mathcal H_s=\overline{N_0'\Omega}.
$$
在 $\mathcal H_s$ 上有一份取值于共同谱的随机正测度 $\mathsf E$，定义在实射影直线 $\overline{\mathbb R}=\mathbb R\cup\{\infty\}$ 上。对每个实连续 $g$ 和每个实参数 $b$，
$$
 \boxed{\begin{aligned}
  D_L(g)&=T_u(-L)P_{(1+(y/L)^2)g(y/L)}T_u(L),\\
  e^{-ibD_L(g)}\xi&\longrightarrow e^{-ib\mathsf E(g)}\xi
                          \qquad(\xi\in\mathcal H_s),\\
  \mathsf E(1)&=H+p,\quad
  \mathsf E\left(\frac{z^2-1}{1+z^2}\right)=H-p,\quad
  \mathsf E\left(\frac{2z}{1+z^2}\right)=k .
 \end{aligned}}                                                       \tag{1}
$$
这是同时给出能量和两个有符号动量的圆周测度，保留 $\infty$ 方向。全部读数与平移强对易。等式限制到 $\mathcal H_s$，极限前的算子作用在全空间，未要求保持该子空间。

对有界 Lipschitz 函数 $h$，写 $D(h)=\mathsf E(h(z)/(1+z^2))$。它实际搬动同一个过去锥的切口。具体取 $c_h\ge\operatorname{Lip}(h)^2/4$，$c_0=0$，置
$$
 \begin{aligned}
    f_{L,h}(y)&=y^2/L+h(y/L)+c_h/L,\\
       N_{L,h}&=T_u(-L)\mathcal A_{f_{L,h}}T_u(L),
                 \qquad N_h=\bigvee_{L>0}N_{L,h}.
 \end{aligned}
$$
$\overline{N_h'\Omega}$ 都等于 $\mathcal H_s$。令 $s$ 为至此空间的正交投影，$V_h(t)$ 为 $sN_hs$ 在 $\mathcal H_s$ 中的模群，取 $\delta^{-it/(2\pi)}$。则
$$
 \boxed{\begin{aligned}
      sN_hs&=e^{-iD(h)}sN_0s\,e^{iD(h)},\\
      V_h(t)&=e^{-i(1-e^{-t})D(h)}V_0(t),\\
      V_0(t)\mathsf E(g)V_0(-t)&=e^{-t}\mathsf E(g).
 \end{aligned}}                                                      \tag{2}
$$
这没有证明 $\mathcal H_s$ 是整个空间，亦未证明锥的模群在 $\mathcal H_s$ 上就是伸缩。

## 递增性与退化部

设 $L'>L$，$a=L'-L$，$\epsilon=1/L-1/L'$。用 $\mathcal T_a f(y)=\inf_x(f(x)+(y-x)^2/a)$。完全平方给
$$
      \mathcal T_a f_{L,h}(y)=
          y^2/L'+\mathcal T_\epsilon h(y/L')+c_h/L
                       \ge f_{L',h}(y).
$$
不等号由 $\mathcal T_\epsilon h\ge h-\epsilon\operatorname{Lip}(h)^2/4$。按[二次剖面的代数包含](../modular/drift.md#逐步传递剖面)和剖面单调性，$N_{L,h}\subset N_{L',h}$。改变修正常数只使各切口在 $v$ 上相差趋零的常平移。对一个固定阶段的元素取越来越晚的阶段，利用强连续性得到极限代数的双向包含。故 $N_h$ 不依赖这个选择，且 $h\le h'$ 时 $N_{h'}\subset N_h$。特别 $N_{h+b}=T_v(-b)N_h T_v(b)$。

$N_0$ 含全部过去锥内部的实际局部磁代数，因为各 $N_{L,0}$ 含 $T_u(-L)F_L$ 的代数，这些区域递增穷尽过去锥。另一条性质是 $N_0$ 沿任何过去因果方向内移。写平移 $a=(-c,-b,d)$。对 $L>0,\ L-c>0$ 有
$$
       T(a)N_{L-c,0}T(-a)
           =T_u(-L)\mathcal A_{(y-d)^2/(L-c)+b} T_u(L).
                                                                    \tag{3}
$$
若 $c>0,\ b\ge d^2/c$，右侧剖面减去 $y^2/L$ 的最小值为 $b-d^2/c\ge0$。$c=0,d=0,b\ge0$ 的情形直接成立。

对有循环真空的代数 $N$，记 $E_N=\overline{N_{\rm sa}\Omega}$。其真空支撑投影 $s_N$ 投到 $\overline{N'\Omega}$，属于 $N$。在 $s_N\mathcal H$ 上 $s_NNs_N$ 标准。还有
$$
         E_N=(1-s_N)\mathcal H\oplus
                          \overline{(s_NNs_N)_{\rm sa}\Omega}.
$$
确实对 $X\in N$ 取 $(1-s_N)Xs_N$ 加其伴随作用在真空上，得到 $(1-s_N)X\Omega$。故第一项就是 $E_N\cap i E_N$。由 (3) 及[正能量半平面唯一性](../modular/cone.md#可有复退化部)，$1-s$ 的像约化所有平移。两份常剖面把 $N_h$ 夹在 $N_0$ 的两个 $v$ 平移之间，两端退化部相同，故 $s_{N_h}=s$。在标准部分用[反向 Borchers 关系](../coboundary/order.md#稳定截锥的变换)，得
$$
            V_0(t)T(a)V_0(-t)=T(e^{-t}a).                            \tag{4}
$$
先取过去因果方向，再取差即可。

## 有界读数

每个 $N_{L,h}$ 标准，记相应模群为 $V_{L,h}$。由递增性，$E_{N_{L,h}}$ 递增穷尽 $E_{N_h}$，这用到自伴单位球的强稠密性。于是[图第一槽](../equality/mean.md#两层正差) $(1+\delta_{L,h})^{-1}$ 强趋于 $1-s$ 加上标准部分的图第一槽。后者在 $s\mathcal H$ 上在端点 $0,1$ 都无原子。因此对 $\xi\in s\mathcal H$，
$$
                V_{L,h}(t)\xi\longrightarrow V_h(t)\xi .
$$
具体地，在 $[0,1]$ 内去掉两个端点小邻域，用连续函数演算读出模酉群。两端误差在 $\xi$ 上的上极限由极限图第一槽在稍大端点邻域的谱质量平方根控制。

写 $D_L^0(h)=T_u(-L)P_{h(y/L)}T_u(L)$。令 $r=1-e^{-t}$。由[光面模群公式](../action/horizon.md#结论)，
$$
   V_{L,h}(t)V_{L,0}(-t)
               =\exp[-ir(D_L^0(h)+c_h p/L)] .
                                                                    \tag{5}
$$
故 $e^{-irD_L^0(h)}$ 在 $s\mathcal H$ 上有强极限 $V_h(t)V_0(-t)$。所有实 $r$ 用小步相乘延伸，强极限给强连续酉群，记生成元为 $D(h)$，参数用负号。各 $D(h)$ 线性而且强对易，因为每个有限 $L$ 的群都如此，极限又均在 $s\mathcal H$ 内。$h\ge0$ 时 $D(h)\ge0$，由谱律的弱收敛即知。因 $D(1)=p$，故 $|D(h)|\le\|h\|_\infty p$。

把有限阶段从 $N_{L,0}$ 搬到 $N_{L,h}$ 的正是 $U_L=\exp[-i(D_L^0(h)+c_hp/L)]$。对 $X\in N_{L_0,0}$，$L\ge L_0$ 时，$sU_L X U_L^*s$ 落在 $sN_hs$，并在 $s\mathcal H$ 上弱趋于 $e^{-iD(h)}sXs\,e^{iD(h)}$。遍历 $L_0$ 及其自伴单位球的强极限，得 (2) 第一式的一个包含。取 $X\in N_{L_0,h}$ 用 $U_L^*$ 得另一个包含。第二式即 (5) 的极限。又在有限阶段 $V_{L,0}(t)$ 将各 $D_L^0(h)$ 乘 $e^{-t}$，因而极限给出 (2) 的末式对这类函数的版本。

## 二次读数及整个圆周

取 (3) 的任意实平移。该代数的模群乘 $V_{L,0}(-t)$，在 $s\mathcal H$ 上强趋于 $T(ra)$，由 (4) 立得。另一方面相减两个剖面，所得有限阶段的比值为
$$
       \exp\left[-ir\left(
            \frac{cL}{L-c}D_L^0(z^2)
              -\frac{2dL}{L-c}D_L^0(z)
                 +\left(b+\frac{d^2}{L-c}\right)p\right)\right].
                                                                    \tag{6}
$$
这里 $D_L^0$ 沿用同一定义在至多二次增长的剖面上。先取 $(c,d,b)=(0,1,0)$，再取 $(1,0,0)$，对小 $r$ 及其整数倍得
$$
        D_L^0(z)\longrightarrow k/2,\qquad
        D_L^0(z^2)\longrightarrow H
$$
按酉群在 $s\mathcal H$ 上的强收敛理解。第二式中 $L/(L-1)$ 可去掉，因为带该因子的生成元在每个 $\xi\in s\mathcal H$ 上的谱律弱收敛到有限谱律，故紧。先在固定有界谱段上一致控制相位差，再放开谱段即可。

这些群与之前各群仍有联合强极限。故所有 $D(h)$ 与时空平移都强对易。用 $g=1$ 及 $g=h/(1+z^2)$，$h$ 光滑紧支，已可对 $C(\overline{\mathbb R})$ 一致稠密的子空间取极限。此子空间上的极限具有正性并由 $(p+H)\|g\|_\infty$ 控制。取可数有理线性稠密族并保留逐谱点序，在共同谱中用正泛函的测度表示给出 $\mathsf E$。对其余连续函数，有限阶段还有
$$
              |D_L(g)-D_L(g')|\le \|g-g'\|_\infty D_L(1).
$$
$D_L(1)$ 的谱律在每个 $\xi\in s\mathcal H$ 上紧，故可以一致逼近后取极限，得到 (1)。由 (4) 和有界读数的模伸缩得 (2) 末式。这里的 $\mathsf E$ 按谱点是正测度，未说它是投影值测度。

## 切口的几何协变

以 $S_t=e^{itD}$ 表物理伸缩，$B_t$ 表沿 $x$ 的推进，$U(N_a)$ 表[零向旋转](../coboundary/order.md#稳定截锥的变换)。三群都保持 $N_0$，因为各 $N_{L,0}$ 是
$$
      u>-L,\qquad v<2b y-b^2u
$$
所定楔形的代数对 $b\in\mathbb R$ 取交，三群均置换这一族，只将 $L$ 同比伸缩或保持不动。因此它们保持 $\mathcal H_s$ 并与 $V_0(t)$ 对易。在 $s\mathcal H$ 上有
$$
 \begin{aligned}
     S_t D(h) S_{-t}&=e^t D(h),\\
     B_t D(h) B_{-t}&=e^{-t}D(h(e^t\,\cdot)),\\
     U(N_a)D(h)U(N_a)^*&=D(h(\,\cdot+a)).
 \end{aligned}                                                       \tag{7}
$$
这些变换在有限阶段先将 $L$ 换成 $e^t L,e^t L,L$。第三式中 $U(N_a)$ 保持全部 $P_f$，并将 $T_u(-L)$ 搬成 $T_u(-L)T_y(-aL)T_v(-a^2L)$。横向平移在 $h$ 的变元上加 $a$，得所写符号。第一、二式来自光面切口按几何变换，先取折线，再按[光面的二阶矩](../action/moment.md#趋于抛物线的凸函数)逼近。三式同样适用于 (6) 中两项的极限。特别，若 $V_0(t)=e^{itK}$，则
$$
              K+D
$$
的谱投影与整份 $\mathsf E$ 对易。这里对射影直线只用了保持 $\infty$ 的仿射变换，尚未推出变动该点的 Lorentz 变换律。
