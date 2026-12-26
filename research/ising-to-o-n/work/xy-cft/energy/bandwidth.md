# 比压强高的能量窗与局部升能操作

**格点推导，待复核。** 在 $\beta_\chi$ 真自由 XY 平面上以 $1/R$ 为物理格距，$H$ 为原格一步能量。以下研究一段随格距上升的物理能量。它仍趋于零原格能量。目的是在[局部升能子空间](raising.md)中允许任意联合量子操作，同时保留加法所需的振幅。

## 尺度与记号

取[带权压强余项](../action/direct.md#几何与参数) $\mathcal P_R$。已知 $\mathcal P_R\le C R^{1-\delta_0}$，$\delta_0>0$。选
$$
       1-\delta_0<\kappa<1,\qquad
       g=R^\kappa,\quad K=RH/g,\quad P_M=\mathbf1_{K\le M}.
$$
取 $\nu<1$ 充分接近一，使 $\kappa\nu>1-\delta_0$，且可用[联合位移的幂次](../modular/toeplitz.md#次指数的幂次)。令
$$
                      D=g^\nu,\qquad \mathcal P_R=o(D).
$$
更一般，以下只需 $g=o(R)$、$g\to\infty$、$\mathcal P_R=o(g^\nu)$ 且 $\log R=o(g^\nu)$ 及下文的 (3)。物理位置仍按 $1/R$ 判定。对任何固定 $\nu<1$ 和固定幂次余量，本文所说的 Gevrey 窗为阶 $1/\nu$ 的光滑紧支函数。$M$ 及各次使用的能带宽都是固定的有限数。

将 $f(b-a)$ 乘到输入能量 $a$、输出能量 $b$ 的矩阵元，记为 $X_f$。这里谱变量按 $K$ 计。允许 $f$ 带相位
$$
         f_t(u)=f(u)e^{itu},\qquad |t|\le t_R=o(g) ,
$$
其中 $f$ 取固定有限份窗。$X_{f_t}$ 由 $e^{isK}X e^{-isK}$ 的可积 Fourier 平均定义。下文的常数可以依赖固定几何及窗，误差 $O(e^{-cD})$ 对一切上述相位一致。指数 $c>0$ 可逐次减小。

## 一片的真实代表

若 $X$ 是有界开矩形 $U$ 内量子收缩，$U\Subset W$，则有支在 $W$ 上的算子 $X^\natural$，满足
$$
 \boxed{\quad
 \|X^\natural\|\le e^{o(D)},\qquad
 \|(X^\natural-X_{f_t})P_M\|
      +\|((X^\natural)^*-(X_{f_t})^*)P_M\|\le C e^{-cD}.
 \quad}                                                             \tag{1}
$$
同样可互换内外，先在 $W^c$，后在 $U^c$。上界中 $o(D)$ 不依赖收缩的选取，允许 $X$ 还带一份辅助空间，此时另一侧可再带独立辅助。

确实，在固定足够小的原格能带 $\widehat P=\mathbf1_{H\le a}$ 上，只要一端在该带，计算 $X_{f_t}$ 可把 $H$ 换成[高端平坦的谱](../modular/toeplitz.md#次指数的幂次)。两种谱都只在原点恒等区内有非零矩阵元，因为原格转移宽度是 $O(g/R)$。故对 $W^c$ 上的另一侧收缩 $Y$，
$$
                   \|\widehat P[X_{f_t},Y]\widehat P\|
                                     \le C e^{-cD}.
$$
在实际积分的 $|s|\le c_0 g$ 内使用引文的 $e^{-cR^\nu}$ 交换界，之外用 Fourier 尾。两侧的独立辅助见[低转移局部代表](../intersect/separate.md#低转移算子的局部代表)的证明。

在该证明的酉扩张中取整数 $J=J_R\to\infty$ 足够慢，使 $Jg/R\to0$，$J^2=o(D)$。将 $X_{f_t}$ 除以 $e^{D/J}$，根号保留到次数 $J$。因 $\|X_{f_t}\|\le\|\check f\|_1$，尾至多 $e^{-D}$。每个保留词在 $\mathbf1_{H\le a/4}$ 输入或输出上只见 $\widehat P$ 以内，故扩张酉的交换误差至多 $e^{O(J)-c'D}$。对任意有限输入表作同时纯化，再取弱算子聚点，得到本侧扩大后的收缩代表。开平方及恢复 $e^{D/J}$ 仍留下 $C e^{-c''D}$ 的误差。这给 (1)，并可在 $\mathbf1_{H\le a/8}$ 上使用。允许 $J$ 趋于无穷是同时取得 $e^{o(D)}$ 范数和 $e^{-cD}$ 误差的原因。

## 相隔各片的低带矩阵元

令 $U_i$ 为有限个有界开矩形，闭包两两不交。取联合收缩 $Z$ 支在它们的并内。对每个固定 $M$，有乘积和
$$
          \widetilde Z=\sum_j c_j X_{1j}\cdots X_{nj},
               \quad \sum_j|c_j|\le e^{o(D)},\quad
              \|P_M(Z-\widetilde Z)P_M\|\le C e^{-cD} ,             \tag{2}
$$
每个 $X_{ij}$ 为 $U_i$ 上收缩。在[任意两层矩形的直接核分解](../action/direct.md#任意两层矩形)中，物理能量带高度是 $Mg$。取
$$
             J=C_0 g,\qquad
             \log n_J\le C_{M}
                        (\mathcal P_R+\mathcal P_R^{1-\delta}g^\delta),
                 \qquad\delta=(2+\alpha)/(3+\alpha).
$$
以下从一开始再取
$$
                 \mathcal P_R+\mathcal P_R^{1-\delta}g^\delta=o(D).
                                                                        \tag{3}
$$
这对 $g=R^\kappa$ 仍可由 $\nu$ 充分接近一满足。选 $C_0$ 大于由 $M$ 确定的门槛后，每次低带联合误差已是 $e^{-cg}$，秩至多 $e^{o(D)}$。按[多片望远镜差](../intersect/many.md#联合的一阶式)对前 $n-1$ 片依次使用，给出 (2)。

对单个乘积，其低带上又可把每个 $X_i$ 换成 $(X_i)_\chi$，其中 $\chi$ 为固定 Gevrey 窗，等于一于 $[-2M-2,2M+2]$，支在 $[-3M-4,3M+4]$。即
$$
   \|P_M(X_1\cdots X_n-(X_1)_\chi\cdots(X_n)_\chi)P_M\|
                                                     \le C e^{-cD}. \tag{4}
$$

先说明对 $X$ 在一片、$Y$ 在所有其余稍扩大的片上，
$$
                   \|P_M Y(X-X_\chi)P_M\|
                                \le C e^{-cD}\|X\|\|Y\| .            \tag{5}
$$
取 $K'=(R/g)h_*(H)$ 为前述截止能量。对 $1-\chi(\omega)$ 在 $\omega>0$ 的部分再乘一个 Gevrey 窗，在 $K'$ 的全部可能谱差上不改变它，在 $C R/g$ 之外归零。所得函数 $q$ 按 $K'$ 取频率窗时满足 $X_q P_M=(X-X_\chi)P_M$ 和 $P_M X_q=0$。$q$ 的各阶导数一阶范数至多 $C^{j+1}(j!)^{1/\nu}(1+R/g)$，故 Fourier 尾在 $c_0g$ 以后至多 $C e^{-cD}$。和 (1) 一样取交换子即得 (5)。

先按 (5) 把第一个因子换成 $(X_1)_\chi$，再按 (1) 在右端输入上换成真实代表。对其余片逐片同样替换，已经换过的因子用扩大后仍分离的真实代表，范数至多 $e^{o(D)}$。最后在乘积中从右往左把真实代表换成相应的滤波算子，只须使用 $M+n(3M+4)$ 的固定有限能带。指数误差可吸收全部范数费用，得到 (4)。

## 用各片的频率分开一次联合操作

固定 Gevrey 窗 $f$，允许上述 $t=o(g)$ 的相位。对 $P_M$ 输入，$(Z)_{f_t}$ 可由
$$
            \sum_j c_j (X_{1j})_{u_{1j}}\cdots(X_{nj})_{u_{nj}}       \tag{6}
$$
逼近，各 $u_{ij}$ 为固定有限组 Gevrey 窗乘模一相位 $e^{is\omega}$。窗可任取预定的最大宽度，依 $M,f$ 及该宽度选取。出现的每一组窗均满足
$$
       \left(\sum_i\operatorname{supp}u_{ij}\right)
                                 \cap\operatorname{supp} f\ne\varnothing .
                                                                        \tag{7}
$$
有 $\sum |c_j|\le e^{o(D)}$。若允许 $|s|\le\epsilon g$，任意固定 $\epsilon>0$，则误差可为 $C e^{-c_\epsilon D}$。若要求 $s=o(g)$，则对任何给定 $B_R=e^{o(D)}$ 可使误差乘 $B_R$ 后仍趋零。两种情形都可按相同要求逼近伴随。

确实，先把两端换为 $P_{M'}$，其中 $M'>M+\sup_{\omega\in\operatorname{supp}f}|\omega|+1$，应用 (2)–(4)。取总转移窗 $f_t$ 后，误差只多付 $\|\check f\|_1$。两边都只转移 $\operatorname{supp} f$，所以只限输入或只限输出至 $P_M$ 的误差已有同样的界。把各 $\chi$ 用固定光滑分割拆到指定宽度。若总支撑无交，滤波后该项严格消失。余下每项用 Fourier 积分
$$
  \big((X_1)_{u_1}\cdots(X_n)_{u_n}\big)_{f_t}
       =\int \check f(l)\prod_i (X_i)_{u_i(\cdot)e^{i(l+t)(\cdot)}}\,dl .
$$
截到 $|l|\le d_R$，尾为 $C e^{-c d_R^\nu}$ 乘各窗 Fourier 一阶范数。取 $d_R=\epsilon g/2$ 或 $d_R=o(g)$，后一种取 $d_R^\nu$ 大于所有需吸收的 $o(D)$ 对数之和并留趋于无穷的余量。截断积分可作任意精度的有限求积，因各固定转移窗的相位依赖按算子范数连续，且可保求积系数绝对值和至多 $2\|\check f\|_1$。得 (6)–(7)。第一种情形若需同时对各因子使用 (1)，先根据扩大矩形的空间余量选择足够小的 $\epsilon$，因为 (1) 的证明在 $|s|\le c_0 g/2$ 上不变。

## 合并同一片的乘积

同一矩形内的不同滤波算子不必对易。以下用到的是另一方向的转换。设有限乘积 $B$ 由各片的滤波算子组成，转移窗在固定紧集，各相位 $o(g)$。各片所用输入算子为收缩，允许固定长度的乘积。按 (1) 在支持稍大的区域内将每一项换成真实代表后得 $B^\natural$。于是
$$
      \|B^\natural\|\le e^{o(D)},\qquad
      \|(B^\natural-B)P_M\|+\|((B^\natural)^*-B^*)P_M\|
                                      \le C e^{-cD} .                \tag{8}
$$
只须按乘积长度略增频带，逐项替换即可。若 $f$ 在各窗支撑之和上为一，(8) 同样适用于 $(B^\natural)_f$ 代替 $B^\natural$，因为滤波只多付固定的时间一阶范数。于是可把这些项合为一枚联合原格操作后再加一份指定的总转移窗，仍能同时读两端。
