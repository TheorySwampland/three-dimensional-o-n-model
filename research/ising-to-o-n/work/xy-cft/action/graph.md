# 交叉紧性可用真空二次矩约束

**研究推导，待复核。** 取[阶梯角的信息上界](capacity.md)的 $W,Q,D,M,g$，固定三维自由 XY 的 $\beta_\chi$ 及格距超滤，设 $\lim_{\mathscr U} g<\infty$。下文证明两项结论。所有 $M$ 的收缩作用于真空所得态，在 $D$ 上有共同的绝对连续性控制。加[交叉紧性](../intersect/compact.md)的两份正规乘积前提后，真空上的实图投影给一个紧映射。第二项的测试可以只有真空二次矩约束。

## 一致绝对连续性

在[真空生成空间](../modular/reset.md#真空生成的部分) $\mathcal K_0$ 上记
$$
     \rho_v(Z)=\langle v,b(Z)v\rangle,\qquad
     \omega=\rho_\Omega .
$$
$Z$ 为实际 $D$ 上的一致有界算子列，$b$ 表单次压缩。则对任意 $\epsilon>0$ 有有限多个 $v_i\in M\Omega$ 及 $\delta>0$，使对任意这样的正收缩 $Z$ 有
$$
      \max_i\rho_{v_i}(Z)<\delta
   \quad\Longrightarrow\quad
      \sup_{m\in M,\ \|m\|\le1}\rho_{m\Omega}(Z)<\epsilon .           \tag{1}
$$
若 $Z$ 的支撑再限在任一固定有界物理区域内，则 (1) 的左侧可以换成 $\omega(Z)<\delta'$，其中 $\delta'>0$ 可依赖该有界区域。

证明取 $m\in M$ 的单位球，$n=(1-m^*m)^{1/2}$，记
$$
               \sigma_m=\rho_{m\Omega}+\rho_{n\Omega}.
$$
它由在物理向量外另加一份二值标记的单位向量实现，标记放在 $B$ 一侧。对 $W$ 或 $Q^c$ 上任一有界算子列，$\sigma_m$ 都给真空值，由 $M$ 的定义即得。任取有限多个这样的态和任意概率，用实际代表在 $D$ 上取 Holevo 信息，再取超滤极限。由[经典编码的上界](capacity.md#一个恒等式)，全部这些数的上确界 $C$ 至多为 $\lim_{\mathscr U} g$。该证明只用两份真空边缘，故适用于上述带标记的单位向量。

固定 $0<h<1/4$。取一份信息至少为 $C-h^2$ 的有限表，记平均态为 $\sigma$。把原表的权重都乘 $1-h$，再以概率 $h$ 添上任意一份 $\sigma_m$。对先读是否新项、再读原有标记的经典变量用链式公式，有
$$
           \chi((1-h,\sigma),(h,\sigma_m))\le h C+h^2                \tag{2}
$$
其中左侧先在原格 $D$ 上计算再取超滤极限。测量 $Z,1-Z$，若 $\sigma(Z)\le h$，二态混合在正结果上的概率至多为 $2h$。保留 $\sigma_m$ 对混合态的二元相对熵，用 (2) 得
$$
              \sigma_m(Z)\le
              \frac{C+h+\log 2}{\log(1/(2h))}.
$$
取 $h$ 足够小，$\sigma$ 中有限个物理向量的期望若都小于 $h/2$ 即可。这证明 (1)，没有对整份信息上确界假定最优表存在。

若 $D$ 中的测试只用固定有界窗，则对每个 $v_i$ 可由[远处的制备](../modular/reset.md#真空生成的部分)选取与该窗正离的有界区域上的压缩 $Y_i$，使 $Y_i\Omega$ 任意接近 $v_i$。这里也可先取有限和。由[正距矩形的对易](../modular/duality.md#全部有限能量)，
$$
        \sqrt{\rho_{v_i}(Z)}
              \le\|v_i-Y_i\Omega\|+\|Y_i\|\sqrt{\omega(Z)} .
$$
先固定所需精度，再令 $\omega(Z)$ 充分小，得所称加强。更一般地，若 $\overline{M\Omega}\subset\overline{\mathcal N(D)\Omega}$，对整个 $D$ 也有同一加强。这项包含并未假定对任意无界支撑自动成立。

## 实图上的紧性

令 $N\subset M$ 为[交叉紧性 (2)](../intersect/compact.md#设定与结论)中的代数，且 $\mathcal K_0$ 可分。令 $D_0\subset D$ 支撑有界，或上节最后的加强在 $D_0$ 上成立。取 $\mathcal H$ 为整个真实 Hilbert 超积，$P$ 为到实闭子空间
$$
    E(D_0)=\overline{\{[Y]\Omega :
            Y=Y^*,\ \operatorname{supp}Y\subset D_0,\
                       \sup_a\|Y_a\|<\infty\}}^{\mathbb R}
$$
的实正交投影。则对每个 $C_0\in M$，
$$
      \boxed{\qquad
           N\longrightarrow E(D_0),\qquad
           m\longmapsto P\,m C_0\Omega
           \quad\text{为紧实线性映射} .
           \qquad}                                                    \tag{3}
$$
实际上若 $m_j$ 在 $N$ 的单位球弱趋于零，则
$$
       \sup_{\substack{Y=Y^*\text{ 支在 } D_0\\
                        \|[Y]\Omega\|\le1}}
            |\langle[Y]\Omega,m_j C_0\Omega\rangle|
                                        \longrightarrow0.             \tag{4}
$$
每个 $Y$ 为有界列，上确界不预设共同的算子范数限额。

可设 $\|C_0\|\le1$。对 $L>0$ 令 $Z=\mathbf1_{\{|Y|>L\}}$，这是逐格谱投影，$\omega(Z)\le L^{-2}$。故
$$
       |\langle [YZ]\Omega,m_j C_0\Omega\rangle|
             \le\sqrt{\rho_{m_j C_0\Omega}(Z)}
$$
当 $L$ 充分大时对所有 $Y,j$ 一致小。对 $Y(1-Z)$ 取固定的 $L$，逐格范数至多 $L$，由交叉紧性给 (4)。有界自伴列所得真空向量的单位球稠密于 $E(D_0)$ 的单位球，故取实部给 (3) 所需的范数收敛。最后用 $N$ 单位球的弱紧度量性即可。若不加可分性，上述证明仍给弱零序列下的 (4)。

(4) 不自动控制只有 $\|Y\Omega\|$ 约束的一般复算子，尾部投影须在测试向量一侧也有真空小概率。若同时控制 $\|Y^*\Omega\|$，则拆成两个自伴部即可。亦未证明 (3) 在 $iN_{\rm sa}\Omega$ 上为零，后者才会给相应的辛正交。
