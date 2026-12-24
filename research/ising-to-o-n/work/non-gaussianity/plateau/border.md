# 紧支 Laplace 插入与任意单个外点

**研究推导，待复核。** 三维最近邻铁磁单位球面，固定有限 $N\ge2$，取[周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$ 的平移不变态，先送偶周期盒的热力学极限。这里不需要 W、二荷纪录或二点振幅下界。用[整层转移](planar.md#一个带间隙的插入算子)，当中间插入本身是紧支 Laplace 时，改用有号高斯支配控制高次矩。

## 结论

第一轴为时间，关于 $x_1=0$ 的反射记为 $\vartheta$，兼取复共轭。$L=-\Delta_{\rm lat}$，$R=2^j$。固定 $0<c<1<C$，给实势 $\phi$ 及任意实位置表 $p$，满足
$$
 \begin{gathered}
   \|\phi\|_\infty\le C,\qquad R^2\|L\phi\|_\infty\le C,\qquad
   \|p\|_1\le1,\\
   \operatorname{supp}\phi,\operatorname{supp}p
         \subset\{x: x_1\ge cR,\ |x|\le CR\},\\
   \min_{x\in\operatorname{supp}p}x_1
        \ \ge\ \max_{y\in\operatorname{supp}\phi}y_1+cR.
 \end{gathered}
$$
空窗时结论平凡。特别可取 $p$ 为一个任意格点。以实际自旋实色 $X,Y$ 记
$$
             P=\sqrt R\,X_p,\qquad
             F=R^{-1/2}Y_{L\phi}.
$$
允许两色相同。令 $G(x)=\langle X_0 X_x\rangle$，取固定充分小的 $c_0>0$，充分大的 $C_0$，置
$$
 \begin{gathered}
     e_R=R^{-1}+\sqrt{R^5 L^2 G(\lfloor c_0R\rfloor e_1)},\\
     f_R(i)=C_0 R^{-5/2}\mathbf1_{\{|i|\le C_0R\}},\qquad
     d_R=G(f_R,f_R)^2-\tfrac13\langle X_{f_R}^4\rangle .
 \end{gathered}
$$
则
$$
       \boxed{\quad
          0\le\langle PF\,\vartheta(PF)\rangle
                  \lesssim e_R^2+d_R .
       \quad}                                                       \tag{1}
$$
由[二点反射能量](../summable/laplacian.md#结论)和[体积窗的四阶和](../summable/window.md#结论)，在上述所有窗上取上确界后，仍对二进尺度可和。固定的复色线性组合也可用，例如 $P=\sqrt R\,z_p$，$z=s^1+\mathrm i s^2$。这是反射半范数的三角不等式。

## 外点写成体积窗和小反射向量

取三维格点 Green 核 $K=L^{-1}\delta_0$。令 $\chi_R$ 为等于一于 $|x|\le cR/32$、支于 $|x|\le cR/16$ 的固定缩放光滑截断，取
$$
             \psi_R=\chi_R K,\qquad \rho_R=\delta_0-L\psi_R .
$$
则 $\|\psi_R\|_1\lesssim R^2$，$\|\rho_R\|_\infty\lesssim R^{-3}$，$\rho_R$ 支在 $|x|\le cR/8$。确实 $|K(x)|\lesssim(1+|x|)^{-1}$，最近邻一阶差分为 $O((1+|x|)^{-2})$，配合乘积差分即得。这两个核界也可在 Fourier 环面将 $1/(2\sum_i(1-\cos k_i))$ 在零点附近按 $|k|\asymp a$ 二进分割。在一块上乘 $m=0,1$ 枚差分因子后，缩放再分部积分四次，贡献至多 $C a^{1+m}(1+a|x|)^{-4}$，求和即可。

写
$$
           P=P_0+P_1,\qquad
     P_0=\sqrt R\,X_{p*\rho_R},\qquad
     P_1=\sqrt R\,X_{L(p*\psi_R)} .
$$
$P_0$ 是被 $f_R$ 覆盖的体积窗。$P_1$ 的格点总绝对权至多 $C\sqrt R$，故 $|P_1|\lesssim\sqrt R$。在 $P$ 和 $\phi$ 之间选一张整面 $x_1=l$，到 $\phi$ 及 $p*\psi_R$ 的时间距离都至少 $cR/4$。记 $u$ 为给定该层自旋对 $P_1$ 的预测，则
$$
               \|u\|_2\lesssim e_R .
$$
反射后把两个 $L$ 移到二点上，按[轴向能量界](../summable/laplacian.md#离开原点的界)，跨间隙的 $L^2G$ 至多为 $C R^{-5}e_R^2$，两端的势各付 $O(R^{5/2})$。

## 紧支 Laplace 的高次矩

令 $A$ 是由第 $l$ 层到第零层的插入算子，即在带内乘 $F$ 后给定第零层取期望。由整层 Markov 性，
$$
          \langle P_1F\,\vartheta(P_1F)\rangle=\|Au\|_2^2 .
$$
这里 $A$ 对每个固定的 $R$ 都有界。任一整数 $n\ge1$，
$$
       \|Au\|_2\le\|u\|_2^{1-1/n}
                    \langle u,(A^*A)^n u\rangle^{1/(2n)} .
$$
右边高次项复原成 $2n$ 份平移或镜像后的 $F_a$ 及两外端的 $P_1$。用两外端的确定上界，得到
$$
 \begin{aligned}
      \langle u,(A^*A)^n u\rangle
           &\le C R\,\mathbb E\prod_{a=1}^{2n}|F_a|\\
           &\le C R\sum_{\sigma\in\{-1,1\}^{2n}}
                       \mathbb E\exp\!\left(\sum_a\sigma_a F_a\right)
            \le C R\, C_1^{\,2n} .                                 \tag{2}
 \end{aligned}
$$
末步用[全格有号高斯支配](../../continuity/ergodic.md#一任何平移不变态的高斯支配)。各 $F_a$ 的势 $R^{-1/2}\phi_a$ 在各自带内，离两侧边界都有正比例间隙。因而
$$
       \frac1R\left\langle
           \sum_a\sigma_a\phi_a,\ L\sum_a\sigma_a\phi_a
                    \right\rangle_{\ell^2}
               =\frac1R\sum_a\langle\phi_a,L\phi_a\rangle_{\ell^2}
               \lesssim n .
$$
有号时的这一消去不需要对远带之间的绝对二点求和。取 $n=\lceil\log(2R)\rceil$，用 $e_R\ge1/R$，有
$$
                        \|Au\|_2\lesssim e_R .
$$
实际上在固定 $R$ 可直接令 $n\to\infty$。对任意有界层函数 $h$，(2) 的同一证明把 $C R$ 换成 $\|h\|_\infty^2$。令 $n\to\infty$ 后由有界函数稠密得到 $\|A\|_{\rm op}\le C_1$。同一结论允许带内同时插入固定多枚紧支 Laplace 窗，诸势彼此可重合，因单个带的总 Dirichlet 能量仍一致有界。

## 平滑项

$\langle P_0F\,\vartheta(P_0F)\rangle$ 的四阶累积量由[四窗界 (1)](../summable/average.md#两对变量的正性)至多为 $C d_R$。各二点乘积为 $O(e_R^2)$。确实两枚 $F$ 的跨面配对付 $e_R^2$，与 $P_0$ 的任一次配对付 $e_R$，无论是否跨面，因 $P_0$ 和 $F$ 的支撑之间有间隙，可用相应中间面的反射 Cauchy。$P_0$ 的普通二阶范数一致有界，$F$ 在所需镜面上的反射范数为 $O(e_R)$，证明同外点的 $u$。将平滑项和高次矩上界放回反射半范数的三角不等式即得 (1)。

(1) 中的单个外点可与另一侧不同的外点、窗和颜色作反射 Cauchy。若在同一侧改用两枚同点外腿，$R z_p^2$，需控制的是 $\|A\,\mathbb E[R z_p^2\mid x_1=l]\|_2$。算子范数界可以传递已有的小反射误差，尚未给出两枚外腿同时平滑时所需的这种误差。
