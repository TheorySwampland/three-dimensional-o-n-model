# 实时间两磁点在给定格距列上触发单键和方圈下界

**格点定理，研究推导待复核。** 三维最近邻零场自由 XY，在 $\beta_\chi$ 取任一磁格距列 $1/R$，实分量除以 $b_R$ 后有无接触的纯幂二点 $|x-y|^{-q}$，$1<q<2$。只用二点极限，不要求四点共形。沿此列，即使不要求母尺度纪录，也有
$$
    \boxed{\qquad
         \liminf_R\ \sup_{1\le t\le R}
                       (t/R)^p t^4 N(t)>0
                                \qquad(p>0\text{ 任意固定}).\qquad}   \tag{1}
$$
$N(t)$ 为[单键法向读数](curl.md)。故取该文的 $\alpha,\gamma$，有
$$
       \liminf_R B_{\lfloor\log_2R\rfloor}>0 .                      \tag{2}
$$
特别地，若单位方圈有 $D(t)\lesssim t^{-6}$，则 $\liminf_R R^6D(R)>0$，而不需要所有格距都有同一二点极限。以下用整数 $R$，取整不影响结论。分母 $b_R$ 与[真整层磁词](heat.md)的 $a_R$ 可比，由二点盒和收敛即得。

## 短平均的角动量只看真空

记 $A$ 为真实平面一步正转移，$H=-\log A$，$P_u=\mathbf1_{H\le u}$，$D_*=h(H)$ 为[格步高端截断](../mirror/filter.md)，在 $[0,2\lambda]$ 上等于 $H$，在其余部分至少为 $2\lambda$，$\lambda>0$ 固定充分小。写 $\alpha_s=\operatorname{Ad}e^{is D_*}$。平面位置按 $x/R$ 计。取实光滑紧支 $\xi$，在零附近为一，在 $e_1$ 附近为零。取实光滑非负时间核 $g$，积分一，支在 $(-\epsilon,\epsilon)$，$\epsilon<1/8$ 稍后固定。置
$$
       Q_R=\sum_x \xi(x/R)N_x,\qquad
       K_R=P_\lambda\int g(t)\alpha_{Rt}(Q_R)\,dt\ P_\lambda ,
$$
$N_x$ 为真实单角转动生成元。下文只需要 $K_R$ 的真空范数及低能端的交换，不用标准柱曲率。

设 $M_R$ 是 (1) 中的上确界另加 $R^{-p}$。有
$$
              \|K_R\|\le C R^2,\qquad
                    \|K_R\Omega\|\le C_{g,p}\sqrt{M_R}.             \tag{3}
