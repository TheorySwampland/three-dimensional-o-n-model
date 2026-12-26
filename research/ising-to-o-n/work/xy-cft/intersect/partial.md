# 多片分解同时控制每一份能量

**研究推导，待复核。** 沿用[多个分离区域](many.md)的 $m\ge2$ 个区域 $A_i$、未占区 $C$ 及真格点能量 $H$。在不要求压强平均的情形，把[两份部分和](../modular/partial.md)的能量控制加到[多片分解 (3)](many.md#多项局部和)的每个局部自伴算子上。

## 结论

存在 $0<\mu<\nu<1$，对任一 $\mu<\sigma<\nu$，可取 $c,\lambda,\kappa>0$ 和整个整数面上 $m$ 个有界自伴算子 $K_i$，满足
$$
 \boxed{\begin{split}
    &\operatorname{supp}K_i\subset A_i\cup C,\qquad
                        \|K_i\|\le e^{c R^\sigma},\\
    &\left\|P_\lambda\left(H-\sum_iK_i\right)P_\lambda\right\|
                                                \le e^{-R^\sigma},\\
    &-c P_\lambda(H+R^{-\kappa})P_\lambda
              \le P_\lambda K_i P_\lambda
                         \le c P_\lambda(H+R^{-\kappa})P_\lambda .
 \end{split}}                                                        \tag{1}
$$
可以对任意固定有限组几何取共同常数。只求一次固定分区的分解。各项在 $C$ 上的作用可以是任意的，不要求在不同分区之间相容。

## 共同的截止

按照[低能位移的次指数幂次](../modular/toeplitz.md#次指数的幂次)，取 $0<\mu<\nu<1$。记 $P=P_\lambda$，
$$
             G=\gamma R h_*(H),\qquad J=G+R^{1-\kappa},
$$
其中 $\gamma>0$ 固定充分小，$h_*$ 非负单调、Gevrey 阶 $1/\nu$，在零附近为恒等，在固定 $h_1$ 以上是常数 $d_*$。选 $h_1$ 充分小，使[固定原格的截止传播](../energy/frequency.md#改变高能谱)可另用一份较大的 Gevrey 截止 $h_0$，在 $[0,4h_1]$ 内为恒等，更高处不低于 $4h_1$，在末段恒常。所用任何内外矩形对在 $h_0(H)$ 下均有某个固定正比例时间 $vR$ 的 $O(e^{-cR^\nu})$ 交换界。$h_*$ 的尺度在此后可再缩小。各参数均只需应付有限多组内外几何。

先说明[多片一阶式 (1)](many.md#联合的一阶式)可将 $K$ 换成 $G$，误差改成 $O(e^{-cR^\nu})$。仅须在[低频替换 (4)](window.md#在两枚插入之间截去高频)中处理
$$
                        P_l Y[h_*(H),X-X_{f_b}]P_l
$$
的第二项变化。将 $h_*(H)$ 拆为 $d_*+(h_*(H)-d_*)$，右乘 $h_*(H)$ 或左乘常数的部分由该处第一项直接给出。剩余双谱乘子在输入能量 $s\le l$ 固定时为
$$
         g_s(\omega)=(h_*(s+\omega)-d_*) (1-f_b(\omega)).
$$
只需正频部分，取 $l<b/16$，则 $\omega\ge-l$ 中负频部分为零。将其在 $\omega<0$ 补零，支撑在 $[b/4,h_1]$。$g_s,\partial_s g_s$ 的 Fourier 一阶范数为固定次幂上界，且在 $|t|>vR$ 以外的尾为 $O(e^{-cR^\nu})$。确实先将正频侧的 $h_*(s+\omega)-d_*$ 乘以一枚固定 Gevrey 截断，在 $\omega\ge b/4$ 上不变、$\omega\le b/8$ 为零。用其 Fourier 的伸缩指数尾和[窗函数 (3)](window.md#一种紧支窗)作卷积即可，对 $s$ 导数同理。

现在用 $h_0(H)$ 演化 $X$ 再按 $g_s$ 滤波，记为 $B_s$。在 $P_l$ 的输入端，较大的谱截止不会改变此滤波，因为若 $g_s$ 不为零，输出只能在 $[0,2h_1]$。又 $P_l B_s=0$，故
$$
       P_l Y B_s P_l=P_l [Y,B_s] P_l=O(e^{-c R^\nu}) .
$$
可将任何一端作为矩形外部并带辅助，若 $X$ 在外侧，把实时间演化移至 $Y$ 后用相反时间即可。对 $\partial_sB_s$ 同理。按[能量带积分 (7)](../energy/frequency.md#过渡段的单向传播)恢复实际输入谱参数。乘上 $\gamma R$ 只须略减指数常数。这就完成替换。其它步骤仍可用[逐次改变宽度](window.md#按照乘积次序选择宽度)的低能窗，此时先取 $2mw+\lambda$ 落在 $h_*$ 的恒等段。最后[联合放大](many.md#联合的一阶式)中每次核展开的秩费用及首段核范数至多为 $e^{O(R^\mu)}$，见[严格幂次 (3)](../modular/toeplitz.md#次指数的幂次)，故仍有 $O(e^{-cR^\nu})$ 的完全有界误差。

## 多份对偶向量

对 $D_i=P D_i P$ 自伴迹类算子，置
$$
         T=\sum_{i=2}^m \|J^{1/2}(D_i-D_1)J^{1/2}\|_1,\qquad
         s=\sum_{i=1}^m \|\operatorname{Tr}_{A_{\widehat i}}D_i\|_1 .
$$
将要证明
$$
           |\operatorname{Tr}G D_1|
          \le cT+ e^{-2R^\sigma}\sum_i\|D_i\|_1+ e^{c R^\sigma}s .     \tag{2}
$$
归一化 $\sum_i\|D_i\|_1=1$ 后，若 $s\ge e^{-c_0 R^\sigma}$ 只需调大常数。以下 $c_0$ 可取任意大的固定数。

令 $\eta=e^{-10R^\sigma}$，取
$$
         S=\sum_{i=2}^m J^{-1/2}
                    |J^{1/2}(D_i-D_1)J^{1/2}| J^{-1/2}
                       +\eta\sum_i |D_i| .
$$
由[共同纯化 (3)](../modular/partial.md#加权的对偶估计)，在同一辅助 $Z$ 上可取 $P$ 内向量 $\Psi,\Xi_i$ 满足
$$
 \begin{gathered}
       \operatorname{Tr}_Z|\Psi\rangle\langle\Psi|=S,\qquad
       \operatorname{Tr}_Z|\Psi\rangle\langle\Xi_i|=D_i,\qquad
                        \|\Xi_i\|\le\eta^{-1/2},\\
       \|J^{1/2}\Psi\|^2\le T+cR\eta,\qquad
       \sum_{i=2}^m\|J^{1/2}(\Xi_1-\Xi_i)\|^2\le T.
 \end{gathered}                                                       \tag{3}
$$
事实上用 $\Psi=S^{1/2}$，$\Xi_i^*=S^{-1/2}D_i$ 的最小范数解，对每个差使用定义 $S$ 中的对应非负项即可。

写 $\Lambda_i(L)=P X_{\widehat i}G X_i P$，按上节对 $L=\prod X_j$ 作正规延拓，含辅助标号。令 $\ell_i(L)=\langle\Xi_i,\Lambda_i(L)\Psi\rangle$。对 $E_i\in\mathcal B(A_{\widehat i} Z)$，
$$
            |\ell_i(E_iL)|\le e^{cR^\mu}
                      \|E_i^*\Xi_i\|\,\|\Psi\|\,\|L\| .
$$
这是[单侧核性的混态界](../modular/balance.md#近似边缘的两个检验)，去掉标量后用 $P_{h_1}$ 的核性。将 $A_i$ 与其余各片的并看成一对，两者至少一方有界。$\Psi,\Xi_i$ 在 $A_{\widehat i}Z$ 上的边缘保真度为 $\|\operatorname{Tr}_{A_{\widehat i}}D_i\|_1$。按[一份共同检验](../modular/partial.md#两个不同的消去向量)，在 $UZ$ 上有一个投影 $\Pi$ 满足
$$
       \|(1-\Pi)\Psi\|+\sum_i\big(\|\Pi\Xi_i\|+|\ell_i(\Pi)|\big)
                       \le e^{c_1 R^\sigma}s^{1/8}.                  \tag{4}
$$
具体用 $\Psi$ 的限制与所有 $\Xi_i$ 的限制加上 $\sum_i|\ell_i|$ 作二元检验。各项总质量至多 $e^{cR^\sigma}$，有限次相加仍有相同形状。

在 $\Xi_1,\Psi$ 间对上节的一阶式代入 $L=\Pi$。由 (4)，$G\Pi$ 项给 $\operatorname{Tr}D_1G$，$\Pi G$ 项可删。每个交叉项减去 $\ell_i(\Pi)$，得
$$
          \operatorname{Tr}D_1 G
                =\sum_{i=2}^m\langle\Xi_1-\Xi_i,\Lambda_i(\Pi)\Psi\rangle
                    + O(e^{c_2R^\sigma}s^{1/8}+e^{-c_3R^\nu}).
$$
对每项按第 $i$ 个矩形分隔使用[单投影导数 (1)](../modular/fejer.md#断言)。若 $A_i$ 在内侧，$\Lambda_i(\Pi)$ 正是其中的 $D_\Pi$。若 $A_i$ 在外侧，所得为 $D_\Pi^*$，由该文 (6) 以 $GP\Pi P+P\Pi PG-D_\Pi$ 代换。这里 $G\Pi$ 的主项夹在 $\Xi_1-\Xi_i,\Psi$ 间，直接由两端的 $J^{1/2}$ 能量界控制，其余误差由 (4) 控制。于是按 (3) 及有限次 Cauchy 不等式，右侧模至多
$$
                    c T+cR\eta+O(e^{c_4 R^\sigma}s^{1/8}
                                                       +e^{-c_5R^\nu}).
$$
取 $c_0$ 充分大即得 (2)。

## 同时取各项

在 $P$ 内 $m$ 份自伴算子的乘积空间中考虑
$$
 \left(P L_1 P+\sum_{i=2}^m Z_i,\quad
                 P L_2 P-Z_2,\ \ldots,\ P L_m P-Z_m\right)
$$
其中 $L_i$ 自伴，支在 $A_i\cup C$，范数至多 $e^{c R^\sigma}$，$-c P J P\le Z_i\le c P J P$。每个坐标再加半径 $e^{-2R^\sigma}$ 的自伴球。这是超弱紧凸集，对 $(D_i)$ 的支撑函数正是 (2) 右端，故含 $(PGP,0,\ldots,0)$。于是 $\sum_i P L_i P$ 与 $PGP$ 相差至多 $m e^{-2R^\sigma}$。每个 $i>1$ 的压缩与 $Z_i$ 相差至多 $e^{-2R^\sigma}$，第一份由总和也有 $O(J)$ 双侧界。除以 $\gamma R$ 即得 (1)。
