# 带一阶内端范数的整壳小量

**条件推导，待复核。** 取[局部小方壳](cavity.md)的三维临界自由 XY 和标准柱曲率界。仍用 $Q_b$ 表格半径 $\lfloor bR\rfloor$ 的立方体。以下输入允许稀有真角型、两道插入之差和归一化删边乘子，格距趋零时无需共同上确界。

## 结论

取固定 $0<\beta<d<r<s\le\infty$。$Z$ 为 $Q_\beta$ 内任意有界读数，上界可依赖 $R$。令
$$
     U=E[Z\mid\partial Q_\beta],\qquad
        M=E^{\rm free}_{Q_d}|U|,\qquad
            t=\|E[Z\mid\mathcal H]\|_2 .
$$
$\mathcal H$ 为全格上与 $Q_d$ 有正比例间隙的一侧真半空间。则
$$
  \boxed{\qquad
     E^{\rm free}_{Q_s}|E[Z\mid\partial Q_r]|
                \le C M e^{-c\lambda^\kappa}
          \quad\text{若}\quad t\le M e^{-\lambda},\quad
                1\le\lambda\le R .
       \qquad}                                                      \tag{1}
$$
不需要小量时始终有 $CM$ 上界。常数只依赖固定几何和柱曲率上界。可将 $M$ 换成任一较大的常数，特别可用 $E^{\rm free}_{Q_d}|Z|$。

## 保持原来的一阶误差

$M=0$ 时由有限格点密度严格为正即得。其余按 $M$ 归一。任何改图、平移及反射中的 $Z$ 都先替换为 $U$ 或相应的同构像，单镜范数也不变。沿用[小方壳证明](cavity.md#允许的旧切口)，取固定 $d'$ 满足 $d<d'<r$，使 $r_n>d'$。迭代终点的任一图在 $Q_{d'}$ 内均无改动。在 $Q_d$ 切口对 $\partial Q_\beta$ 用固定比例删边上盖，故 $M_n\le C$。同理有不要求小量的直接界。局部删边式只用 $H$ 有界，对 $U$ 先取较大套盒的预测并保留绝对值，故[递推误差 (5)](cavity.md#一次递推)原样成立。

在最后的[分割树](cavity.md#小盒只分六组)中把整个 $Q_{d'}$ 当作不能分开的中央组，故所有移动、镜像及预留的热段均使 $Q_d$ 距其它组有固定正比例余量。这些 $Q_d$ 的位置随相应插入一起移动。对每份 $U$ 在 $Q_d$ 切断，则其一阶绝对矩为一。在有若干组归一删边因子 $b_i$ 的反射平方中，先去掉所有有界测试，用
$$
   E\left[\prod_\ell |U_\ell|\prod_i b_i\right]
       \le C\Big(\prod_\ell E^{\rm free}_{Q_d}|U|\Big)
                E\left[\prod_\ell b_{D_\ell}\prod_i b_i\right]
       \le C \exp(C\eta^{-3}).
$$
$D_\ell$ 为上述各切口，$b_{D_\ell}$ 一律以全格期望归一。第一步对切口删边后保留各 $U_\ell$ 及 $b_i$ 的支撑，归一比 $E\prod b_{D_\ell}\ge1$。第二步按组间最小间距 $c\eta R$ 分片。该计算亦见[隔开的删边组](../stress/door.md#隔开的删边组)。终点使用一次 $t$，故六面乘积测试的估计不变。

## 恢复六片上的联合测试

以 $P_*$ 表最后一张图的律。可用有限正测度
$$
                      d\omega=|U|\,dP_*
$$
作共同高斯取号，再把 $U$ 的相位当成有界测试。说明所需迹范数对 $\omega$ 仍至多为 $\exp(C\delta^{-D_0})$，不须补入 $\|U\|_\infty$。

固定截面 $A=C_i$，$B$ 为包含 $U$ 的角表和其余五片的记录。在 $A$ 周围取完整长方体表 $S$，至两侧各有 $c\delta R$ 余量。$\omega$ 在 $S$ 处分隔。再分别在 $A,S$ 之间和 $S,B$ 之间取一道长方体切口。于是存在概率 $q_A,q_S,q'_S,q_B$ 满足
$$
       \omega_{A,S}\le L\, q_A\otimes q_S,\qquad
       \omega_{S,B}\le L\, q'_S\otimes q_B,\qquad
           L\le C\exp(C\delta^{-D_0}).
$$
确实先对连同 $U$ 的支撑在内的全部所需原格记录作删边比较，再乘 $|U|$。切后每次 $U$ 都留在 $B$ 侧，切后余图完整包含 $Q_{d'}$，故该侧有限测度质量至多 $C$，和前节同理。各切口只需按 $\delta R$ 量级分片，$S$ 的两份参考不必相同。

给定 $S$ 的两个概率核，视作从 $L^2(q_A)$、$L^2(q_B)$ 到 $L^2(\omega_S)$ 的算子。前一核由上盖至多是 $L\,dq_S/d\omega_S$，在 $\omega_S$ 上只用绝对连续部分。该核对 $q_A$ 的积分为一，故其 Hilbert–Schmidt 范数平方至多为 $L$，另一核同理。分隔后组成的密度核迹范数至多为 $L$。这就是[两种参考之间的分解](../../ising-ii/compact.md#不同参考律之间的分解)，允许中间参考为未归一的有限测度。再用[多个分离端的取号](../channel/round.md#多个分离端)即可。增大固定次数 $D$ 后仍有[小方壳 (6)](cavity.md#小盒只分六组)，原次数选择给 (1)。
