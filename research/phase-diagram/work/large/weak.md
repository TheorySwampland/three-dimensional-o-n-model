# 双窗口中的三点积误差

研究推导，待复核。目的为改进[临界平移](shift.md)的精度。这里不在各个位置分别估计[三点积抵消](cancel.md)的误差，而把第一道对角测试或六维格林核留到第二道对角测试之后。两圈测试同时保留时，可以分别展宽四点积中的几个不同标签。

沿用[响应方程](response.md)的记号。取 $\beta\in\mathcal D_N,\ m_*=0,\ \beta\le N G_0$，$N$ 充分大，特别包括所求的所有候选边界。写
$$
    L=\log(2N),\qquad \langle x\rangle=1+|x|_\infty,\qquad
    b=\beta/N,\quad G=U/b,\quad m=g(a)\ge N^{-15},
    \qquad H\le\min(|a|_\infty,N^{13/20}).
$$
以下 $\lesssim_*$ 允许乘 $C L^C$，$\lesssim$ 只允许固定常数。取 $H\ge L^{20}$。下述方程中的标签在 $Q_{cH}$ 内，$c$ 为充分小的固定数，在每次用引理时可缩小。令
$$
 \begin{aligned}
 R_{ij}&=\frac N m\operatorname{Cov}(C_{0a},C_{ij}),&
 D_i&=\mathbf1_{i=0}+b\sum_{l\sim i}R_{il},\\
 B^{pq}_{ij}&=\frac{N^2}m\kappa(C_{0a},C_{pq},C_{ij}),&
 W_i^{pq}&=b\sum_{l\sim i}B_{il}^{pq},\\
 A^{pq}_{ij}&=N\operatorname{Cov}(C_{pq},C_{ij}),&
 \lambda_i^{pq}&=b\sum_{l\sim i}A_{il}^{pq},\\
 E_{pq}&=(1-\delta-\mathbf1_{p=0})R_{pq}-W_p^{pq},
                  &\delta&=N-6\beta(1-g(e_1)).
 \end{aligned}
$$
这里 $m$ 只是远点的二点值，$E_{pq}$ 不是[小盒](cell.md)中的误差。

## 结论

取支撑于任意两个边长可比于 $s$ 的盒之积、位于 $Q_{cH}^2$ 中的权 $\rho(p,q)$，至四十阶差分满足 $|\nabla^j \rho|\le C_j s^{-6-j}$，$1\le s\le H/L^4$。则
$$
        \boxed{\quad\left|\sum_{p,q}\rho(p,q) E_{pq}\right|
                           \lesssim_* s^{-2}+N^{-1} .\quad}           \tag{1}
$$
以下允许常数依赖这些固定的光滑界。对复权取实虚部。下一页用 (1) 比较两枚不同的远端。

## 尺度及记号

