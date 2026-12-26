# 贴边时形状测量的分辨率与方向损失

**研究推导，待复核。** 取三维自由 XY 在 $\beta_\chi$ 的 [W](../normalization.md)，用[虚移等式](../atlas/pencil.md)、[形状交换子](../modular/shape.md)和[角形状的联合律](../atlas/spectrum.md)。不预设 $B$ 为算子。记
$$
        U(Y)=u(iY),\qquad V(Y)=Y U'(Y),\qquad c(Y)=C[U(Y)],
                \qquad Y>0 .
$$
$U,V$ 都是楔模共轭下的实向量。$\rho=e^{-\pi\lambda}\eta$ 为外楔交贴边联合律，$\eta$ 只取标准部分在一次空间上的质量。以下用 $Y$ 表高度，与光面坐标中的横向均值无关。

## 可以随高度改变的形状测量

令 $F_j$ 是有限多个实形状乘子。允许它们是光滑紧支测试的线性统计量 $\Phi_f$ 的光滑函数。记
$$
       \Gamma(F,G)=-\tfrac12[F,[G,C]],\qquad
       \Gamma(F)=\Gamma(F,F).
$$
对多项式先用乘积求导法则和[形状公式 (1)](../modular/shape.md#结论)，故 $\Gamma(F)\ge0$ 为有界形状乘子。光滑函数也可用，具体理由见下节。称下列条件的 $F_j$ 为一份测量，
$$
                    \sum_j F_j^2=1 .
$$
在一个谱点 $\sigma$，输出 $j$ 的概率为 $F_j(\sigma)^2$。允许个数及全部函数随 $Y$ 变化。固定 $K<\infty$，只要求
$$
                    \left\|\sum_j\Gamma(F_j)\right\|\le K Y.        \tag{1}
$$

给定任一 $L<\infty$，一致地对所有这些测量，有
$$
 \boxed{\quad
    \sup_{|r|\le L}\sum_j
       \left|\|F_jU(Ye^r)\|^2-\|F_jU(Y)\|^2\right|
                          \longrightarrow0 .
       \quad}                                                      \tag{2}
$$
它容许读取的尺度达到固定倍数的 $Y^{-1/2}$。还有强于总变差的导数结论，
$$
 \boxed{\qquad
     \sum_{j:\,F_j U(Y)\ne0}
       \frac{\langle F_j U(Y),F_j V(Y)\rangle^2}{\|F_j U(Y)\|^2}
                     \longrightarrow0 .
          \qquad}                                                  \tag{3}
$$
这里是先固定测量再取向量的对数高度导数，测量本身不求导。左侧等于所得未归一输出质量的 Fisher 信息的四分之一，零质量处只计零。它也等于在每个读数上用一个任意实数乘 $U(Y)$ 预测 $V(Y)$ 所能解释的总平方范数。

另一方面，[角形状联合律 (3)](../atlas/spectrum.md#结论)同时给出
$$
            \lim_{Y\to\infty}\|V(Y)\|^2
                              =\int \lambda^2\,d\rho(\sigma,\lambda).
                                                                    \tag{4}
$$
于是对每份 (1) 的测量，有一致的极限
$$
     \lim_{Y\to\infty}\inf_{r_j\in\mathbb R}
          \sum_j\|F_j(V(Y)-r_j U(Y))\|^2
                    =\int \lambda^2\,d\rho .                       \tag{5}
$$
若有一个固定 $K$ 和一列高度，使某些这样测得的残差趋零，则标准部分的一次模偏移只在零。此时若再有 $\eta(1)=1$，则全阶磁共形。确实外部贴边指数窗的损失是 $1-\rho(1)$，由[贴边核](../atlas/limit.md)和[内外谱序](../atlas/causal.md#三种半径)，内部损失至多为它。由[内部整锥偏移 (2)](../atlas/cone.md#结论)，内部损失零给内部无退化且无偏移，故取等。

## 乘子的一阶界

对于实多项式 $F$，由三重交换子为零，在 $\mathcal D$ 图域上将 $e^{isF}$ 展开给
$$
        C[e^{isF}a]=C[a]+sL_F[a]+s^2\langle a,\Gamma(F)a\rangle.
$$
原域的乘子有界性由[形状的域保持](../modular/shape.md#读出形式域上的等式)给出。因左边非负，得到
$$
       \sqrt{C[e^{isF}a]}\le \sqrt{C[a]}+
                        |s|\|\sqrt{\Gamma(F)}a\|.
$$
取 $\|F\|\le1$，将恒等函数从 $[-1,1]$ 光滑紧支延伸并作 Fourier 积分，得
$$
          \sqrt{C[Fa]}\le C_0\big(\sqrt{C[a]}+
                                        \|\sqrt{\Gamma(F)}a\|\big) . \tag{6}
$$
$C_0$ 是绝对常数。对有限组统计量的光滑函数，先在包含其谱值范围的紧长方体上光滑截断延伸，再对有限维变量作 Fourier 积分。每个指数的图范数至多按 Fourier 参数一次增长，其 $\Gamma$ 由乘积法则或展开指数给出一阶链式法则。故快速下降足以在图域及双交换子中积分，$B$ 的形式交换也延续。于是 (6) 对这类 $F$ 仍成立。

取 $|s_j|\le1$，令 $F=\sum_j s_j F_j^2$。在每个形状谱点用 $\Gamma$ 为实梯度配对及 Cauchy 不等式，
$$
                    \|F\|\le1,\qquad
                    \Gamma(F)\le4\sum_j\Gamma(F_j).
                                                                    \tag{7}
$$
此处没有与测量结果数目成比例的常数。

## 每个实形状测试的对数导数

固定实 $F$ 如 (7)，$y\ge2$，设 $a=1+y$。因为 $U(y)$ 实且 $B$ 与形状乘子在形式域交换，$B(FU(y),U(y))=0$。由弱虚移，
$$
      (a^2-\nu^2)\langle FU(y),U(y+2)-U(y)\rangle
              =\nu^2\langle FU(y),U(y)\rangle-C(FU(y),U(y)).
$$
这里 $\nu=3/2-\Delta$。上半平面的有界全纯性给 $\|U''(y)\|=O(y^{-2})$。用 (6)–(7) 得
$$
       |\langle FU(y),V(y)\rangle|
          \le C_1\left(\frac{1+c(y)}y+
                          \frac{\sqrt{KY c(y)}}y\right).             \tag{8}
$$
若 $y\in[Ye^{-L},Ye^L]$，右侧对 $d\log y$ 的积分趋零。第一项用
$\int_1^\infty c(y)y^{-2}dy<\infty$，见[贴边正核 (5)](../atlas/limit.md#不必选择子列)。第二项用 Cauchy 和区间内 $Y/y$ 有界。于是 $\langle FU(y),U(y)\rangle$ 在整段的振幅为 $o(1)$，一致于 (7) 的符号选择。取每个差的符号即得 (2)。

## 小概率输出也可使用

在 $|r|\le1$，有
$$
         U(Ye^r)=U(Y)+rV(Y)+E(r),\qquad \|E(r)\|\le C_2 r^2 ,
$$
常数与 $Y$ 无关，由带内的 Cauchy 估计即可。对每个 $j$ 取 $a_j=F_jU(Y), b_j=F_jV(Y)$，当 $a_j\ne0$ 时选择 $\epsilon_j=\pm1$ 使 $\epsilon_j\langle a_j,b_j\rangle\ge0$。对固定 $0<r<1$，沿 $a_j$ 单位方向作投影，
$$
      r\frac{|\langle a_j,b_j\rangle|}{\|a_j\|}
       \le
        \left|\|F_jU(Ye^{\epsilon_j r})\|-\|a_j\|\right|
                  +\|F_j E(\epsilon_j r)\| .
$$
平方求和。第一项的平方由两平方范数的差的绝对值控制，按两个符号分组后由 (2) 得 $o(1)$。第二项的平方和至多 $2C_2^2r^4$。先送 $Y\to\infty$ 再除以 $r^2$ 令 $r\downarrow0$，得 (3)。这个次序容许最优预测系数无界。联合律的核在两复条带上局部一致，分别对两个实参数求一次导数得到 (4)。最后按每个输出作实正交投影，(3)–(4) 给 (5)。

## 一份具体读法

对任一固定光滑紧支 $f$，可用光滑平方分割读取 $\Phi_f$，格宽 $Y^{-1/2}$。例如取实光滑紧支 $g$ 使每一点附近有某个整数平移严格正，令
$$
        h_j(x)=\frac{g(x-j)}{(\sum_m g(x-m)^2)^{1/2}},
                    \qquad F_j=h_j(\sqrt Y\,\Phi_f).
$$
对有界谱只有有限多个结果，且 $\sum_j |h_j'(x)|^2$ 一致有界。故 (1) 由形状梯度公式给出。有限个统计量的联合格网可取各 $F_j$ 的乘积，因为每一坐标的平方和为一，交叉导数在求和时抵消。更一般地，同一份固定的光滑概率测量独立重复 $m$ 次，其 (1) 的费用只增至原来的 $m$ 倍。

此判据不要求在 $C$ 图范数逼近某个向量，但要在给定分辨率上认出真实方向导数，还须排除标准部分以外的漏失。Hilbert 空间中的形状单重本身不能给出所需逼近的速率。
