# 任意有限点的低能约化及其辅助空间

**研究推导，待复核。** 三维自由 XY 在 $\beta_\chi$。下述估计用于真实无限平面，允许支撑的各点任意分散。与[单词抽边](sparse.md)相同，$G_L=\sum_{j\ge1}g(j\lfloor L/2\rfloor)\le C L^{-1-\epsilon}$。切口可在整数层或竖边中点的半层。

## 一个算子序界

取相应切口的转移 $A_*$、真空 $\Omega_*$ 及
$P_L=\mathbf1_{[e^{-1/L},1]}(A_*)$，$L\ge4$。取切口上任意 $k\ge1$ 个点 $D$，其局部空间为 $L^2(m^D)$，$m$ 为单点 Haar 概率。记 $\omega_D$ 为真空在此空间的约化。按 Fourier 基 $e_p$，$p\in\mathbb Z^D$，固定一份乘积密度
$$
        \Gamma_D e_p=c^k e^{-|p|} e_p,\qquad
        |p|=\sum_{i\in D}|p_i|,\qquad c^{-1}=\sum_{j\in\mathbb Z}e^{-|j|}.
$$
对任意辅助 Hilbert 空间 $B$，任一支在 $P_L\otimes I_B$ 的迹一状态 $\rho$，其 $D,B$ 上的约化满足
$$
 \boxed{\quad
   -\delta\Gamma_D\otimes\rho_B\le
         \rho_{DB}-\omega_D\otimes\rho_B
                 \le\delta\Gamma_D\otimes\rho_B,\qquad
                  \delta=e^{Ck}\sqrt{G_L}.
       \quad}                                                       \tag{1}
$$
若 $\rho$ 在全部自旋同时反号且不动 $B$ 下不变，可取 $\delta=e^{Ck}G_L$。这包括把整个输入子空间限于任一个反号本征值。无需控制能带的维数。

具体后果有
$$
 \begin{aligned}
   \|\rho_{DB}-\omega_D\otimes\rho_B\|_1 &\le\delta,\\
   I_\rho(D:B) &\le\log(1+\delta).
 \end{aligned}                                                       \tag{2}
$$
第一式按差的正、负谱投影测试。第二式令 $\sigma=(\omega_D+\delta\Gamma_D)/(1+\delta)$。由算子对数单调性，$D(\rho_{DB}\Vert\sigma\otimes\rho_B)\le\log(1+\delta)$，再用相对熵链式法则。可先在各侧作有限秩截断并将余部并为一格，最后用下半连续性。以上估计对 $k=o(\log L)$ 一致趋零。

## 整数切口的有界符号