由[已有窗口](shift.md#结论)及红外界，$\|g-G\|_\infty\lesssim N^{-1}$，从而 $g(x)\lesssim \langle x\rangle^{-1}$ 于 $|x|\le C N^{13/20}$。任意平移的半径 $s$ 盒内 $\sum g\le C s^2$（$s\ge1$）。确实用两个半径 $2s$ 盒指标的卷积除以 $c s^3$ 支配该盒的指标，利用 $g\ge0$，再以 $g$ 的谱密度至多为 $\widehat G$ 及盒指标的 Fourier 模平方控制，后者给 $C s^2$。由[多对数窗口](mass.md#结论)的近场常数关系及[远点方程](difference.md#结论)，
$$
 \left|1-\delta-(D_0^*-1)\right|\lesssim_* 1/N,\qquad
 \sup_{u\in Q_{cH}}\frac{g(a-u)}{g(a)}\lesssim1,\qquad
 \left|\frac{g(a-u)+g(a+u)}{2g(a)}-1\right|
                           \lesssim_* |u|^2/H^2.                      \tag{2}
$$
为说明后两式在新尺度仍成立，令 $v=g+N^{-16}$。在 $Q_{H/2}(a)$ 由前一轮远点方程有 $|\mathcal L v|\le Cv/H^2$，因为 $H^2 N^{-2-1/240}L^{70}=O(1)$ 且 $H^2N^{-19}\le N^{-16}$。按[原来的相对变化证明](cancel.md#初始界的半径)用热核及一二阶差分即得 (2)。

旧尺度的点态界给
$$
   |R_{ij}|\lesssim_*\psi_i+\psi_j,\qquad
   |D_i|\lesssim_*\psi_i^2,\qquad
   \psi_i=\langle i\rangle^{-1}+N^{-1/2}+H^{-1}.                     \tag{3}
$$
这里可用[响应方程](response.md#同步迭代)原证明。以 $\min(H,\sqrt N)$ 为其测试尺度，在本页较大的 $Q_{cH}$ 逐次内缩，取权 $\phi_i=1/\min(\langle i\rangle,\lfloor\min(H,\sqrt N)/L^3\rfloor)$。内缩宽度总计仍小于 $cH$。所有窗口位置只需 $g(a-u)\lesssim m$、$g(u)\lesssim \langle u\rangle^{-1}$ 及 $\|g-G\|_\infty\lesssim_* N^{-1}$，故原收缩逐式成立。其[三标签平均](average.md#平移后的三个窗口)中，近端到远端的分离仍有 $cH$。凡 $H$ 小于固定的对数幂，(1) 和 (3) 均由粗界成立。

## 矩形测试的计算

称边长 $t$ 盒上绝对值至多 $C t^{-3}$ 的有符号权为尺度 $t$ 的平均。用[全阶累积量 (2)](cumulant.md#结论)时，一个这样的平均标签给 $C/\sqrt t$，实际使用的是绝对值权的 $g$ 范数。对所有不含远点的累积量都可逐标签乘这些因子。指定远标签 $a$、并除以 $m$ 时，可将每一项中另一个标签的因子换成一再求和，这是因为每个平均位置到 $a$ 的二点都至多 $Cm$。例如 $B$ 中三个指标分别作尺度 $d,d,s$ 的平均，$d\le C s$，则结果至多 $C/d$。未平均的标签只付常数。总是用[全阶界](cumulant.md)中已经包含 $N^{k-1}$ 的归一化。

在若干盒的积上，若权的大小及到某个固定阶的差分满足共同上界，每对一个变量求差分就再除以相应盒宽，则可按各指标作上述平均。这一用法的精确代价是权的大小上界乘积盒体积，再乘前段的收益。确实取光滑分格及几倍大的周期盒，逐坐标作 Fourier 展开，按每个标量坐标分部两次可知总绝对系数不超过原大小上界的固定倍。各项由盒指标乘一个相位给出。下文至多四个三维指标同时展开。也可先固定某个不需展宽的指标，展开其余部分。细分许多盒时将这些绝对上界按体积相加。若两个位置在距离 $d$ 的带上，只需把这两者分别分到尺度 $d$ 上，两位置的总组合数仍按一份大盒体积乘 $O(d^3)$ 计。二进层一概用光滑分割。

对外层的 $\rho(p,q)$ 还有一次展宽。对含一份远标签 $a$ 的累积量，若其余系数除了 $\rho$ 以外只用各指标之间的差，且与原点标签无关，则可以在上述计算中**另给原点一个尺度 $s$ 的平均**，代价至多为对数幂。确实用[反射内插 (3)](average.md#单端的三方向内插)移动 $a$，将所有标签平移回来，变得只有原点和 $\rho$ 的两个位置发生平移。展开 $\rho$ 的 Fourier 级数使原点和其余权分开。为同时保留 $\rho$ 在 $p,q$ 上的光滑性，可将这两个变量的差分先作用在 $\rho$ 上，再按公共平移单独 Fourier 展开，公共平移只需六阶差分；或用三个变量的光滑截断，把同一做法依次施于各分格。内插权本身只要逐项绝对界。支撑在几倍大的盒内，固定阶的粗误差可取 $O(N^{-40})$（加大固定 Taylor 倍数）。这个论证对累积量先展开成矩乘积，含 $a$ 的因子中只读一个远自旋坐标，故逐项适用。特别有
$$
                 \left|\sum\rho(p,q)R_{pq}\right|\lesssim_* 1/s .   \tag{4}
$$

## 一项无远点的对角估计

取 $1\le t\le C s$，在 $p,q$ 两处作尺度 $t,s$ 的任意平均，记其对 $\lambda_i^{pq}$ 的作用为 $\bar\lambda_i$。则
$$
      \sup_i|\bar\lambda_i|\lesssim_*
                     \frac1{t^2 s}+\frac1{\sqrt{Nts}} .              \tag{5}
$$
用[不除远点二点的响应方程](response.md#对角测试的权)，但先对插入边平均。即
$$
 b\mathcal L_i A^{pq}_{ij}
  =-\lambda_i^{pq}g(i-j)
     +\mathbf1_{i=p}\{g(q-j)-g(p-q)g(i-j)\}
     +\mathbf1_{i=q}\{g(p-j)-g(p-q)g(i-j)\}+O_{ij}^{pq}.
$$
误差由 $N^{-1}$ 乘常数倍的 $A^{pq}$ 和 $N^{-1}$ 乘归一化三点积累积量组成，三个点积为 $C_{pq},C_{ij},C_{il}$，$l\sim i$。这直接微分一次即得，也见[局部方程](../../../ising-to-o-n/work/phase-diagram/leg.md)。平均后误差至多 $C/(N\sqrt{ts})$，左侧的 $A$ 在分部前至多 $C/\sqrt{ts}$。以半径 $\lfloor\sqrt N\rfloor$ 在任意中心取[对角测试](../../../ising-to-o-n/work/phase-diagram/diagonal.md)。两项费用至多 $C/\sqrt{Nts}$。两行源项各先对非接触标签平均，给 $C/s,C/t$，因对应二点在任意这样的盒上的均值至多此数；再以测试的行绝对和 $C\langle i-z\rangle^{-2}$ 对接触位置平均，分别再给 $C/t^2,C/s^2$。把 $g$ 换成 $G$ 的费用至多 $C N^{-1/2}\sup|\bar\lambda|$，吸收即得 (5)。

## 在插入端作第二次测试

以 $i,j$ 记内指标，对[三点积方程 (3)](response.md#两次求导)中 $B_{ij}^{pq}$ 的方程用中心 $p$、半径 $s$ 的测试 $T^p_{ij}$。选偶截断。在外层乘 $\rho(p,q)$ 再求和。令 $t$ 为 $\max(\langle i-p\rangle,\langle j-p\rangle)$ 的二进尺度，$d$ 为 $\langle i-j\rangle$ 的二进尺度，故 $d\lesssim t\lesssim s$。下列几项估计都计入两头的求和。

测试至多为 $C t^{-4}d^{-1}$，求和绝对质量至多 $C d^2/t$。对 $j$ 作差分每阶可再除以 $d$，对 $p$ 作差分每阶可再除以 $t$，混合差分也成立。事实上对 $p$ 作差分等于平移两个指标，在[原核 (5)–(6)](../../../ising-to-o-n/work/phase-diagram/diagonal.md#二未截断的核)近卷积原点项用偶性作差，在远处可把共同平移移到 $P$ 的系数及分层截断上；原文的 $H_6$ 差分求和适用任意固定阶。修正项的 $A_i,M_i$ 只须将两个指标同步平移，所用光滑截断有任意固定阶界。所以下面固定 $i$ 时，允许 $p,j,q$ 分别按 $t,d,s$ 三个尺度平均。

* **左端。** 将 $b\mathcal L_i$ 分部，主项用 $B_{ii}^{pq}=0$ 及对称性消去对角。剩余截断项在 $t\asymp s$，每项至多 $C s^{-5}d^{-2}$，质量至多 $C d/s^2$。按 $i,j$ 各尺度 $d$、$q$ 尺度 $s$ 平均得 $C/d$ 的额外因子。修正项分部后为 $O(s^{-7})$，可直接在 $i,j,q$ 取尺度 $s$。故总计 $\lesssim_* s^{-2}$。
* **误差中的高阶累积量。** $N^{-1}$ 倍的 $B^{pq}_{ij}$ 或四点积累积量（再添 $C_{il}$、$l\sim i$，后者已按 $N^3/m$ 归一），在固定 $i,l$ 后对 $p,j,q$ 平均，额外因子至多 $C/\sqrt{td}$。每层 $d^2/(t\sqrt{td})\lesssim1$，故总计 $\lesssim_* 1/N$。这里包括 $-\mathbf1_{i=0}B^{pq}_{ij}/N$，或在该行直接用粗界。其余 $O(\mathbf1_{i=0})$ 项也用粗界，固定第零行的绝对和至多 $C\langle p\rangle^{-2}$，外层平均至多 $C/s^2$。
* **$W_i^{pq}$ 乘的二点。** 将 $g$ 换为 $G$ 才能提取 $W_p^{pq}$。差核为 $O(1/N)$，只依赖 $i-j$。对 $W$ 用前述额外原点平均，再固定 $i,j$，对 $p,q$ 取 $t,s$ 的平均，三个可展宽标签为原点、$p,q$，额外因子至多 $C L^C/\sqrt{ts}$。每层 $d^2/(t\sqrt{ts})\lesssim1$，故总计 $\lesssim_* 1/N$。
* **$D_i A^{pq}_{ij}$。** 固定 $i$，对 $p,j,q$ 平均，额外因子为 $C/\sqrt{tds}$。由 (3)，$|D_i|$ 在任意边长 $s$ 盒内的平均至多 $C L^C(s^{-2}+N^{-1})$。这里 $i$ 距 $p$ 至多 $O(s)$，若先固定 $i$ 则 $p$ 在尺度 $t$ 内，故换序后仍是 $i$ 的尺度 $s$ 平均。每层 $d^2/(t\sqrt{tds})\lesssim1$，达到 (1) 右侧。
* **$\lambda_i^{pq} R_{ij}$。** 固定 $i,j$，对 $p,q$ 用 (5)。按 (3)，$|R_{ij}|$ 在 $i$ 的尺度 $s$ 平均及 $j-i$ 的尺度 $d$ 平均下至多 $C L^C(s^{-1}+N^{-1/2})$，因为两位置的边缘权的绝对值都至多 $C s^{-3}$。于是费用至多
  $$
    C L^C (s^{-1}+N^{-1/2})
         \sum_{t\lesssim s}t\left(\frac1{t^2s}+\frac1{\sqrt{Nts}}\right)
                        \lesssim_* s^{-2}+N^{-1}.
  $$

## 两行接触与主项抵消

方程中 $i=q$ 行用一致粗界及 $\sum_j|T^p_{qj}|\le C/\langle p-q\rangle^2$，得 $C/s^2$。$i=p$ 行为
$$
     \sum_j T^p_{pj}
        (R_{qj}-g(p-q)R_{pj}-g(p-j)R_{pq}-N^{-1}B^{pj}_{pq}).
$$
最后一项至多 $C/N$。第二项用 $q$ 平均 $|g(p-q)|\le C/\langle p-q\rangle$ 再用 (3) 给 $C L^C s^{-1}(s^{-1}+N^{-1/2})$。第三项在 $g$ 换成 $G$ 后恰为 $-R_{pq}$，误差至多 $C/N$。

第一项可把 $R_{qj}$ 换成 $R_{qp}$，在求和后误差至多 $C L/s^2$。确实 $T^p_{p,p+v}$ 与 $p$ 无关，关于 $v$ 偶且为 $O(\langle v\rangle^{-5})$。将 $p$ 平移，把两种符号的位移移给 $\rho$，其对称二阶差的绝对和为 $O(|v|^2/s^2)$。这里只需 $|R|\le C$。于是用行和 $D_0^*+O(s^{-2})$，两行的合计主项正是 $(D_0^*-1)R_{pq}$。$p=q$ 时可直接用两行公式，其中 $U$ 两项各为零。

综合前节及 (2)，在 $\rho$ 测试后 $W_p^{pq}$ 与 $(1-\delta)R_{pq}$ 的差满足 (1)。另有 $\mathbf1_{p=0}R_{pq}$ 只花费 $C/s^3$，至此证毕。
