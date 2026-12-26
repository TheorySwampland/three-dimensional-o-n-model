# 内部符号簇的偏置与总磁权

**研究推导，待复核。** 取[补偿双层图](approach.md#参数)的条件，固定有限 $N\ge3$，零场三维最近邻球面，在偶周期磁化率端点先取该温度的偶周期热力学极限。沿 W 和可积二荷纪录，取 $1<\rho<3/2$ 为纪录指数。在[逐胞投影](../harmonic/cell.md#低空间模式与一层内部的符号簇)所用的双层图 $Q$ 中保留 $q_*-q\ge\vartheta s$，但这里只需 $s=1-q\ge\tau$，$\epsilon=\sqrt{\tau/s}$。第一轴是补偿场方向，$|h|\eta\le L$。固定横轴 $a$，本文省略该分量的上标，$X=\sqrt s\,Y^a,\ X'=\sqrt s\,(Y')^a$，并记
$$
                     r=s+\epsilon,\qquad P=I-vv^{\mathsf T}.
$$

## 结论

按[第二层内部的 FK 开边](../harmonic/cell.md#低空间模式与一层内部的符号簇)取簇 $C$。其非负列为 $w_C=|X'|\mathbf1_C$，簇号为 $\sigma_C$，故 $X'=\sum_C \sigma_C w_C$。记
$$
     a_C=v^{\mathsf T}w_C,\qquad
     x_C=X^{\mathsf T} w_C,\qquad t_C=\tanh((q/s)x_C).
$$
给定第一层、第二层除本轴符号外的资料及内部开边时，各簇号条件独立，均值为 $t_C$。用 $\|\cdot\|_p$ 表在 $Q$ 及附加随机数下的矩范数。

对任一确定非负空间列 $g$，记 $\kappa_g^2=g^{\mathsf T} K g$，其中 $K$ 为起始单层归一二点。则每个固定 $1\le p<\infty$ 有
$$
 \boxed{\quad
    \left\|\sum_C\min\left(\frac{(g^{\mathsf T}w_C)^2}{s\kappa_g},
                                    g^{\mathsf T}w_C\right)\right\|_p
       +\left\|\sum_C |t_C|g^{\mathsf T}w_C\right\|_p
                              \lesssim_p\kappa_g .
        \quad}                                                      \tag{1}
$$
若 $g=0$ 两项取零。尤其
$$
   \left\|\sum_{a_C\ge s}a_C\right\|_p\lesssim_p1,\qquad
               \left\|\sum_{a_C<s}a_C^2\right\|_p\lesssim_p s .
$$
置 $\mathcal C_\ell=\{C:a_C\ge \ell s\}$，$0<\ell\le1$。可取仅依赖 $\rho$ 的 $c>0$，使
$$
 \boxed{\quad
       \mathbb E_Q\left|\sum_{C\in\mathcal C_\ell}
                              \sigma_C\langle P X,w_C\rangle\right|
                            \lesssim \ell^{-1} r^c.
         \quad}                                                     \tag{2}
$$
将 $\mathcal C_\ell$ 换成第二层自旋及内部开边所选的任意子集仍然成立。若选择不读簇号，(2) 也允许把 $\sigma_C$ 换为 $t_C$。因此在整个 $\tau\ll s\ll1$ 段，按主模质量较大的簇都不会贡献横轴余迹。取 $\ell=r^{c/2}$ 后尚需处理 $a_C<s r^{c/2}$ 的部分。

## 参考律中的符号

$\mu$ 为起始单层加 $h\cdot M$ 的概率，$\mu^{\otimes2}$ 也加同一内部 FK 开边。给定第二层去符号资料和这些开边后，参考律的第二层簇号是独立公正符号。归一 $\kappa_g=1$。记
$$
                  B_g=s\sum_C\log\cosh(g^{\mathsf T}w_C/s).
$$
按参考律积分有
$$
    \mathbb E_{\mu^{\otimes2}} e^{B_g/s}
        =\mathbb E_{\mu}\exp(Y_g^a/\sqrt s)\le e^{C/s} .
$$
最后用非负横轴的次高斯及[单层磁核比较](../harmonic/strong.md#一张有限图上的比较)。回到 $Q$，密度至多为 $\exp(qZ/s)$，$Z$ 是[补偿场的全轴中心重叠](approach.md#参数)，分母至少一由两份同律的磁矩平方和。$Z$ 有统一小指数矩，故
$$
               Q(B_g>l)\le C e^{-c l}+e^{(C-l/2)/s}.
$$
这给 $B_g$ 的全部固定矩。实际上对至多 $e^{C_0/s}$ 个预给的 $g$，可先取最大值，因只需对右边第二项作并集。用 $\log\cosh b\gtrsim\min(b^2,|b|)$ 得 (1) 第一项。

又 $s\sum_C t_C^2\le q\sum_C t_C x_C$，右边为 $q X^{\mathsf T} X'$ 在读簇号前的条件均值，故也有全部固定矩。用 $|u b|\le\log\cosh b+u^2$ 对 $|u|\le1$，得 (1) 第二项。该不等式可由 $\log\cosh$ 的凸共轭 $\sum_{k\ge1} u^{2k}/((2k-1)2k)\le(\log2)u^2$ 直接看出。

## 自选列的包络

取 $W_\ell=\sum_{C\in\mathcal C_\ell}w_C$。因 $s\ell^2|\mathcal C_\ell|\lesssim B_v$，同一凸共轭不等式给出
$$
              \|\langle g,W_\ell\rangle\|_p
                         \lesssim_p \ell^{-1}\kappa_g
                              \qquad(g\ge0).
$$
下面只用这个不等式。设 $0\le w\le\ell W_\ell$ 任意，故
$$
              \|\langle g,w\rangle\|_p\lesssim_p\kappa_g
                                  \qquad(g\ge0).                   \tag{3}
$$
同样允许 $w=\sum_C \gamma_C w_C$，条件改为 $0\le\gamma_C\le1$、$s\sum_C\gamma_C^2$ 有统一的全部固定矩。这一步选择可读两层，但下面使用自适应比较时只能读第二层和独立随机数。

取尺度 $1/R\le t\le1$，用 $O(t^{-3})$ 个边长 $O(tR)$ 的盒覆盖所有距离至多 $tR$ 的点对，取 $g$ 为盒内的 $v$，则 $\kappa_g^2\lesssim t^{6-\rho}$。于是
$$
       \left\|\sum_{d_{ij}\le tR}w_i w_j v_i v_j\right\|_p
                                            \lesssim_p t^{3-\rho},
   \qquad d_{ij}=(1\vee |i-j|_\infty)\wedge R.                      \tag{4}
$$
在 $t=1$ 直接用全窗。由 $K_{ij}\le C v_i v_j(R/d_{ij})^\rho$ 按二进档相加，得到 $\|K(w,w)\|_p\lesssim_p1$。另有
$$
              \|\mathbb E_Q w w^{\mathsf T}\|_{\rm F}\lesssim1 .
$$
事实上以 $G=\mathbb E_Q w w^{\mathsf T}$ 代 (3) 的二次型测试，合法性来自其非负列的外积分解，得到 $\|G\|_{\rm F}^2\lesssim\operatorname{tr}(GK)$。

取尺度 $0<\delta<1$，用[逐胞投影](../harmonic/cell.md#低空间模式与一层内部的符号簇) $F$，置 $D=I-F$，胞边长小于一时用单点胞。由 (3) 对每胞归一化的 $v$ 和 $F$ 保非负，
$$
       \big\|\,\|Fw\|^2\big\|_p\lesssim_p\operatorname{tr}(FK)
                         \lesssim \delta^{-\rho},\qquad
       \|K(Fw,Fw)\|_p\lesssim_p 1 .
$$
后一项重复 (4)，因距离 $\gtrsim\delta R$ 的档在 $F$ 平均后只需把距离上界放大固定倍，而 $FKF$ 在近档总共至多 $C\delta^{-\rho}v_i v_j$。单点胞时直接用 $K$。若 $D\ne0$，由[双差分 (9)](../harmonic/cell.md#在核的两个变量上同时取差分)及 (4)，
$$
    \|K(Dw,Dw)\|_p\lesssim_p
       \sum_{t\text{ 二进档}}\min(1,\delta^2/t^2)t^{3-2\rho}
                         \lesssim\delta^{3-2\rho}.                   \tag{5}
$$
取 $T$ 为 $\mu$ 的横轴二点。因 $T$ 与 $K$ 的二范数差为 $O(\tau^\zeta)$，见[原单层速度 (5)–(7)](../harmonic/strong.md#两次正分解)，$\zeta>0$ 依赖 $\rho$。与 $D G D$ 取迹乘积，得到
$$
                   \mathbb E_Q T(Dw,Dw)
                      \lesssim \delta^{3-2\rho}+\tau^\zeta .        \tag{6}
$$
同时 $T(Dw,Dw)\le2T(w,w)+2T(Fw,Fw)$，右侧由 $K$ 的相同量控制，因此左边读数还有统一的全部固定矩。

## 应用于大簇

若 (3) 中的 $w$ 非负且只读第二层及独立随机数，取 $\delta=r^\theta$，$\theta>0$ 充分小，只需处理 $r$ 小的情形。用[逐胞投影 (4)](../harmonic/cell.md#低空间模式与一层内部的符号簇)得
$$
        \mathbb E_Q|\langle F P X,w\rangle|
                    \lesssim \delta^{-\rho/2}
                           \sqrt{s\delta^{-\rho}+\epsilon} .
$$
该处 (4) 的证明只用[有号投影 (1)](../harmonic/center.md#结论)，允许整个 $s\ge\tau$ 范围。再用[式 (7) 前的条件估计](../harmonic/cell.md#扣掉每胞的局部投影)于单列 $w$，
$$
       \mathbb E_Q\langle X,D w\rangle^2
          \lesssim \mathbb E_Q U_*
              \left(T(Dw,Dw)+(\epsilon\delta^{-3})^{2/3}
                             [K(w,w)+K(Fw,Fw)]\right) .
$$
这里的条件估计只需 $\epsilon\delta^{-3}\le1$。$U_*$ 的所有固定矩有界。(6) 的量先与二次矩界插值，再用 Cauchy，故上述两界均为 $O(r^c)$，缩小 $c>0$ 即可。

以 $w=\ell\sum_{C\in\mathcal C_\ell}\sigma_C w_C$ 的正负部分分别应用，恢复 (2)。同理可只留所选子集。若选择不读簇号，则给定相应资料后可将符号换为条件均值，用 Jensen 即得。注意 (3) 虽对 $\gamma_C=|t_C|$ 可用，$t_C$ 本身却不能作为只读第二层的系数直接套入本节条件估计。
