# 只用二点给出局部换荷概率和真空流的共同下界

**条件定理，研究推导待复核。** 在[真实齐次单侧模型](once.md#结论)中固定正整数 $b$。本页不假定交替四点上界。只要求所选 $(t,R)$ 上有
$$
                      S_b(r)\le C(R/r)^p S_b(R),\qquad 1\le r\le R .
                                                                    \tag{1}
$$
质量可随 $R\to\infty$ 变动，留在一段固定实紧集。$G,A$ 为[恒磁源压强和磁密度费用](../match/plane.md#结论)，$\nu_R$ 为[单位磁通的缩放谱测度](response.md)。取一份固定 $\sigma\in(1/2,1)$ 和足够小的 $c>0$。用[连续交替阵的每点配分](board.md#用真实连续配分定义)，令
$$
        U_R=\sup_{1\le r\le R}e^{-c(R/r)^\sigma} u_b(r),
                   \qquad a_R=\sqrt{S_b(R)}/U_R .
$$
不使用[重叠判据](detect.md#两种读数)中名为 $a_R(D)$ 的量。这里 $a_R\le e^c$，$U_R$ 有共同上界。若只使用二点，可直接将 $U_R$ 换为这一共同常数。

## 结论

在任意预定的固定小双锥按 $R$ 放大后，可以选到[局部光滑换荷](charge.md#结论) $C_R$ 和中性补算子 $D_R$，保持该页的局域性、相位、导数和通道等式，将真空范数下界改为
$$
 \boxed{\begin{aligned}
          c_1 a_R^2&\le \|C_R\Omega\|^2\le C_1 a_R^2,\\
          R\|H^{1/2}C_R\Omega\|^2
                      +R\|H^{1/2}D_R\Omega\|^2&\le C_1 a_R^2 .
 \end{aligned}}                                                     \tag{2}
$$
因此存在固定正常数 $c_2,C_2$，对一切 $h\in\mathbb R$ 及任一固定 $0<\alpha<1$，
$$
 \boxed{\begin{aligned}
      R^3G(t,h/R)&\ge a_R^2(c_2|h|-C_2),\\
      R^3 A(t,c_2 a_R^2/R^2)&\le C_2 a_R^2,\\
      \int e^{-M^\alpha}\,d\nu_R(M)&\ge c_{3,\alpha}a_R^2 .
 \end{aligned}}                                                     \tag{3}
$$
后一式检测分离流的低频谱，可允许全部频率上的总量无界。当只用 (1) 且 $U_R$ 换为常数时，(2)、(3) 的权重均为 $S_b(R)$。用[恒源压强限制每点配分](diagonal.md#结论)可以进一步改进权重，见末节。

## 带间矩阵元

在预定小盒内部留出余量，取[按幅度分层 (4)](rare.md#保留一个有限的幅度区间)的紧支涂抹单极，改记为 $B$。时间窗 Gevrey 阶为 $1/\sigma$。同一二点估计给
$$
       c_0\le\|B\Omega\|,\qquad
                \|e^{c_0 K^\sigma}B\Omega\|\le C_0,\qquad K=RH .
$$
对 $K$ 的单位能带 $j,k$，记 $l=1+j+k$。对未乘 $\sqrt{S_b(R)}^{-1}$ 的点单极，在 $l\le R$ 时取宽 $R/l$ 的[单层板界 (4)](board.md#逐层的板范数)。压缩后[撤去两侧传播](../lattice/real.md#从空板撤去到有限能带)至多损失常数，故范数至多 $C u_b(R/l)$。在 $l>R$ 时用[原物理短时界](charge.md#点场及其闭包)得 $C\exp(C\sqrt{l/R})$。于是按[时间带差分部](../lattice/real.md#共同的实时间测试域)，
$$
        \|\Pi_j B^*\Pi_k\|
        \le\frac{C e^{-c_4|j-k|^\sigma}}{\sqrt{S_b(R)}}
           \begin{cases}
               u_b(R/l),&l\le R,\\
               \exp(C\sqrt{l/R}),&l>R .
           \end{cases}
$$
输入 $B\Omega$ 后有 $e^{-c_0 k^\sigma}$。两份衰减的乘积至多 $C e^{-c_5 l^\sigma}$。取定义 $U_R$ 时的 $c<c_5/4$，第一段逐项以 $U_R e^{c l^\sigma}$ 上控。第二段用 $u_b(1)$ 在实质量紧段的正下界及 $U_R\ge e^{-cR^\sigma} u_b(1)$，也能留出 $e^{-c_5 l^\sigma/2}$ 的可和衰减。因此
$$
                           \|B^*B\Omega\|\le C/a_R.                \tag{4}
$$

## 截断时同时控制成功和失败的能量

取 $M$ 为充分大的固定数，令
$$
                Z=(a_R/M) B\,\mathbf1_{\{|B|\le M/a_R\}} .
$$
则 $\|Z\|\le1$、$\|Z\Omega\|\le C a_R$。由 (4)，丢去的 $B\Omega$ 尾段至多 $C/M$，故 $\Re(B\Omega,Z\Omega)\ge c_6 a_R$。对 $Z$ 作[短时间平均](charge.md#再作短时间平均)并乘 $1/2$ 得 $C_R$。因为重叠误差至多 $\delta\|KB\Omega\|\|Z\Omega\|\le C\delta a_R$，时间支撑半径 $\delta$ 可取固定。$C_R$ 有 (2) 第一行，且
$$
                 \|[K,C_R]\|\le C,\quad
                   \|[K,C_R]\Omega\|\le C a_R.
$$
令 $E=C_R^*C_R$。则 $\|E\|\le1/4$、$\|E\Omega\|+\|[K,E]\Omega\|\le C a_R$。在 $D_R=(1-E)^{1/2}$ 的幂级数中，求导项若右面无 $E$ 就用 $[K,E]\Omega$ 的界，有 $E$ 则用 $E\Omega$ 的界。因此
$$
                   \|(D_R-1)\Omega\|+\|KD_R\Omega\|\le C a_R .
$$
用 $\Omega$ 的能量为零及 Cauchy 即得 (2) 第二行。按[分离操作的面积不等式](../match/channel.md#一次局部制备)和[全质量强局域性](../lattice/wedgeall.md#结论)，得到 (3) 前两式。

## 读低频谱

沿用[两个小盒的平移](response.md#空间平移的一个非零配对)，这次对 $C_R\Omega/a_R$ 使用正联合谱的紧性。由 (2)，有固定 $c_7>0$，在预定的远处开盒内总有一个实时间空间平移 $\xi$ 使
$$
              |(C_R\Omega,C_{R,\xi}\Omega)|\ge c_7 a_R^2 .
$$
令 $Y=C_R^* C_{R,\xi}$，则 $\|Y\Omega\|+\|Y^*\Omega\|\le C a_R$。取覆盖第一盒且避开第二盒的[实时间荷 $Q_R$](response.md#真实真空的法向流)。对真空配对的精确相位关系求一次导数，
$$
         |b| c_7 a_R^2\le
                       (\|Y\Omega\|+\|Y^*\Omega\|)\,\|Q_R\Omega\|.
$$
故 $\|Q_R\Omega\|^2\ge c_8 a_R^2$。用所引谱积分及任意合适的 Gevrey 窗得 (3) 末式。这里在两个向量端各只使用了 $Q_R\Omega$ 的存在。

## 恒源上界带来的幂次

若 $G(t,h)\le L|h|^3$ 在固定的小剂量区间成立，$0<L<\infty$，取任一 $\lambda>\sqrt3$，令
$$
         \delta=\frac{1-\sqrt3/\lambda}{\log\lambda}\,
             \frac{2}{3\sqrt{3L}}
                    \left(\frac{b}{2\sqrt3}\right)^{3/2}.
$$
在[体对角线 (1)](diagonal.md#结论)中，对充分大的 $r$，取共轭试值 $h=r^{-1}\sqrt{b/(6\sqrt3 L)}$，得
$\log u_b(r/\lambda)-\log u_b(r)\ge\delta\log\lambda$。因而 $u_b(r)\le C r^{-\delta}$，$U_R\le C'R^{-\delta}$。这时 (2)、(3) 中 $a_R^2$ 的下界可取
$$
                            c R^{2\delta}S_b(R).
$$
具体地，(3) 第一式的括号取正部后及第三式可直接使用这个下界，第二式可用凸性按相同比例缩小两端。若要使 (2) 的上下界同时具有这个权重，从一开始将 $U_R$ 换成 $C'R^{-\delta}$ 即可。倘若 $R^{2\delta} S_b(R)$ 有正下界，则得到真正非退化的换荷；一般未证此项。
