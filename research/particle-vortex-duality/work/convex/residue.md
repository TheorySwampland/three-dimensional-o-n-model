# 大正质量下 Maxwell 留数的首项

**研究推导，待复核。** 使用[固定质量的 Coulomb 响应](../current/coulomb.md)、[孔相位积分](phase.md)及[三维迹界](trace.md)的 GG 处方。$Y$ 为动能归一磁通，$t$ 为共同中心上的物理质量平方增量。$e,\kappa,d$ 固定，每个 $t$ 先取周期热力学聚点，再去格距。单侧真空的横向磁通协方差乘子记为 $f_{t\pm}(|k|^2)$，质量谱为 $\rho_{t\pm}$，零质量原子为 $w_{t\pm}$。

## 结论

对两个单侧真空均有
$$
 \boxed{\quad
        1-w_{t\pm}=\frac{e^2}{24\pi\sqrt t}
                            +o(e^2/\sqrt t),\qquad t\to+\infty .
       \quad}                                                       \tag{1}
$$
下界来自[有质量尺度的谱重](../gauge/screening.md#单流谱的移动尺度)。下面证明相反方向的上界。它排除了在 $M/\sqrt t\to0$ 时仍有同阶的正质量谱漏到零点。更精确地，
$$
 \begin{aligned}
     \frac{\sqrt t}{e^2}\rho_{t\pm}\big(\{M>0:M/\sqrt t\in dz\}\big)
       &\ \Longrightarrow\ \frac{(1-4/z^2)_+}{8\pi z^2}\,dz ,
                             \qquad z\in[0,\infty],\\
   \sup_{s\ge0}\left|
       \frac{\sqrt t}{e^2}\big(1-f_{t\pm}(ts)\big)
                     -\frac{\Pi_1(s)}s\right|&\ \longrightarrow\ 0 ,
 \end{aligned}                                                      \tag{2}
$$
其中 $f_{t\pm}(0)=w_{t\pm}$，$\Pi_1(s)=(2\pi)^{-1}\int_0^1(\sqrt{1+u(1-u)s}-1)\,du$，在零点用商的连续延拓。特别对 $0<c\le2$，$\rho_{t\pm}((0,c\sqrt t])=o(e^2/\sqrt t)$。这没有在有限 $t$ 排除低于 $2\sqrt t$ 的正质量谱。

## 局部平面波给出的上界

用[零频与小正频的比较](twist.md#线性相位和结论)，$g=e\sqrt a$，$a=d5^{-h}$，$m=\sqrt{2B}\,g$，$t_h=2Be^2/a$，$r=a/L$，$V=r^{-3}$。先给定任意充分大的紧段 $B\in[B_*,5B_*]$，共用相同辅助锐窗，允许 $B_*$ 在后续极限中增大。固定一轴 $j$ 和实光滑紧支 $\zeta$，使
$$
      k_0(x)=e_j\times\nabla\zeta(x),\qquad
      c_\zeta=\|k_0\|_2^2>0 .
$$
取 $\lambda_0(x)=r^{-1}\zeta(rx)$，$\chi_0=D\lambda_0$，$F_x=f(rx)$，$f$ 紧支光滑，在 $\zeta$ 支撑的固定邻域为 $x_j$。记 $u$ 为压平后的梯度。用 $k(w)=\mathbb E K_\alpha(\bar w,w)$ 表扣除纯角项的固定相位二阶型的平均。

固定 $0<\eta<c_0$，取 $p=\eta m$。以 $\overline{\lim}$ 表按每层体积、细层 $N$、长度 $L$ 依次取上极限。则
$$
     \overline{\lim}\frac{k(\chi_0 e^{ipx_j})}{mV}
           \le c_\zeta\Pi_1(\eta^2)+C/B+o_{B_*}(1)
                   \qquad(h\to\infty).                             \tag{3}
$$
常数与 $B_*,\eta$ 无关，余项可在固定 $\eta$ 后取。为此，在[局部化 (2)](twist.md#线性相位和结论)中取 $D_\star=n_0=d/a$ 和一份固定非零 $\psi$。误差除以 $mV$ 后至多 $C((mn_0)^{-2}+(mn_0)^{-4})=o_{B_*}(1)$。在每个平移盒中用常向量 $b=\chi_0(z)$ 及最近周期频率，代价在前述三次极限中消失。使用[真实响应的试探上界 (1)](trial.md#局部平面波)及[自由响应极限 (5)](wave.md#质量尺度的精确极限)。主项除以 $N_\psi m V$ 再求和，利用
$$
       \frac1V\sum_z|\chi_0(z)-\chi_0(z,j)e_j|^2
                  \longrightarrow c_\zeta .
$$
单盒的 $C g^2 n_0^3/m$ 余项乘 $|b|^2$，因 $N_\psi\asymp n_0^3$ 且 $V^{-1}\sum_z|\chi_0(z)|^2\le C$，总误差除以 $mV$ 后至多 $Cg^2/m^2=C/(2B)$，即得 (3)。

代回[正频比较 (1)](twist.md#线性相位和结论)，因 $r^3V=1$，得到
$$
 \overline{\lim}\frac{m}{g^2}\,g^2r\,
   \mathbb E\big[K_\alpha(Fu,Fu)-K_\alpha(u,F^2u)\big]
       \le c_\zeta\frac{\Pi_1(\eta^2)}{\eta^2}
             + C\eta^2+\frac{C}{B\eta^2}+o_{B_*}(1).
                                                                    \tag{4}
$$
这个上界只使用期望，不把固定相位的单个二次差换成绝对值。

## 用局部观测得到同一上界

也可以把上述局部平面波测试换成[低频观测给出的响应上界 (1)–(2)](../gauge/defect.md#结论)。这一路不使用自由试探解。固定 $\eta$ 和 $A>1$，在[局部化 (2)](twist.md#线性相位和结论)取 $D_\star=A/m$。除以 $mV$ 后，局部化误差至多 $C_\psi(A^{-2}+A^{-4})$。局部角方向为 $\psi((x-z)/D_\star)e^{i\eta m x_j}\chi_0(z)$。按所引 (1) 先用固定光滑表 $\psi(\cdot/A)e^{i\eta(\cdot)_j}b$，实向量 $b$ 的有限维有界组合上界一致，且 $N_\psi/D_\star^3\to\|\psi\|_2^2$。对全部中心求和、除以 $N_\psi m V$，三个分量的混合配对可直接用 $V^{-1}\sum_z\chi_0(z)\chi_0(z)^{\mathsf T}$ 的 Riemann 极限。

按上节三次极限后，依次取 $h\to\infty$、$B_*\to\infty$、$A\to\infty$ 的上极限。固定 $A$ 的 $C_{A,\eta}/B$ 已消失，故由所引 (2) 得 $k(\chi_0 e^{ipx_j})/(mV)$ 的相应上极限至多 $c_\zeta\Pi_1(\eta^2)$。在这里 $p=\eta m$，由 (1) 传到 (2) 的仅为确定的 Fourier 积分，取投影后同样对有界向量一致。由此也得到 (4) 经上述极限后的结论，保留 $C\eta^2$。下文若采用这一路，先固定 $A$ 进行长波估计，选取同样的紧段与高度，待 $B_*\to\infty$ 后再送 $A\to\infty$。

## 传给同一质量的长波下界

说明[有限层分部积分](../current/patch.md#两次分部积分)在此测试下的换算。使用
$$
       w^0=\sqrt r F\chi_0,\qquad
       w=\sqrt r F u,\qquad v^0=Dw^0 .
$$
两份梯度都闭，故 $Dw,Dw^0$ 中只读 $F$ 的一次差，按[压平误差](../current/mask.md#逐点和全空间误差)仍有
$$
    \mathbb E\|Dw-v^0\|_2^2=o_{\rm pow}(1),\qquad
    \sup_x\mathbb E|(Dw)_x|^q\le C_q r^{3q/2}
$$
对每个固定 $q$ 成立。未压平表满足 $\|v^0\|_2^2=c_\zeta+O(r)$，$\|\nabla v^0\|_2=O(r)$，因为 $\operatorname{curl}(f\nabla\zeta)=k_0$。因而[纯角核的归一化](../current/heavy.md#纯角能量的长波归一)及[帐篷模板的连续换算](../current/coulomb.md#先给定质量再送长度)均保持，得到的连续窗是 $L^{-3/2}k_0(\cdot/L)$，误差 $O(r)$。

$u$ 在冻结团分别来自常量，故[相位积分的二次差 (13)](phase.md#共同相位积分后的-ward-等式)适用。相位协方差一项仍为 $o_{\rm pow}(1)$，因为[相位求和](../current/patch.md#角二次型中的抵消)只用 $F$ 的一阶差、支撑和 $u$ 的矩。按[三维迹证明的末步](trace.md#从格步到连续质量)，其余压平和角乘子代价也为 $o_{\rm pow}(1)$，折叠纯角尾至多 $O(g^4)$。用 $O=(X_h,v^0)$ 和方向 $gw$，分部积分的分子趋于 $c_\zeta^2$，误差为 $O(r)+o_{\rm pow}(1)$。分母的上界中，除纯角项 $c_\zeta+O(r)$ 及以上误差外，正是 (4) 左边没有乘 $m/g^2$ 的量。

取任一 $t>t_h$，在 $t_h$ 用实现这些有限环面估计的一份周期连续聚点。按[有序比较和长波谱公式](../current/coulomb.md#先给定质量再送长度)，先在两质量之间取一个压强可微点，$t-$ 真空在同一连续窗上的二阶矩不小于该聚点的值。对 $t-$ 送 $L\to\infty$ 得 $w_{t-}c_\zeta$，此时 $O(r)$ 消失。用上节的分母界和 $1-c_\zeta/(c_\zeta+x)\le x/c_\zeta$ 对 $x\ge0$，得到
$$
       \frac{m}{g^2}(1-w_{t-})
          \le \frac{\Pi_1(\eta^2)}{\eta^2}
              + C_\zeta\eta^2
              + \frac{C_\zeta}{B\eta^2}+o_{B_*}(1) .                \tag{5}
$$
这里 $C_\zeta$ 为常数，$c_\zeta$ 已吸收入内。由 $g^2/m=e^2/\sqrt{t_h}$，这正是按参考质量定标的亏损。

## 任意趋大的物理质量

固定 $0<\varepsilon<1$。对给定大 $t$，取最大高度 $h$ 满足
$$
           B=\frac{(1-\varepsilon)t\,a_h}{2e^2}\ge B_* .
$$
于是 $B\in[B_*,5B_*]$，$t_h=(1-\varepsilon)t$，$h\to\infty$。这里定紧段再取高度，避免在相邻两个 $t_h$ 之间丢失质量比的常数。用 (5)，先送 $t\to\infty$，再送 $B_*\to\infty$，得
$$
       \limsup_{t\to\infty}
               \frac{\sqrt t}{e^2}(1-w_{t-})
          \le \frac{1}{\sqrt{1-\varepsilon}}
                 \left(\frac{\Pi_1(\eta^2)}{\eta^2}
                              +C_\zeta\eta^2\right).
$$
最后依次令 $\eta,\varepsilon\downarrow0$。$\Pi_1(\eta^2)/\eta^2\to1/(24\pi)$，而[有质量谱下界 (6)](../gauge/screening.md#单流谱的移动尺度)给 $t+$ 的下极限至少是同一数。由 $w_{t-}\le w_{t+}$ 得 (1)。

## 所有动量的一致式

由[有质量谱的加权极限 (5)](../gauge/screening.md#单流谱的移动尺度)，(2) 第一式的测度在离零处已有同一弱极限，极限总质量为 $1/(24\pi)$。由[谱归一](../gauge/spectrum.md#受控参考质量以上的归一化)及 (1)，总质量也收敛到此数，故在整个紧化区间弱收敛。第二式中被比较的函数在 $s>0$ 已逐点收敛，(1) 补上零点，正无穷处由总谱归一皆取零。它们均关于 $s$ 不增，极限在紧化区间连续，按有限分点夹逼即得一致收敛。

进而对任意周期连续聚点 $\mathbb P_t$，即使它本身没有质量谱表示，也有
$$
 \sup_{\|h\|_2\le1}
 \left|
   \frac{\sqrt t}{e^2}\big(\|P_T h\|_2^2-\mathbb E_{\mathbb P_t}Y(h)^2\big)
    -\int\frac{\Pi_1(|k|^2/t)}{|k|^2/t}
              |\widehat{P_T h}(k)|^2\,\frac{d^3k}{(2\pi)^3}
 \right|\ \longrightarrow\ 0 .
$$
确实所有周期二阶型都在[两份单侧真空之间](../gauge/unique.md#两份单侧律与折点)，而两端都有相同的一致误差界。这是动能归一的磁通公式，读单位磁通 $J$ 时二阶型整体乘 $(e/(2\pi))^2$。
