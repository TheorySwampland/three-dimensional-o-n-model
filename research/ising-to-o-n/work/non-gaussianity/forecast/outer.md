# 在回归尺度用普通桥分开两段根谱

**研究推导，待复核。** 接[加倍实验](detect.md#结论)。三维最近邻零场球面，固定有限整数 $N\ge3$，在偶周期磁化率端点先取同温的周期热力学极限，假设 W。沿 $1<\rho<3/2$ 的可积二荷纪录，采用该文的 $D,\gamma_j,\nu_R\to\nu,G,S,d$。先在原固定盒取 $D$ 和 $\nu$。允许端点实验的盒为它的任一固定二进放大，磁窗取该盒的严格正光滑函数。次数幂始终用原盒的 $D$。记
$$
        m=\lfloor cD^{-2/3}\rfloor,\qquad
        V_R(f,c)=\|\Lambda^f_{m;m}-\Lambda^f_{m;0}\|_{\rm TV}.
$$

## 结论

假设以下两种条件中的任意一种。

* 内端有[三壳检验](contact.md#结论)允许的半径列。
* 外端有任意低的归一亏损，即存在越来越大的固定倍数盒 $Q_{2^k}$ 使
  $$
         \lim_{k}\limsup_R\frac{\Delta_{2^k R}}{D}=0,               \tag{1}
  $$
  其中 $\Delta$ 是常数盒窗在自身磁方差下的四阶亏损，$k$ 只取选定的列。

则下列两式成立。
$$
  \boxed{\begin{aligned}
        \nu([0,\infty))>0
          &\ \Longrightarrow\quad
               \exists f,c>0:\quad\limsup_R V_R(f,c)>0 ,\\
        \nu(\{0\})>0
          &\ \Longrightarrow\quad
               \exists f:\quad
                   \limsup_{c\to\infty}\limsup_R V_R(f,c)=1 .
  \end{aligned}}                                                    \tag{2}
$$
首行包括原子和非原子质量。次行的 $f$ 也固定，次数因子 $c$ 后送无穷，每次先按该固定 $c$ 取格距极限。两行都只用端点一次和，因[总变差公式 (3)](shuffle.md#结论)对每个 $c$ 适用。

在[回归纪录的四阶漂移](drift.md#结论)上，只要取到的是可积纪录，这两种条件至少有一种成立。实际可在该处 $p>3/2$ 时选 $3/2<\ell<p$。$\lambda>0$ 用该文 (2) 及其证明中的小球列。若 $\lambda=0$，沿外端回归 $k\to\infty$，$\Delta_{2^kR}/\Delta_R$ 的极限与 $\bar g_{2^kR}/\bar g_R$ 的极限可比，因为该文的漂移比在回归处有固定上下界。后者为 $2^{(\beta-3+o(1))k}$ 级，由[两端增长](../onset/recurrent.md#读两端增长)及回归处盒和与轴值比较。$\beta\le2$，故有 (1)。

特别地，若在此种回归上所有固定窗的旧表都与加倍后渐近相同，必有 $\max\gamma_j\gg D^{2/3}$。若只能排除次行的渐近完全分离，也必有
$\liminf_R(\max_j\gamma_j)/D^{2/3}>0$
（对回归上任一进一步子列都排除时）。这里 $\gg$ 表比值趋于无穷。两项均仍未达到 $\sqrt D$。

## 不发生完全分离时的有界位移

用[可选窗的对角变换](detect.md#改用一枚固定正盒窗)及 $\widetilde w_y,\widetilde v$ 的记号。对每个固定放大盒，各项比较都适用。事实上[固定倍率的磁单位和亏损](fourier.md#结论)仅差固定正因子。同样适用于可积纪录在固定倍率下的核界，因为只用原磁核，超过原尺度处取径向比较，原尺度以内仍按原先的可积幂。于是可保持次数单位 $D$。相应地，在[压力](detect.md#看不见位移时的压力)中也统一使用原磁列，放大盒的连续核与原盒在共同支撑上一致。

设 (2) 次行的结论不成立。对每个固定严格正光滑 $f$，有 $c_f>0,\ C_f<\infty$，使每个固定 $c\ge c_f$ 均满足
$$
         \limsup_R D^{-1/3}
           \|\widetilde w_{2c D^{-2/3}}
                   -\widetilde w_{c D^{-2/3}}\|_2\le C_f/\sqrt c .
$$
由总变差公式即得，因为 $\Phi$ 严格递增，且这一段的距离上极限一致小于一。次数的取整按[单腿导数 (5)](profile.md#主模的径向因子)撤去，每次只要求固定 $c$。从 $c$ 逐次减半到 $[c_f,2c_f]$，再以该导数界回到零，故
$$
         \sup_{c\ge c_f}\limsup_R D^{-1/3}
             \|\widetilde w_{cD^{-2/3}}-\widetilde v\|_2<\infty .
                                                                    \tag{3}
$$
这里先对固定 $c$ 作有限次比较，取上极限以后再用几何级数，未要求各门槛对 $c$ 同时生效。

仍记
$$
     F_R(u,f)=\big[s K(f,f)-\log\mathbb E e^{\sqrt{2s}Y_f^1}\big]
                           /(s^2D),\qquad s=uD^{-2/3}.
$$
由[一阶导数 (4)](detect.md#看不见位移时的压力)，若 $G(g,f)=0$ 则
$$
                  \limsup_R |\partial_g F_R(u,f)|=O_{f,g}(1/u)
                                  \quad(u\to\infty).                \tag{4}
$$
确实在该处取 $y=sK(f,f)$，(3) 的常数允许依赖 $f$，而 $K(f,f)\to G(f,f)>0$。沿等方差光滑路径，对每个固定 $u$ 先将 $\limsup_R$ 移入导数绝对值积分。再送 $u\to\infty$，按 (4) 用支配收敛。两次均由该文的统一 Lipschitz 界支配。于是等方差窗的压力差在这一顺序下趋零。

若 (2) 首行的结论不成立，则按[看不见位移的压力](detect.md#看不见位移时的压力)，对任一固定 $u>0$ 就有等方差窗的压力差趋零。本节以后将这两种结论分别按固定 $u$ 或再送 $u\to\infty$ 的顺序使用。

## 内端或外端

选原盒常数正窗 $f_*$，$G(f_*,f_*)=1$。按[逐根比较](detect.md#四阶费用没有逃逸的情形)沿进一步子列取得其根质量极限 $\widetilde\nu$。因常数窗及原主特征窗逐项可比，$\nu([0,\infty))>0$ 时 $\widetilde\nu([0,\infty))>0$，$\nu(\{0\})>0$ 时 $\widetilde\nu(\{0\})>0$。后一条具体用逐序 $c_1\gamma_j\le\gamma_j(f_*)\le C_1\gamma_j$，在阈值 $\delta D^{2/3}$ 以下求和，再让连续点 $\delta\downarrow0$。

因此若相应实验没有达到 (2) 所说的距离，则对每一固定非负光滑窗 $f$，按上一节的相应顺序有
$$
    F_R(u,f)\longrightarrow H(G(f,f)),\qquad
    H(a)=
      \begin{cases}
        \displaystyle\int a^2\psi(u a x)\,d\widetilde\nu(x)
                       &\text{首行，固定 }u>0,\\
        a^2\widetilde\nu(\{0\})/2
                       &\text{次行，再送 }u\to\infty .
      \end{cases}                                                   \tag{5}
$$
这里 $\psi(x)=(x-\log(1+x))/x^2$，$\psi(0)=1/2,\ \psi(\infty)=0$。次行的收敛指对差的绝对值先取 $\limsup_R$ 再送 $u\to\infty$，根积分用有界收敛。两种 $H$ 都有 $H'(1)>0,\ H''(1)\ge0$。

为在大盒中与 $f_*$ 比较，说明如何撤去支撑边带。若两枚有界非负密度仅在体积 $\delta$ 的规则边带上不同，以大盒的常数窗 $a$ 作共同上界，单腿误差 $g$ 取绝对值。由 Cauchy 和逐项正性，
$$
      S_R(g,f;f,f)^2\le S_R(g,g;f,f)d_R(f)
                         \le S_R(g,a;a,a)d_R(f).
$$
这里 $0\le f,g\le a$，各四阶量尚未除 $D$。按[真实格点估计](fourier.md#结论)，最右边为 $O((\delta+1/R) D^2)$。故 $F_R$ 在边带改动的误差至多 $C\sqrt{\delta+1/R}$，用一阶导数即可。磁方差连续性由有界行和得到。这样 (5) 可跨任意固定倍数的盒使用。

若有内端条件，以[任意剂量的二次差商 (5)](detect.md#任意剂量的二次差商)于 $f+z g_r$，按 (5) 的极限顺序传递每一份固定步长的对称差商。右边与 $u$ 无关。然后送步长趋零并送 $r\downarrow0$，即由[光滑窗与近场小丘](detect.md#有近场消失时的部分根质量)得到 $2H'(1)\le0$，矛盾。

若有外端条件，用 $0\le F_R(u,f)\le d_R(f)/(2D)$，这是逐根的 $\psi\le1/2$。在每个外盒选极限磁方差为一的常数窗，(5) 给
$$
                  0<H(1)\le
                \tfrac12\limsup_R\Delta_{2^kR}/D .
$$
送外端趋无穷也矛盾。这就证明了 (2)。
