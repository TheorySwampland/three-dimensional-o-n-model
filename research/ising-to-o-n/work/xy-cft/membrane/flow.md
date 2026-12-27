# 模群和模共轭随平面形变的强导数

**研究推导，待复核。** 接[完整模对数的二次项](second.md)，在任一磁聚点的完整物理网上。记号同该文，内积第二槽线性。特别 $P=P_f^v,\ Q=P_f^q$，$f$ 为有界 Lipschitz 实函数。以下不用相应的单侧熵可微性。

## 两个酉

记 $V_h(\tau)=\Delta_{M(hf)}^{-i\tau/(2\pi)}$，$J_h$ 为同一代数及真空的模共轭，$V=V_0,\ J=J_0$。令
$$
       A=1-e^{-\tau},\qquad B=e^\tau-1,\qquad
       W_h(\tau)=V_h(\tau)V(-\tau),\qquad R_h=JJ_h .
$$
则在 $\operatorname{Dom}H$ 上有
$$
 \boxed{\quad
  \begin{aligned}
    W_h(\tau)&=1+ih(AP+BQ)
       -h^2\big(\tfrac12 A^2P^2+\tfrac12 B^2 Q^2
                                      + B P Q-A Q P\big)+o(h^2),\\
    R_h&=1-2ih(P-Q)-2h^2(P-Q)^2+o(h^2).
  \end{aligned}
       \quad}                                                       \tag{1}
$$
两式为形式矩阵元，$P Q$ 项用 $\langle P\eta,Q\xi\rangle$，其余乘积同理。余项上盖为 $C h^2N_1(\eta)N_1(\xi)$，对 $0<\rho<1$ 另有 $C_\rho |h|^{2+\rho}N_{1+\rho}(\eta)N_{1+\rho}(\xi)$，其中 $N_a(\xi)=\|(1+H)^a\xi\|$。更有向量强极限
$$
 \boxed{\qquad
      \frac{W_h(\tau)-1}{h}\xi\longrightarrow i(AP+BQ)\xi,\qquad
      \frac{R_h-1}{h}\xi\longrightarrow-2i(P-Q)\xi .
        \qquad}                                                     \tag{2}
$$
对 $\tau$ 的紧取值范围一致。未断言二次项在向量强拓扑下也存在。

## 图投影的第二个入口