$$
首式用[单点角尾](../action/edge.md#结论)。为证第二式，先有
$$
                 E[j_0(0)j_0(t e_1)]\le
                            C_p M_R\,t^{-4}(R/t)^p
                                   \qquad (1\le t\le R).
$$
对左侧乘 $t^4(t/R)^p$ 取上确界，用[两次反射](../../ward/step.md#从平面绝对和到各向点态上界)及 $M_R$ 对法向的控制即得。这里只需回看较小的尺度。

对整数 $l\ge1$ 且 $l/R\le 2\lambda$ 有
$$
                 \|P_{l/R}N_x\Omega\|
                  \le C_p\sqrt{M_R}\,(l/R)^2 l^{p/2}.
$$
事实上按[真实单点角动量](../mirror/link.md#角动量)的恒等式，竖流一步核作用真空等于 $N_x\Omega$ 加四个横流的有界系数组合，允许一份模一相位。这个等式来自 $A=UVU/\lambda_0$ 的角积分，没有用该文有能量限制的面积估计。用 $s=\lfloor R/(8l)\rfloor$，投到该带的范数至多是乘 $A^s$ 后的范数的 $e^{1/8}$ 倍。后者的平方由 $N(2s+1)$ 或横向读数在 $2s$ 处给出。取 $\lambda$ 充分小使所用距离与 $R/l$ 可比，即得。对平面位置求和只付 $C R^2$。在 $P_\lambda$ 内按 $RH$ 分单位能带，$\alpha$ 平均作用真空只多 $\widehat g(\pm RH)$，任意次快降可抵消 $l^{2+p/2}$，给出 (3)。

## 可在低能端直接计算的交换

令 $Y_1=s^1_{(0,0)}$，$Y_2=s^2_{(0,R e_1)}$，$\widetilde Y_1=s^2_{(0,0)}$。以
$$
                 X(Y)=b_R^{-1}\int g(s)\alpha_{Rs}(Y)\,ds
$$
作短时间平均。缩小 $\epsilon,\lambda$ 后，对任意 $k$ 有
$$
 \begin{split}
       \|P_{\lambda/2}\big(i[K_R,X(Y_1)]+X(\widetilde Y_1)\big)
                                           P_{\lambda/2}\|&\le C_k R^{-k},\\
       \|P_{\lambda/2}[K_R,X(Y_2)]P_{\lambda/2}\|&\le C_k R^{-k}.       \tag{4}
 \end{split}
$$
这里用 $N_x=-\mathrm i\partial_{\theta_x}$ 的号。说明哪些局域性不需要柱曲率。按[只在角速度变化处出现导数 (4)](../mirror/clock.md#只在角速度变化处出现导数)，
$$
       P_{\lambda/2}[\alpha_{R(t-s)}(Q_R)-Q_R,Y]P_{\lambda/2}
$$
在 $|s|,|t|\le\epsilon$ 内是伸缩指数小。该步只用格步高端截断导数的短时间交换。确实 $i[Q_R,A]$ 只含 $\xi$ 的格差乘横键相位导数，均离两磁点至少 $cR$。对 $h(-\log A)$ 取差商，用该文 (3) 后作 Duhamel 积分即可。所引 (3) 的谱逼近和原图几何消去不用角流方差上界。因而在积分中若暂时撤去 $K_R$ 两侧的 $P_\lambda$，将两时间移去 $Rs$，便得到 (4)，用 $i[Q_R,Y_1]=-\widetilde Y_1$ 和 $[Q_R,Y_2]=0$。

投影撤去的误差由
$$
              \|(1-P_\lambda)X(Y)P_{\lambda/2}\|
                                         \le C_k R^{-k}
$$
及 $\|Q_R P_{\lambda/2}\|\le C R^2$ 控制。事实上 $D_*$ 的两带相距至少 $\lambda/2$，对时间核分部积分任意多次。若记高、低两侧的限制为 $D_+,D_-$，则 $D_+ Z-Z D_-$ 的求逆用 $\int_0^\infty e^{-uD_+}(\,\cdot\,)e^{uD_-}du$，代价至多 $2/\lambda$。$1/b_R$ 至多付 $O(R)$。这一证明也适用于任意两个固定小带间的留白，以及用 $H$ 代 $D_*$ 的平均。

## 在原格取两点的非零值

记 $X_i=X(Y_i)$。有
$$
          \|X_1 X_2\Omega\|+\|X_2 X_1\Omega\|\le C_g .
$$
用上段的带间估计，从真空起在第一步后留 $P_{\lambda/8}$、第二步后留 $P_{\lambda/4}$，全输出误差任意幂小。于是 $D_*$ 可换回 $H$，由[四个实时间磁槽的统一温和界](heat.md#结论)即得。此处只需热隙上界及实时间测试，未用四点极限的形状。类似地，
$$
 \lim_R \langle\Omega,X(\widetilde Y_1)X_2\Omega\rangle
             =\iint g(s)g(t)(1-(s-t)^2)^{-q/2}\,ds\,dt>0 ,
$$
因为两片始终严格类空，实时间边值由二点极限确定。

在真空读 $i[K_R,X_1 X_2]$，用 (4) 逐个穿过。中间的单磁态可先留 $P_{\lambda/2}$，误差由同一带间估计及 (3) 的多项式粗界消去。因此该读数的绝对值有正下界。另一方面其绝对值至多
$$
             \|K_R\Omega\|
                 \big(\|X_1 X_2\Omega\|+\|X_2 X_1\Omega\|\big).
$$
这证明 (1)。由单键法向读数不增，(1) 可取二幂距离并调整常数。取 $p=\alpha$，按[加权比较 (1)](curl.md#加权上确界)即得 (2)。

若 $d_n$ 有界，则 (2) 的峰在 $m=\lfloor\log_2 R\rfloor$ 的固定宽度邻域内。将给定格距列换成 $2^jR$，对每个固定 $j$ 均保持同一二点假设，改用 $2^{-jq/2}b_R$ 即可。前面的正下界与峰宽只依赖同一极限二点、幂上界和固定测试。取超过峰宽的一个固定 $j$，用 $D$ 不增退回到 $R$，得到所述最后一项。
