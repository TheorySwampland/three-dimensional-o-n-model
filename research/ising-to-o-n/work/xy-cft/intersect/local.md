# 真自由平面上的有界局部实现

**研究推导，待复核。** 三维最近邻零场 XY 的 $\beta_\chi$。沿用[整块误差](bridge.md#结论)的 $n,m,A,H,P_\lambda,W,S=[-rn,rn]^2$，一切能量和时间在前两节按原格单位。$W$ 为 $[-\epsilon n,\epsilon n]^2$ 内的自旋乘子收缩。所有交换估计同时允许 $S$ 的整个补因子和任意辅助量子系统。依赖[无缝的有限周期推导](../equality/full.md)，不要求一致热迹或两个临界点的认同。

## 从高斯滤波恢复短时间试验

令 $1/2<\alpha<1$，实偶光滑函数 $\chi$ 紧支于 $(-1,1)$，在零附近恒为一。取 Fourier 约定
$$
       \chi(\omega)=\int k(s)e^{is\omega}ds,\qquad
       X_n(t)=\int n^{-\alpha}k(s/n^\alpha)
                           e^{i(t+s)H}W e^{-i(t+s)H}\,ds.
$$
存在固定的 $c_1,\lambda_1>0$ 使 $|t|\le c_1 n$ 时，对补因子上的所有收缩 $Y$（可有辅助系统）及每个 $p>0$ 有
$$
             \|P_{\lambda_1}[X_n(t),Y]P_{\lambda_1}\|
                      \le C_{p,\chi}n^{-p}.                         \tag{1}
$$
事实上，取 $\chi_n(u)=\chi(u)\exp(\gamma m n^{-2\alpha} u^2)$。导数各阶一致有界且支撑固定，故其 Fourier 反变换 $k_n$ 属于一个有界的 Schwartz 族。于是
$$
             X_n(t)=\int n^{-\alpha} k_n(s/n^\alpha)
                                    G_{m,t+s}(W)\,ds
$$
为精确等式，可从谱表示或两个时间卷积核的 Fourier 变换直接核对。取 $c_1$ 使 $2c_1n\le c m$，$\lambda_1$ 取[外部的高斯交换 (2)](bridge.md#结论)所用的 $\lambda_*$。在 $|s|\le c_1n$ 用该式，余下用一致的 Schwartz 尾，即得 (1)。

若 $\varphi\in C_c^\infty(-c_1,c_1)$，则还可不作预滤波，
$$
 \left\|P_{\lambda_1}\left[
       \int \varphi(u)e^{inuH}W e^{-inuH}\,du,\ Y
                              \right]P_{\lambda_1}\right\|
                 \le C_{p,\varphi} n^{-p}.                          \tag{2}
$$
确实，将 $W$ 的演化替换为 $X_n(nu)$ 等于把时间测试函数按尺度 $n^{\alpha-1}$ 与 $k$ 的反射作卷积。$\int k=1$，所有正整数阶矩为零。任取阶数，Taylor 余项在 $L^1$ 下由对应阶导数的 $L^1$ 范数乘该尺度的相应幂控制。故替换前后的算子范数差为任意幂小。此式对固定紧内区内有界的光滑测试族一致。

## 仅限制输入端

对任意固定 $M>\|k\|_1$ 和 $|t|\le c_1 n$，真平面上有支在 $S$ 的算子 $Z_n(t)$，$\|Z_n(t)\|\le M$，使对固定 $\lambda_2>0$ 有
$$
 \boxed{\quad
 \|(Z_n(t)-X_n(t))P_{\lambda_2}\|
  +\|(Z_n(t)^*-X_n(t)^*)P_{\lambda_2}\|
                  \le C_{p,\chi,M}n^{-p}\qquad(p>0).
 \quad}                                                             \tag{3}
$$
允许预先选择 $\chi$ 使 $M\le1+\varepsilon$，见[近范数一的滤波](../energy/band.md#只在输入端限制能量的实现)。

把 $X_n(t)/M$ 放在二元标号酉扩张 $U$ 的左上角，两个根号展开至 $\lfloor\lambda_1 n^\alpha/64\rfloor$ 次。因范数严格小于一，余项是任意幂小。每个字母最多转移能量 $n^{-\alpha}$。故 $U,U^*$ 作用于 $P_{\lambda_1/8}$ 后，在 $P_{\lambda_1/4}$ 外只有任意幂小的尾。且由 (1) 展开 $U^*[Y,U]$ 得
$$
           \|P_{\lambda_1/4}(U^*YU-Y)P_{\lambda_1/4}\|=O_p(n^{-p}).
$$
每个交换子的两端能量都在 $\lambda_1$ 内，词长损失由任意幂吸收。该式仍保留任意外标号。

此处的 $P_{\lambda_1/4}$ 不要求有限秩。先限制到其中任意有限维子空间，计入二元内标号。每份输入密度矩阵都可用有限个外标号纯化，故按[酉扩张的同时纯化](../energy/band.md#只在输入端限制能量的实现)得到内侧收缩 $C$，在该子空间上与 $U$ 的范数误差至多为上式上确界的平方根乘绝对常数。取上确界时保留全部允许的 $Y$。这些约束在内侧收缩单位球的弱算子拓扑中闭，有有限交性质。紧性给出在整个输入投影上有同一界的收缩。用 $U^*P_{\lambda_1/8}$ 在 $P_{\lambda_1/4}$ 外的尾估计伴随，如[有限次数的酉扩张](gaussian.md#有限次数的酉扩张)。取 $Z_n(t)=M C_{11}$，$\lambda_2=\lambda_1/8$ 即得 (3)。若 $W$ 自伴，可取自伴部分。

## 同一非高斯子列的磁酉

取[双向比较的非高斯复返列](../../non-gaussianity/recurrence/strict.md)，保留[格点双向比较](../../non-gaussianity/selection/anchor.md)，用 $a$ 表格距、$j$ 表磁 Hilbert 空间在平面超积内的强嵌入。记 $M(O)$ 为[强局域磁代数](../modular/local.md#结论)。于是存在固定 $v>0$ 使以下断言成立。

对平面开方形 $C$，令
$$
        O_C=\{(t,x):x\in C,\quad |t|<v\,\operatorname{dist}(x,C^c)\}.
$$
任取 $U\in M(O_C)$ 为酉，有支在原格 $a^{-1}C$ 上的酉 $U_a$ 在磁空间上同时强实现 $U$ 和伴随，即每份 $\xi_a\to\xi$ 的强代表都满足
$$
             U_a\xi_a\to U\xi,\qquad
             U_a^*\xi_a\to U^*\xi .                                  \tag{4}
$$
特别对**任意固定的非空平面开集** $B$，
$$
 \boxed{\qquad
    j\mathcal H\ \subset\
       \overline{\{[X_a\Omega_a]:\ \sup_a\|X_a\|<\infty,\
                  X_a\text{ 支在 }a^{-1}B\}}^{\,\mathbb C}.
 \qquad}                                                             \tag{5}
$$
$X_a$ 不要求自伴，逼近精度变化时也不要求统一的算子范数上界。结论不预设整层磁 Markov 性。

证明时取 $v<c_1/(4r)$。对 $O_C$ 内每点，令 $n$ 为邻近 $\operatorname{dist}(x,C^c)/(2ra)$ 的四的倍数，平移到该点空间坐标的最近格点。于是 $S$ 在 $a^{-1}C$ 内，且在该点一个固定小开邻域里可以使用同一中心的 (2)。将 $W$ 取为空间窗内的一枚原始自旋分量，作实时间涂抹及空间求和，乘[磁场归一](../modular/joint.md#进入同一份非高斯磁极限) $b(a)^{-1}\le C a^{-3/2}$。对固定物理时间的换元系数由 $na$ 保持在正紧区间控制。任意幂的误差仍趋于零。按紧支撑作有限覆盖及光滑单位分解，得到每个实 Gevrey 测试的格点场与 $a^{-1}C$ 的整个补因子间的交换式，左右可限任意固定物理能量。

若外向量取有正时间留白的准备，删去 $P_{\lambda_1}$ 以外部分的误差至多是固定次幂乘 $e^{-c/a}$，因其最前一段热演化可留出一半。由[真实磁窗的强极限](../modular/joint.md#进入同一份非高斯磁极限)，对每列补因子收缩 $Y_a$ 的磁压缩弱极限 $Y$ 得
$$
               \langle\phi(f)u,Yw\rangle=\langle u,Y\phi(f)w\rangle .
$$
对有正留白准备使用[图核心与同时纯化](../action/recovery.md#从形式交换到有界酉)，即得 $Y\in M(O_C)'$ 及 (4)。这里使用的是整补因子的任意收缩，故同时纯化直接落在 $a^{-1}C$ 的格点因子内。取 $C\subset B$，在 $O_C$ 内放一枚双锥。由真空循环性及有界算子为若干酉的线性组合，得 (5)。

同样结论适用于具有上述磁窗强收敛和图核心性质的其它子列。本页只给某个固定的 $v>0$，没有将其提高到一。
