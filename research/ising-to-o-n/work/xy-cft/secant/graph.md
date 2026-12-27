# 整圈的真实梯度和模后向量

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$ 的任一伸缩不动磁聚点。采用[共同转角的有号表 (3)](stationary.md#在同一个起点使用二进表)，所有有界几何及无界普通项的两只盘均在时零单位盘 $M$ 紧内。用[真实梯度的负阶极限](../cofinal/distribution.md)和[两翼之间的短角估计](../membrane/sector.md)撤去[后裔相消 (1)](jet.md#读数与结论)中的模四分之一次幂。因而在全部普通标量上可同时读取，无须对每个初级分别控制制备成本。

## 负阶向量

写 $D=D_{\rm p}$，$\mathcal H_m=\operatorname{Dom}(1+D)^m$，$m>0$，范数为 $\|\cdot\|_m$，$\mathcal H_{-m}$ 为相应负阶空间。对一项有隙开口用[固定仪器与删缝同一极限 (2)](../cofinal/distribution.md#结论)的中心化梯度 $G_C$，普通信息用[真实一阶向量](../cofinal/score.md#同一线性读数)。起始表中若有长臂，先取[有直线分隔的有限和](../cofinal/euclid.md#可对整份有号表先逐项送检测级)。所有项均先各自送检测级。用表下标表示按给定系数线性延拓，转角平均按实际共同转动读取。

为使指数的来源清楚，设短管上取以下任一可用的 $b,m$，
$$
      \|G_{C_h}\|_{-m}\le C_m h(1+\log(1/h))^{-1-b},
                 \qquad b>0,\qquad m>3.                            \tag{1}
$$
采用[短管的负阶界 (2)](../membrane/sector.md#结论)，具体取值见下文。两处新增都长至多 $h$，底管角长 $h/2$，所以适用。记
$$
   G^{[N]}=\overline{G_{\mathcal R_{h_0}}}
                    -\sum_{j<N}\frac{2\pi}{h_j}\overline{G_{D_j}},
           \qquad G=\lim_{N\to\infty}G^{[N]} .
$$
则
$$
        \|G-G^{[N]}\|_{-m}\le C_m (1+N)^{-b},\qquad
                    \langle G,\Omega\rangle=0 .                    \tag{2}
$$
确实 $h_j=2^{-j}h_0$，一档费用为 $O_m((1+j)^{-1-b})$。转角为真实几何酉，支撑在一份固定紧族上，故该估计也给绝对收敛和可积性。若旋转中心不在盘心，只须一份固定平移来回。任何紧集内的共形运动在各个 $\mathcal H_{\pm m}$ 上一致有界，理由同[共形生成元的图范数上盖](../cofinal/distribution.md#模的四分之一次幂在这里不增阶)，对正整数阶将 $D$ 共轭回有限个一次移带元的线性组合，再作对偶与插值。

## 模后得到指数尾

写 $J=\Delta_M^{1/4}$，$J'Y=\Delta_M^{-1/4}Y\Omega$。取 $a>0$ 充分小，使全部有界几何及相关两只盘仍严格在同心盘 $M_{e^{-a}}$ 内。于是存在一份普通 Hilbert 向量 $X$，满足
$$
 \boxed{\begin{gathered}
       X=J G,\qquad E_L X=X_L\quad(L<\infty),\\
       \|e^{aD/2}X\|\le C_{a,m},\qquad
              g(Y)=\langle X,J'Y\rangle\qquad(Y\in M').
 \end{gathered}}                                                     \tag{3}
$$
这里 $E_L=\mathbf1_{[0,L]}(D)$，$X_L$ 是[此前的逐带极限](jet.md#读数与结论)，$g$ 是[外部有号的一阶泛函](residue.md#结论)，在常数上取零，作复线性延拓。$J$ 用下述实闭包延拓读出。估计也适用于部分和，且 $J(G-G^{[N]})$ 在所列指数图范数中的尾至多 $C_{a,m}(1+N)^{-b}$。

确实对 $M_{e^{-a}}$ 自伴真空实闭包中的 Hilbert 向量 $w$，令 $S_a$ 为按长度乘 $e^a$ 的酉，则
$$
        Jw=e^{-aD} J S_a w,\qquad
        \|e^{aD/2}Jw\|\le C_{a,m}\|w\|_{-m}.
                                                                    \tag{4}
$$
第一式是[径向热缩放 (5)](../copy/frame.md#较小的盘)，从自伴算子作用真空延至实闭包只须模幂在该处收缩。第二式因[模的四分之一次幂不增阶 (3)](../cofinal/distribution.md#模的四分之一次幂在这里不增阶)给出
$\|J S_a w\|_{-m}\le C_m\|S_a w\|_{-m}\le C_{a,m}\|w\|_{-m}$，再用剩余的半段热隙即可。

每个开口删缝后的四份普通梯度均在上述实闭包内，无界普通项由[一端无界的局域性 (1)](../cofinal/band.md#一侧无界的普通互信息)同样成立。因此每一项、每一张有限表及 $G$ 均在该实空间的负阶闭包内。(4) 按连续性适用，并同原 $M$ 的负阶延拓相同。逐固定 $L$ 限制回去正是 $X_L$。对任一给定 $Y\in M'$，普通梯度及删缝梯度在 $Y\Omega$ 上的配对为 $\langle Jw,J'Y\rangle$。先逐项送缝宽时，左边由[共同补片的一阶响应 (2)](../cofinal/band.md#同一片的全部低带)得实际响应，右边由 (4) 可传极限。再用 (2)、(4) 相加即得 (3)。因此 (3) 不要求 $Y\Omega$ 具有任何正阶能量矩。

## 撤去模幂

设 $\Pi_\infty$ 为所有[能量 $d\ge3$ 的普通实标量](stationary.md)和它们的全部后裔的共形子空间之和的闭包投影。则
$$
   \boxed{\qquad
         \Pi_\infty X=0,\qquad \Pi_\infty G=0,\qquad
         |g(Y)|\le C\|(1-\Pi_\infty)J'Y\| .
          \qquad}                                                    \tag{5}
$$
第一式由 (3) 与[每个能带上的相消 (1)](jet.md#读数与结论)，第三式随之。对自伴 $Y$，最后一项还能换成 $C\|(1-\Pi_\infty)Y\Omega\|$，见[实空间的收缩](residue.md#沿伸缩参数回到原尺度)。

证明中间一式。设 $B=-\log\Delta_M/(2\pi)$。任一 $\epsilon>0$，按谱计算有
$$
                 e^{-\epsilon B^2}G=
                       e^{\pi B/2-\epsilon B^2}X                    \tag{6}
$$
于 $\mathcal H_{-m}$。确实在 $w$ 及 $Jw$ 两份普通向量上这是模幂定义，两个高斯乘子的 Fourier 核均快于任何指数衰减，故在 $\mathcal H_{-m}$ 有界。这里模酉的图范数至多 $C_m e^{C_m|t|}$，已由[模带乘子的证明](../cofinal/distribution.md#模的四分之一次幂在这里不增阶)给出。按 (4) 即能在 (6) 通过负阶极限。模酉在 $\mathcal H_{-m}$ 强连续，因在普通 Hilbert 向量上成立且紧时间段图范数一致有界。故 $\epsilon\downarrow0$ 时左边趋于 $G$。每个 $\epsilon$ 的右边均被 $\Pi_\infty$ 消去，因为各个共形子表示约化模群。该投影与 $D$ 也交换，传递极限即得所需结论。

于是任何 $\xi\in\mathcal H_m$ 都有
$$
           |\langle G,\xi\rangle|
                     \le C_m \|(1-\Pi_\infty)\xi\|_m .
$$
对一套固定的有号表，若每一项所用同一方向满足 $G_C$ 与 $\xi$ 的实际配对，即便 $\xi$ 涉及无限多只普通标量初级的全部后裔，也可在 $\Pi_\infty\xi=\xi$ 时直接消去。这里不对 $\xi$ 各子表示分开求和再逐层撤去同一无界模幂。

## 任意图向量的一侧上界

给出 (1) 的具体取值和一个后果。对任意 $m>6$，可取
$$
                         b=m/3-2>0
$$
由[两翼估计 (2)](../membrane/sector.md#结论)。对 $\|\xi\|_m\le1,\ \langle\Omega,\xi\rangle=0$，取实 $t$，$\eta_t=\Omega+t\xi$。以[同一实际试验 (2)](../selection/turn.md#一份共同的有号试验)的记号，
$$
            \mathcal M(\eta_t)=\inf_N
                    \frac{\overline{F_N[\eta_t]}}{\|\eta_t\|^2} .
$$
这里 $F_N$ 的每项是真实普通互信息或条件信息，归一态读出后乘回向量范数平方，先在同一相位旋转整张表再平均。该值可取 $-\infty$。在 $|t|\le1/2$ 有
$$
 \boxed{\quad
       \mathcal M(\eta_t)\le 2m(P)+2t\operatorname{Re}\langle G,\xi\rangle
                        +C_m |t|^{\,2-3/(m-3)} .
       \quad}                                                       \tag{7}
$$
这里 $m(P)$ 是不动场 $P$ 的势，$m$ 是图阶。特别 $\xi$ 在 (5) 的子空间中时，右侧一次项为零。无需对 $\xi$ 作相对盘边的位置假设。

先在固定的始表上验证，未归一的信息有
$$
           F_0[\eta_t]=F_0[\Omega]
                +2t\operatorname{Re}\langle G_{F_0},\xi\rangle
                             +O_m(t^2\log(e/|t|)).                  \tag{8}
$$
公式先对每个起点使用，暂不写平均。每项条件信息在 $\xi$ 上有一致上盖，由[图能量上界 (2)](../selection/energy.md#结论)。对正距普通信息也有此界。确实联合测试位于一只固定小盘的对易子内，在两端空隙内取盘即可，包括一端无界的情况。以同一份物理平移、伸缩和[盘反演](../fixed/inversion.md#结论)将该对易子搬到单位盘，增大固定倍数作外包。这个搬动在 $\mathcal H_m$ 上有界，因单位反演保持 $D$，其它运动如本页首节。故 $\xi$ 在联合测试上的相对真空相对熵有共同上盖。再用[真空正离的乘积上盖 (5)](../cofinal/first.md#正离物理片给出统一产品上盖)，任一有限读数上的真空联合态满足 $p\le K a\otimes b$，任一态的互信息至多为其相对 $p$ 的相对熵加 $\log K$，由矩阵对数单调及乘积参照式即得。乘回范数平方后得所需的一致上盖。

现在对每一份实际有限仪器应用[两相干支路式 (3)](../selection/channel.md#两份相干支路的一阶式)，方向为 $\xi/\|\xi\|$，参数为 $t\|\xi\|$。若 $\xi=0$ 直接成立。余项至多 $C t^2\log(e/|t|)$，包含对数中的 $\|\xi\|$。二次项用刚给出的上盖，条件项对给定槽的检测误差另按[统一精度 (2)](../cofinal/uniform.md#目标与一个直接后果)处理。送检测级时，条件项按[真实负阶极限](../cofinal/distribution.md)及统一精度恢复。普通项可同时在 $\eta_t$ 和真空上逼近，真空梯度按[一阶向量](../cofinal/score.md)收敛。故得 (8)。

再看每一档的任一份正离开口 $Q$，角长 $h$。由[能量图上的真实二次型 (6)](../selection/energy.md#同一真实二次型)，记
$$
                  L_Q[\psi]=Q[\psi]+R_{DA}(\psi)+R_{DB}(\psi)
                                       -R_D(\psi)-R_{DAB}(\psi)
$$
其中下标 $D$ 此处为给定片，$A,B$ 为左右端，$R$ 为相对真空的相对熵乘回范数平方。取以基管中点盘为中心的两只同心盘 $M_-,M_+$，半径差 $C h$，夹住全部四片。对 $\psi\in\mathcal H_m$，
$$
       |L_Q[\psi]-Q[\psi]|
           \le R_{M_+}(\psi)-R_{M_-}(\psi)
           \le (K_{M_+}-K_{M_-})[\psi]
           =: P_h[\psi] .
$$
第一步只用包含单调性。第二步用[对易子相对熵恒等式 (5)](../selection/first.md#在一份正形式中扣去四个模对数)在两只圆盘上相减。两侧相对熵有限由上述盘及反演后的盘上盖。两份盘模对数 $K$ 均有绝对一阶矩，因为在[实际盘模公式](../fixed/group.md#全部物理荷上的盘模量)中是一次移带的生成元。具体在半径 $r$、同心坐标中为 $\pi(rH-C_{\rm time}/r)$，其中 $C_{\rm time}$ 为反演后的时间能量。故 $P_h[\xi]\le C h$，且 $P_h[\eta_t]=t^2 P_h[\xi]$。

由 $Q[\xi]\ge0$ 得 $L_Q[\xi]\ge-P_h[\xi]$。因此
$$
               Q[\eta_t]\ge Q[\Omega]
                   +2t\operatorname{Re}\langle G_Q,\xi\rangle
                                                 -C t^2 h.          \tag{9}
$$
只取这一侧的原因是整表中每一档的两项都带负号。即使 $Q[\xi]$ 的直接上盖含有 $h$ 的负幂，该项也可全部舍弃。

合并 (8)、(9)，再作共同转角平均。各项可测，例如先对有限仪器用酉的强连续性，再按每项的联合恢复取极限。真空截断误差用[实际有号表 (3)](../selection/turn.md#一份共同的有号试验)。对 $0<|t|\le1/2$ 有
$$
 \begin{aligned}
  \overline{F_N[\eta_t]}
     &\le 2m(P)+2t\operatorname{Re}\langle G,\xi\rangle\\
     &\quad+C_m\left[
        (1+N)2^{-N}+ |t|(1+N)^{-b}
                          + t^2\big(N+\log(e/|t|)\big)\right].
 \end{aligned}
$$
取 $N=\lceil |t|^{-1/(1+b)}\rceil$，再除以 $1+t^2\|\xi\|^2$，即得 (7)。当 $t=0$ 直接用真空极限。给定任意 $0<\epsilon<1$，只须取充分高的固定图阶便得余项 $O_\epsilon(|t|^{2-\epsilon})$。

本页的势上界仍在一份不动场自己的网内。将实际两场的变化表示成共同状态方向或另外控制跨场误差，仍是独立问题。
