# 不用组内谱隙的幂尺度角速度估计

**研究推导，待复核。** 用[投影余场](sector.md)的记号，$p$ 是给定真实外界 $\sigma$ 后的局部整色报告律，$A=L^2$。固定 $B>0$。允许对每份外界、时刻用任意可测分解
$$
               p=\int q_z\,d\lambda(z)
$$
满足[余场双线性界 (1)](sector.md#结论)的第一行，$K\le L^B$。好组只需这条，不要求 Poincaré 界。也允许坏组，在其上取 $v_{q_z}=V=JY$，$w_{q_z}=0$，用实际 $\mathbb E_{q_z}|V|^2$ 代替投影费用。设
$$
     R_L=A^{-1}\sup_{-1\le t\le0}
            \mathbb E_\sigma\int
                     \mathbb E_{q_z}|v_{q_z}|^2\,d\lambda(z).
$$
则对固定有限 $N\ge3$，三维最近邻零场在最大磁化为零时，有固定 $a_0,\eta>0$，每个固定 $0<a\le a_0$，取 $L\asymp\mu^{-a}$，
$$
      \boxed{\qquad
         g(\mu)/\mu^2\lesssim R_L+\mu^\eta .
             \qquad}                                               \tag{1}
$$
可以取 $\eta$ 依赖所选 $a$。这里要小的是整个组族的平均投影平方。总 Fisher 信息小是[构造分组](sector.md#一次分裂)的附加结论，尚未由它推出 $R_L$ 的下降。

## 单盒

取固定盒的有界光滑复测试 $u$，一阶导数有界。置
$$
       D=\int|\nabla u|^2dp,\qquad
       I=\int\!\!\int |u|^2 |v_{q_z}|^2dq_z\,d\lambda(z),\qquad
       \omega=\operatorname{Im}(\bar u\nabla u).
$$
对实、虚两部分用双线性界，再用 Cauchy，
$$
             \left|\int V\cdot\omega\,dp\right|
                         \le\sqrt K\,D+\sqrt{I D}.
$$
对 $h=\operatorname{Re}u,\operatorname{Im}u$ 分别用[带权投影 (2)](sector.md#带权的投影平方)，并对组平均，
$$
             I\le\int\!\!\int |u|^2 V\cdot v_{q_z}\,dq_z\,d\lambda(z)
                                         +2\sqrt{K D I}.
$$
这一步将原先的平方换成只有一次投影的量。

固定充分大的 $C_0$，令 $M=C_0 L$。在每组取
$$
   Q_z(Y)=(V\cdot v_{q_z})
                 \mathbf1_{\{|V|\le M,\ |v_{q_z}|\le 8M\}} .
$$
在 $|V|>M$ 处，用 $V\cdot v\le |v|^2/8+2|V|^2$，在 $|V|\le M,\ |v|>8M$ 处直接付 $|v|^2/8$。写 $Q$ 为给定 $Y$ 后 $Q_z$ 的条件均值，有
$$
 \begin{aligned}
       I &\le \tfrac{16}3 K D+\tfrac83\int |u|^2
                  \left(Q+2|V|^2\mathbf1_{\{|V|> M\}}\right)dp,\\
        |Q|&\le 8M^2,\qquad
        \int Q\,dp\le C\int\mathbb E_{q_z}|v_{q_z}|^2d\lambda(z)
                                                    +Ce^{-cA}.
 \end{aligned}                                                       \tag{2}
$$

确实先将 $2\sqrt{K D I}$ 按 $I/2+2KD$ 上控再移项。末式用每组 $\int V\cdot v\,dq=\int |v|^2dq$，所去掉两处的**绝对值**仍按同一估计收费。这里 $Q$ 保留符号，所以能用这一等式。

## 合并各盒

按[整层相加](../nullcone/group.md#全层相加)，用周期横截面、优化学势所取的荷、同一时刻的归一荷态作为 $u$，每个盒只微分自身记录。记总面积 $A_*$，定荷能量 $E_q$，所选时刻的梯度平方 $d_t\le E_q$。在给定其它资料后逐盒用 (2)，再恢复平均及求和。有限截面上 $u$ 及其有限阶导数有界即可，常数无需一致。若 $\mathcal I$ 表此时各盒 $I$ 的和，则
$$
         q\le \sqrt K\,d_t+\sqrt{\mathcal I d_t}.
$$
$Q$ 按[整层耦合](../nullcone/local.md#在荷态下读一组固定的真自旋层)从荷态改回普通真空时，只需按每份失配资料影响的有限盒数及 $8M^2$ 上界付费，这对有号 $Q$ 同样可用。普通真空中给出真自旋后各点噪声独立且位移有界，故报告高尾按原分组证明中的熵不等式处理。固定 $\mu,L$，令总截面沿 $2L$ 的倍数趋于无穷，用局部全变差收敛和 (2) 的期望上界，得某固定 $\gamma>0$，
$$
       \limsup A_*^{-1}(\mathcal I-\tfrac{16}3K d_t)
                  \lesssim R_L+e^{-cA}+L^3\mu^\gamma .
$$
因此对荷密度聚点 $x$，由 $d_t\le E_q\le\mu q$ 得
$$
      x\lesssim L^{B/2}\mu x+
       \sqrt{\mu x\left(R_L+e^{-cA}+L^3\mu^\gamma\right)} .
$$
取 $a_0$ 充分小，吸收第一项，并用 $g(\mu)\le\mu x$ 即得 (1)。也可将 $R_L$ 的时刻上确界改成时刻平均，直接在合并各盒时同时对时刻用 Cauchy 和[整步梯度积分](../nullcone/kinetic.md#整步的梯度恒等式)即可。
