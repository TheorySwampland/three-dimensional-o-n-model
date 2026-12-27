# 省去中央字母后所有能级的实矩提升

**研究推导，待复核。** 在[真实固定通道](step.md#只用固定概率通道)和[匹配后验](matched.md)的共形聚点片上工作。采用[固定字母的磁场实现和读数 $J_\lambda$](../modulus/label.md)及[反向预测](reverse.md)的记号。粗通道从设计时就不读取正中央的一枚细字母。由此在反向预测中产生整座未读的中心盒。以下给出这一改动与匹配菜单的相容性，并把径向能量读数提升成各实矩空间中的真特征测试。对任意固定的有限代数，再得到相同秩的正式标记。

## 改动一枚输入

在 R6 的固定公式 (10) 中，把 $J_b$ 内正中央 $j=0$ 的标记替换成零。其余权重、理想表、主窗和全部辅助定标窗保持原样。$b$ 仍取奇数。两色内部及空间立方等变性不变。固定其余参数后，该改动对输出概率的影响一致为 $O(b^{h_0-3})$，由有界一阶导数得到。

需要同时保留两表的收缩。给定真角，先只看传入主窗和辅助窗的标记**条件均值**。对两份输入核，删除项之差的二阶范数至多 $C b^{h_0-3}d_R(W,W')$，故[R6 的主项差和余项差](step.md#磁腿与长块平均)可在比较实际输入之前把这一项直接列入余项。严格地说，真条件均值原写作 $\lambda_b lH+\lambda_b E(W)$，保留同一 $l,H$，只将 $E(W)$ 减去删除项除以 $\lambda_b$。此处 $\lambda_b=b^{h_0-h}\in[1/2,2]$ 是该文的幅度比，$h$ 是当前基场的磁维数。中心化私有噪声的一阶和二阶费用仍按[逐位替换](step.md#随机字母的误差也按表差计费)计算，少读一位只删去该位的费用。这样单份近表和两份收缩的上盖都只改变趋零项。全格和删边图的[实际局部近表 (9)](matched.md#真实盒内定标)也只多付上述一致改动。固定 $b$ 时一次留足这些余量。R6、[匹配分隔与逐阶估计](matched.md)、[形式 DLR](formal.md)及[分阶实矩](graded.md)由此均可用于这个新通道。以下全用同一新通道的固定字母律 $q$。

按[磁场上的固定核 (1)](../modulus/label.md#在真磁场上实现固定字母)，令 $A$ 是给定磁场后逐格条件独立的字母。$Y$ 是用新通道得到的上一级表。各层的联合律有这一实现，且给定磁场后，任意第 $t$ 层的条件核由初始表先按实际通道迭代 $t$ 次而得。特别地，不仅第 $t$ 层根字母，**该层全部字母**都不使用初始表的 $J_{b^{t-1}}$。其它粗块的树与根的树不交，根树又已在最后一步删去整个中央子树。

## 实部的二阶估计

令 $\mathcal S_\infty=\bigcap_{1<p<\infty}\mathcal S_p$，下标 $\infty$ 在本页表示全部有限矩，不要求上确界有界。用[各阶空间](graded.md#按阶的空间)的 $|F|_{p,m}$。这是 Fréchet 代数。$D$ 是共形基场的径向能量算子。对任意本征值 $\lambda$ 记 $E_\lambda$ 为相应实空间，$\rho_\lambda=b^{-\lambda}$。有界能带有限维。沿用[局部测试的能量读数 (3)、(4)](../modulus/label.md#从一格字母读到全部有限能带)，
$$
     J_\lambda\mathcal L=\rho_\lambda J_\lambda,\qquad
       \bigoplus_{\lambda\le B} J_\lambda\text{ 在柱函数上满射}.   \tag{1}
$$
这里 $\mathcal L F(Y)=E[F(A)\mid Y]$。满射在柱函数上成立，因有限维、先在加权均方空间中满射、柱函数稠密。真空读数是 $qF$。记 $\mathcal N_B$ 为全部 $\lambda\le B$ 的 $J_\lambda$ 的共同核。

先列明[中央留空的二阶估计](../modulus/hole.md)所需的版本。对 $F\in\mathcal N_B$，任意 $m$ 有
$$
                  |\mathcal L^t F|_{2,m}
                       \le C_{B,m} b^{-Bt}|F|_{2,M(B,m)} .        \tag{2}
$$
这里指数只取到 $B$，$B$ 不必是本征值。说明其来源。先令 $F$ 支在 $B_r$ 且 $J_{\le B}F=0$。与任何第 $t$ 层的有限柱单位二阶测试配对时，后者只用距根至少 $c b^{t-1}$ 的初始字母。当这段距离超过足够大的 $C(1+r)$，给定真磁场后两端私有数独立，故可将两边各自换成真磁场的条件均值。内端的球面读数在能量 $B$ 及以下为零，故[同心球压缩](../stress/radial.md#两个任意径向态的分离配对)给
$$
                \|\mathcal L^t F\|_2
                      \le C_B (1+r)^B b^{-Bt}\|F\|_2 .           \tag{3}
$$
较小距离用收缩性。加权层范数时，在 $n\le C'_B((1+r)^3+t)$ 用 (3)，以后用[真实层尾 (5)](reverse.md#固定输入的空间层尾)及柱函数的上确界代价。前段按 $t$ 多出多项式，可在 (3) 先把 $B$ 换成高于 $B$ 而不遇新能量的数，再吸收。最后把一般输入逐层展开，对每层减去一份固定柱右逆作用在该层的 $J_{\le B}$ 上。总减量为零，单层费用至多多付 $(1+r)^B$ 的固定倍，支撑半宽至多增加固定值。即得 (2)。

## 固定能级在全部有限矩中的同一个代表

对 $p>2$，先在 (3) 以 $\|\mathcal L^t F\|_{2p}\le\|F\|_{2p}$ 插值，得到
$$
                \|\mathcal L^t F\|_p
                     \le C_{B,p}(1+r)^B b^{-Bt/(p-1)}
                                                    \|F\|_{2p}.
$$
用[任意固定矩的空间尾](graded.md#反向指数收敛保留)及同一分层证明，对 $F\in\mathcal N_B$ 有
$$
              |\mathcal L^t F|_{p,m}\le
               C_{B,p,m} b^{-B t/(p-1)} |F|_{2p,M(B,p,m)} .        \tag{4}
$$
同样先在能量空隙内多取一点再吸收 $t$ 的幂。固定减去的柱函数由 $J_{\le B}$ 的连续性控制。$p\le2$ 用 (2) 即可。

固定一层 $\lambda$ 和 $u\in E_\lambda$。对 $B\ge\lambda$ 选一枚柱函数 $F_B$，使 $J_\lambda F_B=u$，其余不超过 $B$ 的读数全为零。由 (1)，
$$
                (\rho_\lambda^{-1}\mathcal L-1)F_B\in\mathcal N_B.
$$
故 $\rho_\lambda^{-t}\mathcal L^t F_B$ 在 $\mathcal S_2$ 收敛，证明时对相邻两项的差使用 (2) 及能量空隙，若 $B=\lambda$ 亦然。所有这样的 $B,F_B$ 给同一个极限，因两份之差属于 $\mathcal N_\lambda$。对给定的 $p>2$，**先选更高的 $B>(p-1)\lambda$**，由 (4) 同一列在 $\mathcal S_p$ 中也收敛。其二阶极限已唯一。于是有同一个线性映射
$$
       j_\lambda:E_\lambda\longrightarrow\mathcal S_\infty,\qquad
       \mathcal L j_\lambda=\rho_\lambda j_\lambda,\qquad
       J_\mu j_\lambda=\mathbf1_{\{\mu=\lambda\}}\,1_{E_\lambda} .
                                                                    \tag{5}
$$
最后一式在不同空间间按零映射理解。任何能量都可先在某个 $B$ 以下比较。该映射唯一，因 $\mathcal N_\lambda$ 上的二阶余项严格快于 $\rho_\lambda^t$。

对任意固定的 $B$，记 $\lambda_+$ 是大于 $B$ 的下一能量，如无则取无穷。给 $B<D'<\lambda_+$，任意 $p,m$，取充分大的 $C>(p+1)D'$，先减去到 $C$ 为止的 (5)，再对剩余部分用 (4)。$B$ 至 $C$ 之间只有有限个已知的本征项。故
$$
 \left|\mathcal L^t F-
       \sum_{\lambda\le B}\rho_\lambda^t j_\lambda J_\lambda F\right|_{p,m}
                \le C' b^{-D't}|F|_{p',m'} .                      \tag{6}
$$
右边允许换成某个较高的有限矩和多项式层权。因而高阶实矩并不减少每个指定截止的可用谱隙。

## 驻定有限代数的标记

取[有限代数的形式后验](formal.md#输入的精确意义)，现在假定每个正阶局部势在 $\mathcal S_\infty$ 中。由[混合算子的多项式损失 (5)](graded.md#有限阶混合算子)它给出 $\mathcal S_\infty\otimes\mathcal A$ 上的连续算子 $\mathscr L$。先复化；实系数时最后取实部。由 (6) 可以在任意 $z\ne0,\ z\notin\{\rho_\lambda\}$ 处取连续逆 $R(z)=(z-\mathcal L)^{-1}$。具体对 $|z|>b^{-D'}$，在前 $B$ 层用 $(z-\rho_\lambda)^{-1}j_\lambda J_\lambda$，在余下空间用 $\sum_{t\ge0} z^{-t-1}\mathcal L^t$。在每个所需输出范数中对紧子域一致收敛，只多用某个固定输入范数。不同截止 由逆的唯一性相容。因此
$$
       \mathscr R(z)=R(z)\sum_{k=0}^{N}
                         \big((\mathscr L-\mathcal L)R(z)\big)^k
$$
给出形式逆，$\mathfrak n^{N+1}=0$。每圈积分可在各输出范数中计算。以小正向圆圈只围住 $\rho_\lambda$，定义
$$
        \mathscr P_\lambda=\frac1{2\pi i}\oint\mathscr R(z)\,dz,\qquad
        \mathscr j_\lambda=\mathscr P_\lambda j_\lambda
                         (J_\lambda\mathscr P_\lambda j_\lambda)^{-1}.
$$
形式逆的两点预解恒等式在两个嵌套圆上积分，给 $\mathscr P_\lambda^2=\mathscr P_\lambda$，且与 $\mathscr L$ 交换。模 $\mathfrak n$ 是 $j_\lambda J_\lambda$，所以右侧有限矩阵可逆。$\mathscr j_\lambda J_\lambda$ 在 $\mathscr P_\lambda$ 的像上为恒等。事实上其差是该像上的幂等算子，模 $\mathfrak n$ 为零，逐次升阶后必为零。故有
$$
 \boxed{\quad
       \mathscr L\mathscr j_\lambda
         = b^{-\lambda}\mathscr j_\lambda U_\lambda,\qquad
    U_\lambda=b^\lambda J_\lambda\mathscr L\mathscr j_\lambda
                   =\exp((\log b)N_\lambda).
       \quad}                                                     \tag{7}
$$
$N_\lambda$ 的常数项为零，由有限对数定义。所有公式随代数截断相容。若插入保持各空间立方及内部带符号置换对称，(7) 也保持。最低磁层仅有两色，故 $N_h$ 是标量矩阵。能量三可先保留其整个有限空间，按相同有限对称投影再限制。

**范围。** 这里的真特征测试和正规提升属于反向预测；它们已给出[磁词校准所需的单个标签倍率](../weakform/axis.md#两类标签)。还要从多个相距很远的标签制得连续的混合核，并把真实尺度步的切向同相应标记联系起来。尤其 $\mathscr L$ 的谱不能直接替代相对切图中前向更新的导数谱。
