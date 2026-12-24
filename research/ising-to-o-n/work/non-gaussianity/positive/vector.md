# 一族正窗共用隐藏开关的创新能量

**研究推导，待复核。** 对[带号窗的局部估计](batch.md)，固定隐藏开关的有限取值数，考察一族正窗的平方平均。假设各窗的普通矩以及总和除以窗数平方根后的普通矩有上界。则创新能量的平方平均多得窗数的近负二分之一次幂。这里只用普通矩、后验的格条件与隐藏字母表有限。

## 结论

在[隐藏读数的报告](hidden.md#设定和结论)中，取有限个有序隐藏读数 $H=(H_1,\ldots,H_m)$，各有有限个取值，与振幅 $q$ 联合有格条件。允许开关先验。记 $\mathbb E_{i,s}$ 为给定 $\mathcal Y_s$ 和前 $i$ 个隐藏值的条件期望。沿用
$$
       x_{i,s}=\mathbb E_{i,s}X_s,\qquad
       c_{i,s}(U)=\operatorname{Cov}_{i,s}(U,X_s).
$$
给定 $\mathcal Y_s$ 可测的 $0\le B_s\le1$，如[局部时段](batch.md#结论)，用
$$
   \int_B\mathbb E F
     :=\int_u^v \mathbb E[\lambda_s B_s F_s]\,ds,\qquad
   \Delta_B=\tfrac12\int_B\mathbb E|x_{m,s}-x_{0,s}|^2 .
$$
取 $M$ 个固定线性窗 $U_j=b_j+\sum_l w_{jl} q_l$，$w_{jl}\ge0$，写
$$
        V=(U_j/\sqrt M)_{j=1}^M,\qquad
        L_p=\max_j\|U_j\|_p+\left\|\sum_j U_j/\sqrt M\right\|_p .
$$

对 $0<\epsilon<1/2$，存在有限 $p=p(\epsilon)$ 使
$$
  \boxed{\qquad
       \int_B\mathbb E |c_{m,s}(V)-c_{0,s}(V)|_2^2
        \le C_{\epsilon,H}\,L_p^2 M^{-1/2+\epsilon}
                              \Delta_B^{1-\epsilon} .
        \qquad}                                                   \tag{1}
$$
左侧是各 $U_j$ 的创新系数差平方积分的算术平均。常数对 $H$ 只依赖坐标数和总取值数，不依赖各取值的概率。按[平面总量估计](../reconnect/array.md#窗口总量)，同一面上的稀疏正窗有相应的矩界，允许预付任意小幂的损失。

下文归一 $L_p\le1$，为简洁，在有限次估计中记 $A\lesssim_* M^\beta$，意为对每个 $\eta>0$ 有 $A\le C_\eta M^{\beta+\eta}$，只需取 $p$ 充分大但有限。常数和所需 $p$ 也可依赖当步固定的张量次数、矩阶与隐藏字母表。向量、张量的 $|\cdot|$ 默认取欧氏范数，即所有坐标平方和开根。

## 有限隐藏资料的漂移

对每个 $i\le m$ 有
$$
        \left\|\int_u^v \lambda_s |x_{i,s}-x_{0,s}|^2\,ds
                         \right\|_r\le C_{H,r},\qquad r\ge1.    \tag{2}
$$
确实记 $D$ 为给出的前 $i$ 个隐藏值，$p_s(D)$ 为对应后验概率。在给定 $D$ 的报告创新下，
$$
        \log\frac{p_s(D)}{p_u(D)}
           =N_s+\tfrac12[N]_s,\qquad
        [N]_s=\int_u^s\lambda_t|x_{i,t}-x_{0,t}|^2dt ,
$$

$N$ 为从零开始的连续鞅。因 $D$ 取实际隐藏值，$-\log p_u(D)$ 超过 $a/4$ 的概率至多 $|\operatorname{range}D|e^{-a/4}$。在其余部分若 $[N]_v\ge a$，则 $N_v\le-[N]_v/4$，故 $\exp(-N_v/4-[N]_v/32)\ge e^{a/32}$。用指数鞅得 (2)。

## 后验中心张量

固定 $i$，用 $E_s=\mathbb E_{i,s}$，$m_s=E_s V$，$Z=V-m_s$，令
$$
         K_{a,s}=E_s Z^{\otimes a},\qquad
         D_{a,s}=E_s[(X_s-x_{i,s})Z^{\otimes a}] .
$$
$K_0=1,K_1=D_0=0,D_1=c_i(V)$。对任意固定 $a$、$r\ge2$ 有
$$
          \left\|\sup_s |K_{a,s}|\right\|_r
                                  \lesssim_* M^{-a/4}.            \tag{3}
$$
为证，先固定后验，任意实向量 $v$ 有
$$
       (E_s|v\cdot Z|^a)^{1/a}
             \le 2 |v|_\infty
                      \big(E_s|\sum_j Z_j|^a\big)^{1/a},
                     \qquad a\ge2 .
$$
将 $v$ 分为正负两部。对非负系数的中心化组合，增加任一系数不减其 $a$ 次绝对矩，因为导数为相应坐标与一个递增函数的条件协方差。这里用后验的格条件及各窗系数非负。由三角不等式即得上式。

取 $v$ 为条件独立的另一份 $Z'$，得
$$
 \begin{aligned}
       |K_{a,s}|^2&= E_s^{\otimes2}\langle Z,Z'\rangle^a\\
          &\le 2^a E_s|Z|_\infty^a\, E_s\left|\sum_j Z_j\right|^a\\
          &\le C_a E_s|V|_\infty^a\, E_s\left|\sum_j V_j\right|^a .
 \end{aligned}
$$
对任意固定 $l$，$\||V|_\infty\|_l\lesssim_* M^{-1/2}$，这是将 $l$ 升到任意大的固定阶再按 $j$ 求和。另一因子用 $L_p$ 的假设。用 Doob 分别取时间最大值即得 (3)。

## 中心张量的创新

对 $a\ge1$ 有
$$
       \left\|\left(\int_u^v\lambda_s |D_{a,s}|^2 ds
                       \right)^{1/2}\right\|_r
                          \lesssim_* M^{-(a-1)/4},\qquad r\ge2.   \tag{4}
$$
先看 $a=1$，$dm_s=\sqrt{\lambda_s} D_{1,s}\,dW_s$，$W$ 为给定前 $i$ 个隐藏值的报告创新。对每个坐标用 Burkholder–Davis–Gundy，再将平方按坐标求和，用 $L_p$ 即得。对 $a\ge2$，省略 $s$ 并以乘法表对称张量积，则
$$
   dK_a=\sqrt{\lambda}\,(D_a-aD_1K_{a-1})\,dW
      +\lambda\left(\binom a2 D_1^2K_{a-2}-aD_1D_{a-1}\right)ds .
$$

确实先把中心看作固定，再用 $dm$ 代入，最后一项来自一阶中心导数与预测的二次共变差。也可逐项展开原点矩核对。

设漂移总变差为 $A$，创新平方积分开根为 $J$，并写 $K_a^*=\sup_s |K_{a,s}|$。由 $|K_a|^2$ 的 Itô 公式和实鞅的 Burkholder–Davis–Gundy，
$$
       \|J\|_r^2
           \le C_r\left[\|K_a^*\|_r^2+
                        \|K_a^* A\|_{r/2}+\|K_a^* J\|_{r/2}\right].
$$
后一项按 Hölder 吸收一半左侧。若 (4) 对较低次数成立，由 Cauchy、(3) 和归纳假设在更高的固定矩阶使用，
$$
              \|A\|_r \lesssim_* M^{-(a-2)/4}.
$$
故 $\|J\|_r^2\lesssim_* M^{-(a-1)/2}$。再用 (3) 和 $a=1$ 的 (4) 控制 $\sqrt\lambda\,D_1K_{a-1}$ 的平方积分，得到 (4)。这个归纳只需有限多次提高估计所用的矩阶。

## 相邻隐藏层的比较

与[有界 Fourier 测试](hidden.md#无序对中的有界-fourier-测试)一样，固定 $s$ 和前 $i-1$ 个隐藏值，独立取两份 $H_i$，标为 $+,-$。以 $\mathbb E_\pm$ 表这两个隐藏值的抽取。再按各自后验独立取两份信号，条件期望记为 $\langle\cdot\rangle_\pm$。以下各量在第 $i$ 层计算，记
$$
      T_a=\left\langle
         (X_s^+-X_s^-)(Z^++Z^-)^{\otimes a}\right\rangle_\pm ,
       \qquad Z^\pm=V^\pm-m_s^\pm .
$$

有 $T_0=x_i^+-x_i^-$，$T_1=c_i(V)^+-c_i(V)^-$。取正偶数 $k$。给定 $H_i^+,H_i^-$ 的值后，交换无序对的符号与[式 (12)](hidden.md#无序对中的有界-fourier-测试)相同。因为 $Z^++Z^-$ 由逐点无序对和两个给定的隐藏值决定，前因子在无序对上的条件均值有固定符号。故对 $T_1$ 方向的标量投影使用正测度 Hölder，得
$$
            |T_1|^2\le |T_0|^{2-2/k}|T_k|^{2/k}.                 \tag{5}
$$
零质量时 $T_1=0$。取张量范数只用于最后一个 $k$ 阶矩。

展开对称积，
$$
  T_k=\sum_{a+b=k}\binom ka
      \big[
       T_0 K_a^+ K_b^- + D_a^+ K_b^- - K_a^+ D_b^-
      \big].
$$
于是
$$
       \int_B\mathbb E\,\mathbb E_\pm |T_k|^2
                              \lesssim_* M^{-(k-1)/2}.            \tag{6}
$$
说明如何在按时刻独立抽取的两个隐藏值上使用时间积分。以 $D_a^+ K_b^-$ 为例，其平方的条件均值至多为
$$
         E_{i-1,s}|D_a|^2\, E_{i-1,s}|K_b|^2 ,
$$
这里 $E_{i-1,s}=\mathbb E_{i-1,s}$。第一因子的条件期望可以在积分中撤掉。第二因子至多为 $E_{i-1,s}[(K_b^*)^2]$，故其时间最大值由 Doob 和 (3) 在二阶下有 $M^{-b/2}$ 的界，允许任意小幂损失。对第一因子先做时间积分，再用 (4) 和 Cauchy。

对第一类含 $T_0$ 的项，先将 $|T_0|^2$ 换成
$2|x_i^+-x_{i-1}|^2+2|x_i^--x_{i-1}|^2$。以第一项为例，撤掉 $+$ 份的条件期望，在真实报告和真实前 $i$ 个隐藏值上得到的上界为常数乘
$$
   \mathbb E\left[
       \int_u^v\lambda_s |x_i-x_{i-1}|^2\,ds
          \ (K_a^*)^2\,\sup_s E_{i-1,s}[(K_b^*)^2]\right]
             \lesssim_* M^{-k/2}.
$$
这里 $x_i,x_{i-1}$ 随 $s$ 变化，两个最大值在时间积分外。用 (2) 和 (3) 即得，因而 (6) 成立。

由 $\int_B\mathbb E\,\mathbb E_\pm |T_0|^2\le4\Delta_B$，(5)–(6) 给出
$$
   \int_B\mathbb E |c_i(V)-E_{i-1,s}c_i(V)|^2
       \lesssim_* M^{-(k-1)/(2k)} \Delta_B^{1-1/k}.              \tag{7}
$$

## 层间漂移

尚须估计 $c_{i-1}(V)-E_{i-1,s}c_i(V)$。该差为沿第 $i$ 个隐藏坐标的条件协方差
$\operatorname{Cov}_{i-1,s}(m_s,x_i)$，故其欧氏范数平方至多为
$$
        |K_{2,i-1,s}|\, E_{i-1,s}|x_i-x_{i-1}|^2.
$$
这里 $K_{2,i-1,s}$ 是在揭开第 $i$ 个坐标以前的中心二阶矩。确实沿每个单位方向用 Cauchy，条件均值的方差不超过原方差，矩阵算子范数再由全部元素的平方和开根控制。

记 $J_i=\int_u^v \lambda_s |x_i-x_{i-1}|^2ds$，$J_{i,B}$ 在被积式中再乘 $B_s$。由 (2) 有 $\|J_i\|_2\le C_H$，而 $\mathbb E J_{i,B}\le 2\Delta_B$。因此该漂移平方的积分至多为
$$
 \begin{aligned}
   \mathbb E[K_{2,i-1}^* J_{i,B}]
      &\le (2\Delta_B)^{1-1/k}
          \left(\mathbb E[(K_{2,i-1}^*)^k J_i]\right)^{1/k}\\
      &\lesssim_* M^{-1/2}\Delta_B^{1-1/k}.
 \end{aligned}
$$
与 (7) 合并，沿有限个隐藏层求和，取 $1/k<\epsilon$ 并将 $\lesssim_*$ 中的损失控制在 $\epsilon/2$ 以内。因 $\Delta_B\le I(H;\mathcal Y_v\mid\mathcal Y_u)\le\log|\operatorname{range}H|$，这就得到 (1)。

此处平方平均的增益来自以高阶张量作中间量，单独使用二阶后验协方差并不能在本证明中保住 $\Delta_B$ 的近一次幂。若取 $B$ 随位置改变，每一族窗可使用自己那部分的 $\Delta_B$。
