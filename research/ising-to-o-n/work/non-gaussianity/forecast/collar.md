# 大实场的差只用近对和边界带支付

**研究推导，待复核。** 仍在[越过首根的实场](beyond.md#结论)的三维临界周期态、固定有限 $N\ge3$、W 与可积二荷纪录上，采用同一 $Y,K,n,f,D,\lambda,a,T$。将那里与非负外积分解作配对的论证改成对任意一个非负列作比较。右端可以保留成逐项非负的半正定矩阵，便于接入[内层符号簇](../harmonic/axis.md)。

## 结论

取主特征列 $v$，写 $\mu_i=v_i^2$。用[格盒覆盖](../duplicate/shell.md#盒质量与算子范数)中边长 $O(sR)$、重叠有界的盒族 $\mathcal B_s$ 覆盖距离至多 $sR$ 的点对，$s$ 取 $1/R$ 以上的二进尺度及最低一档，最大档把整盒也列入。置
$$
      v_B=v\mathbf1_B,\quad U_s=\sum_{B\in\mathcal B_s}v_B v_B^\top,
                 \qquad \mathcal K=\sum_s s^{-\rho} U_s .
$$
可按需要放大固定倍数的覆盖半径。$J_s$ 是到盒界距离至多 $C sR$ 的指示对角阵。给定充分小的 $\xi>0$，定义
$$
   L=\sum_s s^{-\rho-\xi} U_s
               +\sum_s s^{-\xi}J_s\mathcal K J_s .                 \tag{1}
$$
$L$ 与实际所加外场无关。$K$ 逐项至多是 $\mathcal K$ 的固定倍数，$\mathcal K$ 又逐项至多为 $L$。对横向二点或纵向中心协方差 $K_t$，有 $b>0$ 使
$$
   \boxed{\quad
        |(K_t-K)(u,u)|\lesssim T^{-b} L(|u|,|u|)
                                \quad(u\text{ 任意实列})
        \quad}                                                      \tag{2}
$$
只要求
$1\le a\le\lambda^{-1/2},\ T=1/(a^2D)\ge\log^A(2/D),\ |t|\le a T^b$。
$A$ 为[增长阶插值](rise.md#结论)中的常数，$b$ 可随 $\xi$ 缩小。特别 $K_t(u,u)\lesssim L(u,u)$ 对 $u\ge0$ 成立。边长 $sR$ 级的任意盒 $B$ 上，有
$$
                L(v_B,v_B)\lesssim s^{6-\rho-\xi}.                \tag{3}
$$

## 分开近对、边界带和内区

取 $u\ge0$，在[盘内场](arc.md#结论) $z=aw/(1-w^2)$ 考虑
$(K_z-K)(u,u)$。记 $r$ 为与 $T^{-\delta}$ 同量级的二进尺度，$\delta$ 由[远对盘系数](rise.md#结论)给出。按[两处压缩](beyond.md#有非负分解的配对)的删法，去掉边界带和近邻小胞对。由实非负列极化，涉及边界带的费用至多
$$
    C(1-|w|)^{-6}
             \sqrt{\mathcal K(u,u)\mathcal K(J_r u,J_r u)}
           \lesssim (1-|w|)^{-6} r^{\xi/2} L(u,u).
$$
同胞对及相邻胞对分别按整胞或两胞之并计算，近对合计费用至多
$$
   C(1-|w|)^{-6}
       \sum_{s\le C' r}s^{-\rho} U_s(u,u)
              \lesssim (1-|w|)^{-6}r^\xi L(u,u).
$$
这里先对这个并使用 $K$ 上界，再按距离档逐项上控，所以没有引入 $s> C' r$ 的远距量。全体积配对及余下的内区远对配对也都有 $C(1-|w|)^{-6}L(u,u)$ 的上界。

远对至 $M=\lfloor T^\tau\rfloor$ 次的每个系数费用至多
$C T^{-1/2}(v^\top u)^2$，因 $v_i\asymp n^{-1/2}$。在 $|w|=1-1/M$ 上估计余项，代回实场，正如[低次与余项](beyond.md#低次与余项)。故整个差至多为
$$
       C\big(T^{6b-\delta\xi/2}+T^{\tau-1/2}
                 +M^6 T^b e^{-c M T^{-b}}\big)L(u,u).
$$
取 $b<\min(\tau/2,\delta\xi/16)$ 即可。对实有号列用正负部和绝对值的三份二次型还原，$L$ 逐项非负。

为证 (3)，先看 (1) 第一项。对覆盖尺度 $l$，
$U_l(v_B,v_B)\lesssim s^3\min(l,s)^3$，按 $l$ 求和即可。对于第二项，
$\mathcal K(J_l v_B,J_l v_B)\lesssim s^{3-\rho}s^2\min(s,l)$。这是因为 $\mathcal K_{ij}\lesssim v_i v_j d_{ij}^{-\rho}$，在 $B$ 中对第二点求和得 $O(s^{3-\rho})$，而第一点在 $B$ 中还要靠近边界。再对 $l$ 求和即得 (3)。

## 带边界权的空间列

给出两条确定估计。假设 $2<\omega<3$ 且 $2\omega-3>\rho$。以下 $\xi$ 可按 $\rho,\omega$ 取小，$\mathcal K$ 和 $L$ 仍为 (1)。若 $u\ge0$ 满足所有档
$$
                    U_s(u,u)\le V s^\omega ,
$$
则
$$
                          L(u,u)\lesssim V .                       \tag{4}
$$
第一项可直接求和。对第二项，边界带用 $O(l^{-2})$ 个 $l$ 级盒覆盖，Cauchy 给
$(v^\top J_l u)^2\lesssim V l^{\omega-2}$。故
$$
      U_s(J_lu,J_lu)\lesssim V\min(s^\omega,l^{\omega-2}).
$$
取 $0<\theta<1-\rho/\omega$，用第一项的 $1-\theta$ 次幂与第二项的 $\theta$ 次幂，然后依次对 $s,l$ 求和，只须 $\xi<\theta(\omega-2)$。

若 $W$ 以非负 $w_C$ 为列，满足
$$
       \sum_C(v^\top w_C)^2\le V h,\qquad
       \sum_C (v_B^\top w_C)^2\le V s^{2\omega}
            \quad(B\text{ 是任意 }sR\text{ 级盒}),\qquad 0<h\le1,
$$
则存在 $\kappa>0$ 使
$$
          \boxed{\qquad
                \operatorname{tr}(W^\top L W)
                                  \lesssim V h^\kappa .
                      \qquad}                                      \tag{5}
$$
确实 $\operatorname{tr}(W^\top U_s W)\lesssim V\min(h,s^{2\omega-3})$。另对边界带用 Cauchy，两次付覆盖数 $O(l^{-2})$，给
$$
          \sum_C (v^\top J_l w_C)^2\lesssim V l^{2\omega-4}.
$$
因此 $\operatorname{tr}(W^\top J_l U_s J_l W)$ 至多为 $C V\min(h,s^{2\omega-3},l^{2\omega-4})$。对这三项取 $\kappa,1-2\kappa,\kappa$ 的加权几何平均，先取小 $\kappa$ 使 $(1-2\kappa)(2\omega-3)>\rho$ 且 $\kappa<1/2$，再取小 $\xi$ 使
$\rho+\xi<(1-2\kappa)(2\omega-3),\ \xi<\kappa(2\omega-4)$。这样可对全部 $s,l$ 求和，得 (5)。

(4)、(5) 也允许将各列换成 $E u,E w_C$，其中 $E=I+F$，$F$ 在任意固定格胞尺度 $d$ 按 $v$ 的限制投影。事实上对 $s\ge d$ 将覆盖盒扩大固定倍即可。对 $s<d$，(4) 的摊平部分按[小簇质量](../duplicate/shell.md#盒质量与算子范数)多付 $(s/d)^3$ 乘 $d$ 档的界。对 (5) 的单盒假设多付 $(s/d)^6$ 乘 $d$ 档的界，因该 $s$ 盒只交于有界数目的格胞，且每个接触格胞按 $v_i^2$ 摊平。$F$ 保持总质量。这些比较都允许改变固定常数。
