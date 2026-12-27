# 在两张真面之间消去磁创新

**研究推导，待复核。** 三维最近邻零场球面，固定有限整数 $N\ge3$，偶周期磁化率端点，先取原温度周期热力学极限。假设 W 及[磁链](../tensor/apply.md#结论)的共同子列。下面的转移只用极限磁核 $G$ 为正 Yukawa 混合、磁窗高斯极限和[真平面条件律](../positive/mirror.md#有序平面之间的增量)。允许连续质量谱。目的在于处理一份**有号**的插入，只在隔一段空带以后要求它有矩。

## 命题

沿第一坐标取两整面 $0,s$，$s>0$ 固定，格点位置取整。分别记给定真面的条件期望为 $\Pi_0,\Pi_s$，$\theta$ 关于零面反射。$f$ 为开带 $(0,s)$ 内实向量值光滑紧支窗，记
$$
 \begin{gathered}
    U_R(f)=R^{-3}\sum_i f(i/R)\cdot\sqrt{2/g_R}\,s_i,\qquad
    m_R(f)=\Pi_0 U_R(f),\\
    V(f,g)=G(f,g),\qquad B(f,g)=G(f,\theta g),\qquad C=V-B,\\
    E_{f,R}(z)=\exp\{zU_R(f)-z^2 V(f,f)/2\},\qquad
    M_{f,R}(z)=\exp\{zm_R(f)-z^2 B(f,f)/2\}.
 \end{gathered}
$$
各轴用同一核，轴间正交。$Y_R$ 为第二面 $s$ 可测的实量，$\sup_R\|Y_R\|_2<\infty$。对任一 $f$ 及实多项式 $p$，令
$$
                W_R(f,p)=\Pi_0\!\left[Y_R\,p(U_R(f))\right].
$$
假设下式按 $z,w$ 的每个固定系数成立，即在两因子中只读相应的多项式。$k\ge0$ 为常数。
$$
      \mathbb E\{\Pi_0[Y_R E_{f,R}(z)]\ \Pi_0[Y_R E_{g,R}(w)]\}
                       \ \longrightarrow\ k\exp\{zw B(f,g)\}.         \tag{1}
$$
则对每个 $z\in\mathbb C$ 有
$$
 \boxed{\quad
   \big\|\Pi_0[Y_R E_{f,R}(z)]/M_{f,R}(z)-\Pi_0 Y_R\big\|_1\to0 .
              \quad}                                                \tag{2}
$$
若 $\Pi_0 Y_R$ 在某个 $L^{2+\epsilon}$ 中有界，则每个固定多项式还有
$$
 \boxed{\quad
       W_R(f,p)-
       (\Pi_0 Y_R)\int p(m_R(f)+u)\,d\mathcal N(0,C(f,f))(u)
                              \longrightarrow0\quad\text{于 }L^2 .
              \quad}                                                \tag{3}
$$
并且沿任一联合极限 $(Y^0,m)$ 的律，
$$
                  \mathbb E[(Y^0)^2\mid m]=k ,
        \qquad Y^0=\lim \Pi_0 Y_R,\quad m(f)=\lim m_R(f).             \tag{4}
$$
这里和下文的联合极限按分布，允许任意预定的可数多个 $f$。线性组合后也允许在 (3) 中用多个磁窗的多项式。若有多份 $Y_R$，(1) 对它们的线性组合都成立，(4) 也给相应的交叉式。

## 两端预测的联合逼近

将窗写成时间 $u$ 与横向两坐标，用帽表示只作横向 Fourier 变换。取 $G$ 的 Yukawa 谱 $d\sigma(a)$，把不依赖 $u$ 的常数收入谱，记
$$
 \begin{gathered}
      \omega=\sqrt{|p|^2+a^2},\qquad
      d\ell(p,a)=\frac{d^2p}{(2\pi)^2}\frac{d\sigma(a)}{2\omega},\\
      A f=\int_0^s e^{-u\omega}\widehat f(u,p)\,du,\qquad
      J f=\int_0^s e^{-(s-u)\omega}\widehat f(u,p)\,du .
 \end{gathered}
$$
用 $L^2(d\ell)$ 上对应于实窗的实 Hilbert 空间 $\mathcal H$，各色取直和。于是 $B(f,g)=\langle A f,A g\rangle$。并且 $J f-e^{-s\omega}A f$ 是在第二面反向预测 $U_R(f)-m_R(f)$ 的极限向量。

对任意 $v\in\mathcal H$ 可取实窗 $f_n$，使得
$$
          A f_n\longrightarrow v,\qquad
                 J f_n-e^{-s\omega}A f_n\longrightarrow0 .           \tag{5}
$$
事实上 $(A,J)$ 的值域稠密。取正交补，单轴用复化，若一对 $h_1,h_2$ 与全部窗给出的向量正交，则对几乎处处的 $p$，
$$
     \int_0^\infty
       \big(h_1(p,a)e^{-u\omega}
             +h_2(p,a)e^{-(s-u)\omega}\big)
                             \frac{d\sigma(a)}{2\omega}=0
                         \qquad(0<u<s).
$$
可先对可数稠密的时间测试取横向 Fourier 逆变换，再用内带上的解析性。每个内带与横向 Schwartz 测试配对绝对收敛，来自 Cauchy 和正时间核的有限性。因而等式在 $\Re u\in(0,s)$ 延拓。在 $u=s/2+\mathrm i t$ 上，这是两个有限复测度之和的 Fourier 变换，一个在正频率，另一个在负频率。$p\ne0$ 时两支不交，且 $a\mapsto\omega$ 单射，故两者均为零。横向零频率为零测集，得证。取目标 $(v,e^{-s\omega}v)$ 即得 (5)。不要求 $V(f_n,f_n)$ 有界。

## 实轴上的有号测试

以任意复零面测试 $Z_R$，$|Z_R|\le1$，构造
$$
   L_{f,R}(z)=
      \mathbb E\left[Z_R Y_R\,
          \exp\{z(U_R(f)-m_R(f))-z^2 C(f,f)/2\}\right].
$$
每个固定窗的指数在 $z$ 的紧集上有任意固定阶范数界。对 $U_R$ 可将各轴及系数正负分开，用[实窗指数矩](../../../../phase-diagram/work/targetclock/projection.md#格上估计)和固定盒磁单位的一致方差界，对 $m_R$ 再用 Jensen。因而 $L_{f,R}$ 局部一致有界，可在任一可数窗族同时取解析聚点 $L_f$。

对实数 $x$ 有
$$
         |L_f(x)|\le \sup_R\|Y_R\|_2
                \exp\!\left\{x^2\|J f-e^{-s\omega}A f\|^2/2\right\}.
                                                                    \tag{6}
$$
这里使用指数为正，先取绝对值去掉 $Z_R$，保留 $|Y_R|$。将 $U_R(f)-m_R(f)$ 从第二面作反向预测。确实，在零面 $m_R(f)=\Pi_0 U_R(\theta f)$。沿反向从 $s$ 到零面，带内读数 $U_R(f)$ 和对更远窗 $U_R(\theta f)$ 的预测增量，按[两时刻之间还留一窗](../positive/mirror.md#有序平面之间的增量)有给定 $s$ 面的高斯增量极限。由整层 Markov 性，差的条件均值为
$$
                n_R=\Pi_s U_R(f-\theta f) .
$$
其方差极限为 $D=\|J f-e^{-s\omega}A f\|^2$，差本身的方差极限为 $C(f,f)$。故
$$
   \Pi_s e^{x(U_R(f)-m_R(f))-x^2 C(f,f)/2}
              = e^{x n_R-x^2 D/2}+o_{L^2}(1).
$$
条件特征函数的结论可先传递到有界连续函数，再用上述指数矩截断。右端二范数趋于 $e^{x^2D/2}$。对 $|Y_R|$ 用 Cauchy 得 (6)。

## 只让第一面决定极限测试

对每个 $z=x+\mathrm i y$，展开 $E_{f,R}(z)$ 至固定次数 $d$，记乘 $Y_R$ 后在零面的条件期望为 $B_{f,R,d}(z)$。计算 $L_{f,R}$ 时可改用
$$
              \mathbb E[Z_R B_{f,R,d}(z)M_{f,R}(z)^{-1}]
$$
再令 $d\to\infty$。对固定 $f$，在紧集上误差一致趋零，因为 $Y_R$ 二范数有界，另外两份磁因子可用四阶范数的紧集 Cauchy 估计。无需对整份 $Y_R E_{f,R}(z)$ 假设一致二阶界。

由 (1)，先送格距再令 $d\to\infty$，有
$$
 \begin{aligned}
    \lim\|B_{f,R,d}(z)\|_2^2&=k e^{|z|^2 B(f,f)},\\
    \lim\langle B_{f,R,d}(z),B_{g,R,d}(z)\rangle
                            &=k e^{|z|^2 B(f,g)} .
 \end{aligned}
$$
内积取复共轭。由磁预测的联合高斯极限，$M_{f,R}(z)^{-1}$ 的二范数趋于
$\exp\{(3x^2-y^2)B(f,f)/2\}$，两份逆因子的交叉内积也只依赖两窗的 $B$ 表，连续。于是
$$
            |L_f(x+\mathrm i y)|
                      \le \sqrt k\,\exp\{2x^2\|A f\|^2\}.           \tag{7}
$$
并且若 $A f_n\to A f$，则 $L_{f_n}(z)\to L_f(z)$。将前面显示的乘积作差，用两项的二范数差和 Cauchy 即可。各次比较仅涉及两个固定窗，窗的全方差可在最后任意增大。

现取 (5) 的 $v=A f$。由 (6)，$L_f$ 在**整个实轴**上有界，(7) 在虚轴有界，且只以实部的平方控制整个平面。由[临界型的扇形论证](../positive/mirror.md#一对条件独立样本)，$L_f$ 为常数。具体可在第一象限 $\arg z\le\theta<\pi/2$ 乘 $\exp(\mathrm i\|A f\|^2\cot\theta\, z^2)$，两边界均有同一常数界，用阶数略高于二且低于 $\pi/\theta$ 的衰减因子截断，再令 $\theta\uparrow\pi/2$。其它象限转动或共轭处理。

每个固定 $z$ 可先用 (2) 左边差的共轭相位作 $Z_R$，再同时取上述可数族的聚点，$L_f(z)=L_f(0)$ 给出 (2)。也可以用任一固定 Taylor 系数差的符号，故 (2) 按系数亦成立。

## 回到平方

把 $M_{f,R}$ 乘回去。在 (2) 的系数中，这一步只要求依概率的误差趋零，因为固定阶磁预测紧。故
$$
     [z^j]\Pi_0[Y_R E_{f,R}(z)]
               -(\Pi_0Y_R)[z^j]M_{f,R}(z)\longrightarrow0
                    \quad\text{依概率}.
$$
前项二阶有界，若 $\Pi_0Y_R$ 有所述高阶界，则后项平方一致可积。将两项分别与 $\Pi_0Y_R$ 相乘取期望，前项的乘积也一致可积。由 (1) 取 $w=0$，得到
$$
            \mathbb E[(Y^0)^2[z^j]e^{z m(f)-z^2 B(f,f)/2}]
                    =k\mathbf1_{\{j=0\}} .
$$
用各个线性组合及磁高斯的指数矩得 (4)。由 (4) 和 (1) 两项二范数极限相同，平方皆收敛到 $k B(f,f)^j/j!$。交叉乘积依旧一致可积，故差在二阶趋零。再乘回 $e^{z^2V(f,f)/2}$ 即得 (3)。