取[整面平方根态](../../ising-ii/plane.md#平面平方根态的局部实现)，$A$ 为整数转移。记 $x$ 为时间零 $D$ 上的自旋，$z$ 为同层余部，$x_\pm$ 为上下相邻层在 $D$ 的记录。写 $W(x,z)$ 为接触 $D$ 的全部层内边指数，令
$$
       h_\pm(u)=W(u,z)/2+\beta_\chi u\cdot x_\pm,\qquad
       H_D(x)=h_-(x)+h_+(x),\qquad v_\pm(u)=e^{h_\pm(u)}.
$$
点积在 $D$ 上求和。对 $D$ 联同 $B$ 的任意有界算子 $Y$ 作 $B$ 上的算子值函数
$$
         F_Y=e^{-H_D(x)}(\langle v_-|\otimes I)Y(|v_+\rangle\otimes I).
                                                                        \tag{3}
$$
则在时间 $-L,L$ 两端读任意平面向量，有
$$
                 B_L(F_Y)=A^L Y A^L .                                 \tag{4}
$$
省略了在 $B$ 上的恒等。事实上对有限秩连续核，将[整数切口公式](../energy/band.md#整数插入的欧氏块)按给定余部对 $x$ 积分，条件密度正比于 $e^{H_D(x)}$。积分后的分子正是 (3) 的矩阵元，分母等于 $\int e^{H_D(x)}dm^D(x)$。在积分前放置 (3) 也给同一结果。取 $D$ 上有限 Fourier 投影从两侧压缩一般 $Y$，因 $\|v_\pm\|\le e^{Ck}$，在柱函数矩阵元中可直接取极限。特别 (3) 不含任意量子核的逐点上界。

## 半层切口

记 $\widetilde A$ 为[半层转移](../../ising-iii/tile.md#结论)，单点竖核 $V(s,t)=e^{\beta_\chi s\cdot t}$，$u_s$ 为其正平方根在 $s$ 处的向量，即 $\langle u_s,u_t\rangle=V(s,t)$。对时间零和一在 $D$ 上的记录 $x,x'$，取
$$
 F_Y=e^{-\beta_\chi x\cdot x'}
       (\langle u_x|\otimes I)Y(|u_{x'}\rangle\otimes I),\qquad
                          u_x=\bigotimes_{i\in D}u_{x_i}.
$$
这是[半层欧氏核](../../ising-iii/board.md#欧氏核与一个法向的配对)。记 $J$ 为整数层至相邻半层的半步收缩，则
$$
      J^*J=A,\qquad JJ^*=\widetilde A,\qquad
      A^L J^*YJ A^L=B_L(F_Y) A .                                     \tag{5}
$$
最后一式的右端把上侧整面移到 $L+1$。为明确前两式，可在半层的反射空间中把整数柱函数放在最近的整数层，便给 $J$，其内积是夹着 $A$ 的整面内积。相邻两份半层词中间正有一个整数切口。把两词中所有半层算子先按所在切口相乘，再用各自欧氏核。给定中间整层后两边相互独立，故配对等于两份 $J^*$ 像在整面上的内积，给第二式。此证明也适用于将半层局部算子作用后的词一并取入的反射空间。同一切口上一组算子按原局部空间相乘、取伴随，故给出局部全代数的表示。沿有界有限秩截断的强收敛可在上述词间从核公式看出，因而表示正规，约化可用迹类密度描述。

对 $J$ 取极分解，其部分等距在 $[e^{-1/L},1]$ 谱带上给两种切口的酉识别。故用 (5) 估计半层压缩时，只须在整数带上撤去 $A^{L+1/2}$，范数损失为常数。

## 带权量子插入

以下取 $Y\ge0$，记 $R=(\Gamma_D\otimes\mathrm{id})(Y)$，意为第一因子按 $\Gamma_D$ 作状态配对。令 $T=(R+\eta I)^{-1/2}$，$\eta>0$，先把 $Y$ 换为 $\widehat Y=(I\otimes T)Y(I\otimes T)$。则
$$
         \|\widehat Y_{pq}\|
           \le\|\widehat Y_{pp}\|^{1/2}\|\widehat Y_{qq}\|^{1/2}
           \le c^{-k}e^{(|p|+|q|)/2}.
$$
第一步是正二乘二块矩阵估计，第二步用 $\sum_p c^k e^{-|p|}\widehat Y_{pp}\le I$。这是辅助空间维数不进入估计的原因。

把 (3) 的 $v_\pm$ 按 $u$ 的 Fourier 基展开，其系数仍为外邻自旋的函数。两个指标合计的指数 Fourier 权范数至多 $e^{Ck}$，因为每条边只在指数中给有界范数，见[有限点替换](sparse.md#任意有界读数)。同样适用于逆边权。半层时每个 $u_s$ 的系数模为 $\sqrt{I_j(\beta_\chi)}$，其中 $I_j$ 是 $e^{\beta_\chi\cos\theta}$ 的 Fourier 系数。由指数幂级数，$I_j\le C^{1+|j|}/|j|!$，故两个指标的任意固定指数权也可用。因而两种切口的符号均满足
$$
              \sum_m e^{|m|}\|(F_{\widehat Y})_m\|\le e^{Ck},
$$
这里 $m$ 仅遍历符号上实际读到的经典角变量的 Fourier 指标。应用[单项式估计 (4)](sparse.md#整面任意间距的单项式)，每一项只需把标号上的系数范数乘进去。由 (4)、(5) 撤去两侧转移，得
$$
     \|P_L(\widehat Y-I\otimes(\omega_D\otimes\mathrm{id})(\widehat Y))
                   P_L\|\le e^{Ck}\sqrt{G_L}.
$$
反号偶的 $Y$ 只产生偶谐波，得较小的界。两侧乘 $T^{-1}$，令 $\eta\downarrow0$，便得
$$
     \pm P_L(Y-I\otimes(\omega_D\otimes\mathrm{id})(Y))P_L
                              \le\delta P_L\otimes R .
$$
对 $\rho$ 取迹，遍历正 $Y$ 即证 (1)。反号不变态只须测试反号平均后的 $Y$。

## 在余部同时实现低能酉

任取 $P_L$ 上的酉 $U$，可取支在 $D$ 的补因子上的收缩 $Z$，使
$$
       \|(Z-U)P_L\|+\|(Z^*-U^*)P_L\|\le C\sqrt{\delta} .               \tag{6}
$$
这里 $U$ 在能带外可任意酉延拓。确实，取任意带内的密度矩阵并以辅助空间纯化。施加 $U$ 前后两份 $D$ 与标号的联合约化由 (2) 相差至多 $2\delta$，因两份标号边缘相同。[纯化重叠](../action/recovery.md#同时搬动一组向量)给一份余部收缩使这两向量间的实重叠至少 $1-\delta$。对有限维输入子空间如[带内同时实现](../energy/band.md#只在输入端限制能量的实现)作凸分离，即可对该子空间的全部单位向量同时取相同的收缩。余部收缩球弱算子紧，按有限交性质得适用于整个能带的一份 $Z$。展开平方，利用 $\|Z\|\le1$ 得第一项。将输入改成 $U^*\xi$ 并用同一重叠得第二项。若只作用在带内的一个固定反号扇区，则 (6) 可用较小的 $\delta$。

此处余部包括所有未选点。虽然可把它们中的任意 $o(\log L)$ 个点一起移走，(6) 没有给出对任意多个不同余部取交的实现。