先设 $h>0$、$0\le f\le C$，取[缩小剖面 (3)](second.md#因果影中多留一次幂)的 $g$。用[图投影 (7)–(9)](graphlog.md#两个正交投影的共同部分)，把第二槽以 $\mathcal J\xi=\overline{J\xi}$ 识别为原空间。记两槽嵌入为 $e_1,e_2$。则对任一标准代数 $N$，
$$
       G_s(N)=
         \begin{pmatrix}
          \dfrac{s}{s+\Delta_N}&
                  \dfrac{\sqrt{s\Delta_N}}{s+\Delta_N} J_N J\\
             J J_N\dfrac{\sqrt{s\Delta_N}}{s+\Delta_N}&
                          J\dfrac{1}{1+s\Delta_N}J
          \end{pmatrix}.
                                                                    \tag{3}
$$
右下角使用 $J_N\Delta_N J_N=\Delta_N^{-1}$。在这两槽上，以反酉 $(a,b)\mapsto(Jb,Ja)$ 共轭 (3) 得 $G_{1/s}(N)$，也可由交换 Tomita 图的两槽直接验证。

沿用 $D_s,D_s^\pm$，令 $E_s=D_s-D_s^+-D_s^-$。由[图投影余量 (9)](second.md#图投影余量)，对 $i=1,2$ 均有
$$
          \int\|E_s e_i\xi\|^2\frac{ds}{s}=o_\xi(h^2)
                                                                    \tag{4}
$$
和该文的两个上界。第二槽只须换 $s\mapsto1/s$ 并用 $JHJ=H$。由投影包含有精确的算子恒等式
$$
             D_s=D_s^++D_s^--D_s^+D_s^--D_s^-D_s^++E_s^2 .
                                                                    \tag{5}
$$
故即使乘任意模长一的权，最后一项在两槽间的积分仍有 (1) 余项的上界。两项 $D_s^\sigma$ 单独积分时可直接把 $g$ 换回 $f$。事实上同向光面包含给 $G_s(N_\sigma(h;f))-G_s(N_\sigma(h;g))\ge0$，两槽对角积分由[单光面公式 (4)](graphlog.md#共同的形式域)和 (3) 至多 $C h^3 H[\xi]$。交叉项用 Cauchy。两份乘积的主项中将 $P_g,Q_g$ 换成 $P,Q$，由 $f-g=O(h^2)$ 得到更小的误差。

## 模群

在第一槽中乘 $s^{-i\tau/(2\pi)}$，对 $ds/s$ 积分。$D_s$ 的变换在 $\tau\ne0$ 时为
$$
            \frac{\pi}{i\sinh(\tau/2)}
                               [V_h(\tau)-V(\tau)] .                \tag{6}
$$
这是标量公式
$$
    \int_0^\infty s^{-ia}
            \left(\frac{s}{s+x}-\frac{s}{s+1}\right)\frac{ds}{s}
             =\frac{\pi}{i\sinh(\pi a)}(x^{-ia}-1).
$$
可从 $-1<\operatorname{Re}(-ia)<0$ 的两份 Beta 积分取边值，差式在边上绝对可积。先在模对数有绝对一阶矩的共同域上按谱应用，其余由投影差积分的能量上盖传递。

(5) 两个乘积项的同一变换，依[带相位的交叉 (4)](second.md#两行乘积的精确极限)及其伴随，分别是
$$
 \begin{aligned}
    &-2\pi i h^2 e^{-\tau/2} P V(\tau) Q+o(h^2),\\
    &\phantom{-}2\pi i h^2 e^{\tau/2} Q V(\tau) P+o(h^2).
 \end{aligned}
$$
其中第二式取 $-\tau$ 再作伴随。两者在 (5) 均带负号。乘 $i\sinh(\tau/2)/\pi$，再右乘 $V(-\tau)$。因 $V(\tau)Q V(-\tau)=e^\tau Q$，$V(\tau)P V(-\tau)=e^{-\tau}P$，所得二次项为
$h^2(-B P Q+A Q P)$。其余两项由[单光面的模群 (3)](graphlog.md#共同的形式域)恰为
$$
             (e^{ih A P}-1)+(e^{ih B Q}-1).
$$
按单算子的谱作二阶展开，得到 (1) 首式。有关余项用
$|e^{iy}-1-iy+y^2/2|\le C_\rho |y|^{2+\rho}$，以及每个同向生成元由对应整平移控制。$V(-\tau)$ 在 $H$ 的每一阶图范数上局部一致有界。$\tau=0$ 直接成立。

## 模共轭

现在按 $ds/s$ 不加权地读 (5) 的第二行第一列。由 (3) 该块在 $D_s$ 上的积分为 $\pi(JJ_h-1)$，因为
$\int_0^\infty\sqrt{s x}(s+x)^{-1}ds/s=\pi$。在每个固定矩阵元上可先用 Cauchy 及同一正积分证明绝对可积。两份单光面经相同操作再除以 $\pi$，分别给 $e^{-2ihP}-1$ 和 $e^{2ihQ}-1$，用 $JU_\sigma(h)J=U_\sigma(-h)$ 即可。

还要算 (5) 两个乘积项的该块。记 $\sigma=\pm1$、$P_+=P_g$、$P_-=Q_g$。以
$T_D(l)=(e^{ilD}-1)/(il)$、$T_D(0)=D$，写 $c_\sigma=h(e^{\sigma r}-1)$、$d_\sigma=h(e^{\sigma r}+1)$。在两槽的现有识别中，$D_s^\sigma$ 对 $\alpha=\log s/(2\pi)$ 的 Fourier 反演核为
$$
 \frac{h e^{\sigma r/2}}{2\pi}
    \begin{pmatrix}V(r)&0\\0&V(r)\end{pmatrix}
    \begin{pmatrix}
       T_{P_\sigma}(\sigma c_\sigma)
                       & i\sigma T_{P_\sigma}(\sigma d_\sigma)\\
       -i\sigma T_{P_\sigma}(-\sigma d_\sigma)
                       & T_{P_\sigma}(-\sigma c_\sigma)
    \end{pmatrix}.
                                                                    \tag{7}
$$
第一列正是[图投影的两行 (9)](graphlog.md#交叉项的两行相消)。第二列用 $G_s(M)$ 的右下角为 $1-s/(s+\Delta_M)$，共轭酉在第二槽为 $U_\sigma(-h)$，给出 (7)。

取 $a=h e^r,\ b=h e^{-r}$。记 $D_s^+D_s^-$ 在第二行第一列的积分矩阵元除以 $h^2$ 为 $F_{21}$。由 (7)，
$$
 \begin{aligned}
 F_{21}=-i\int_{\mathbb R}\big[&
     \langle T_{P_g}(a+h)\eta,T_{Q_g}(h-b)\xi\rangle\\
                &-\langle T_{P_g}(h-a)\eta,T_{Q_g}(h+b)\xi\rangle
                       \big]\,dr .
 \end{aligned}
$$
第一行第二列 $F_{12}$ 的两对实参数改为 $(a-h,-h-b)$ 和 $(-a-h,b-h)$，外因子仍为 $-i$。这两个积分同[前页 (5)–(6)](second.md#两行乘积的精确极限)只差有限个 $h$ 的符号。在 $r>0$ 的半轴上仍得到第一槽的 $i\pi P_g$，在 $r<0$ 上仍得到第二槽的 $-i\pi Q_g$。所以
$$
           F_{21},F_{12}=-2\pi\langle P\eta,Q\xi\rangle+o(1)
$$
分别成立，且有 (1) 所述两种余项界除以 $h^2$。反序乘积的第二行第一列用 $F_{12}$ 的伴随。代入 (5) 并除以 $\pi$，交叉二次项就是 $2h^2(P Q+Q P)$。同两项单光面展开合并，得 (1) 次式。

## 换基准面和强收敛

对有号 $f$，取 $k=f+C\ge0$，记 $D=P_1^v-P_1^q$，$D_\tau=e^{-\tau}P_1^v-e^\tau P_1^q$。则
$$
 \begin{aligned}
      W_h(\tau;f)&=e^{-ihCD}W_h(\tau;k)e^{ihCD_\tau},\\
          R_h(f)&=e^{ihCD}R_h(k)e^{ihCD}.
 \end{aligned}
$$
这是把正向结果整体平移，第二式用 $J e^{isD}J=e^{-isD}$。第二行对称相乘，二次项仍为 (1) 次式。核对首行，设 $L=AP+BQ$。其待证二次系数为
$-L^2/2-(A+B)[P,Q]/2$，因为 $B-A=AB$。$L$ 在速度加 $C$ 时增加 $C(D-D_\tau)$。左右平移对反对称二次项的改变量为
$$
      \tfrac C2[D+D_\tau,L]
       =\tfrac C2(A+B)
             \big([P_1^v,Q]+[P,P_1^q]\big),
$$
恰抵消剖面加 $C$ 的变化。这些相乘式只要求在两只测试向量上展开外侧的平移。它们保持 $H$ 图范数；对 $\operatorname{Dom}H^{1+\rho}$，平移向量在 $H$ 图范数中有 $O(|h|^\rho)$ 的误差，扣一次项后在原范数有 $O(|h|^{1+\rho})$ 的误差。纯平移乘积的标量余项如前。因此各余项界仍成立。$h<0$ 再换 $f$ 的符号。

最后，对任一酉 $U$ 有 $\|(U-1)\xi\|^2=-2\Re\langle\xi,(U-1)\xi\rangle$。以 (1) 计算，$B-A=AB$ 使 $W_h$ 的差商范数平方趋于 $\|(AP+BQ)\xi\|^2$，$R_h$ 则趋于 $4\|(P-Q)\xi\|^2$。一次项给稠密测试上的弱极限，范数收敛遂给 (2)。在固定 $\tau$ 紧集内，弱配对及范数收敛一致，而目标向量的集合紧，故强收敛也一致。以上没有声称整个模群在算子范数拓扑可微。
