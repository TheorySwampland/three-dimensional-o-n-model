# 光滑乘法强迫条件 Ising 在扩散时间内不动

**研究推导，待复核。** 对[任意阶导数](../plateau/derivative.md)的一次式，只取给定各轴绝对值后的符号图。由离散梯度的分部积分及两处格差交换，W 强迫归一化磁窗在任意固定倍数 $R^2$ 的单点可逆更新后均方改变量趋零。证明不要求[精度矩阵的符号](precision.md)，也不要求有任何动力学极限。这里没有与这一冻结结论矛盾的下界。

## 一张有限 Ising 图

沿用[有限图记号](precision.md#有限图命题)，令 $h_i=\sum_{j\ne i}J_{ij}\sigma_j$，用 $\langle\cdot\rangle_{-A}$ 表去掉点集 $A$ 及其所有接边的积分，**分母仍用原图配分**，各点先验为等概符号。故
$$
          \langle B\rangle
               =\langle B\cosh h_i\rangle_{-i}
                       \quad(B\text{ 不含 }\sigma_i).
$$
记 $\nabla_i U=(U|_{\sigma_i=1}-U|_{\sigma_i=-1})/2$，$\bar U^{(i)}$ 是相同两项的平均。$\nabla_i$ 从原图的二阶空间到去 $i$ 的二阶空间，其伴随及相应的正算子为
$$
 \begin{aligned}
            \nabla_i^*F_i&=\sigma_i e^{-\sigma_i h_i}F_i,
                  &\mathcal L&=\sum_i\nabla_i^*\nabla_i .
 \end{aligned}
$$
这里 $F_i$ 不含 $\sigma_i$。故 $P_t=e^{-t\mathcal L}$ 是以速率 $e^{-\sigma_i h_i}/2$ 翻转 $i$ 的可逆转移。它保持递增函数，因 $-1$ 翻至 $1$ 的速率随其它符号不减，反向不增。可对有序的两份初态在每点按两速率的较小值共同翻转同号，再作各自多出的翻转，异号时分别翻转，永不破坏序。

设 $F_i=\nabla_i U$，$U$ 为任一实函数，写 $D_i=\nabla_i^*F_i$。取任意实表 $a$，则
$$
 \boxed{\begin{aligned}
 \Big\|\sum_i a_i D_i\Big\|_2^2
    &=\sum_i a_i^2 \langle F_i\nabla_i\mathcal L U\rangle_{-i}\\
    &\quad+\sum_{i<j}(a_i-a_j)^2\sinh J_{ij}
              \langle\bar F_i^{(j)}\bar F_j^{(i)}\rangle_{-ij}\\
    &\quad-\sum_{i<j}(a_i-a_j)^2\cosh J_{ij}
              \langle(\nabla_i\nabla_jU)^2\rangle_{-ij}.
 \end{aligned}}                                                     \tag{1}
$$
最后一和包括非相邻点对。事实上去掉 $i,j$ 时，两份伴随乘配分权恰留下
$\sigma_i\sigma_j e^{-J_{ij}\sigma_i\sigma_j} F_i F_j$ 取两个符号的等概平均。故
$$
      \langle D_i D_j\rangle
          =\cosh J_{ij}\langle\nabla_j F_i\nabla_i F_j\rangle_{-ij}
                -\sinh J_{ij}
                     \langle\bar F_i^{(j)}\bar F_j^{(i)}\rangle_{-ij} .
$$
由 $\nabla_j F_i=\nabla_i F_j$，把 $2a_i a_j$ 写成 $a_i^2+a_j^2-(a_i-a_j)^2$ 即得 (1)。

## 有限时刻的提升

取 $M=\sum_i f_i\sigma_i,\ f_i\ge0$，$0<T\le\infty$。令
$$
      U_T=\int_0^T P_t M\,dt,\qquad
      H_T(a)=\sum_i a_i\nabla_i^*\nabla_i U_T,\qquad
      E_T=\langle U_T\mathcal L U_T\rangle .
$$
有限图不可约且 $M$ 均值为零，故无穷时间也有定义。对任意实表 $w$，
$$
     \langle H_T(a)\sigma(w)\rangle
               =\langle (M-P_T M)\sigma(aw)\rangle ,
       \qquad \sigma(w)=\sum_i w_i\sigma_i.                          \tag{2}
$$
确实在等式两边分别对左因子作分部，右侧用 $\mathcal L U_T=M-P_T M$。

写 $[a]=\max_{J_{ij}>0}|a_i-a_j|$，无边时取零。若每点接边总强度至多为 $J_*$，则
$$
 \boxed{\qquad
     \|H_T(a)\|_2^2
             \le \|a\|_\infty^2\langle M^2\rangle+C_{J_*}[a]^2 E_T ,
       \qquad
     E_T\le T\langle M^2\rangle .
       \qquad}                                                       \tag{3}
$$
对第一项，用 $F_i=\nabla_i U_T\ge0$ 和 $\nabla_i P_T M\ge0$，则 (1) 首和至多
$$
     \sum_i a_i^2 f_i\langle F_i\rangle_{-i}
        \le\|a\|_\infty^2\langle M(M-P_T M)\rangle .
$$
第二项对两份平均作平方和上界，
$\langle(\bar F_i^{(j)})^2\rangle_{-ij}\le e^{J_*}\langle F_i^2\rangle_{-i}$，因为补回 $j$ 的接边权至少 $e^{-J_*}$。用 $\sum_j\sinh J_{ij}\le \sinh J_*$ 及 $\sum_i\langle F_i^2\rangle_{-i}=E_T$ 即可。最后用谱乘子 $(1-e^{-T\lambda})^2/\lambda\le T$ 得 (3) 次式。

特别 $T=\infty$ 时，$E_\infty=\langle M\mathcal L^{-1}M\rangle$。令 $k=Kf$，由 (2) 把 $H_\infty(a)$ 正交投影到单点磁腿张成的空间，即得
$$
            (ak)^{\mathsf T}L(ak)
                \le\|a\|_\infty^2\langle M^2\rangle
                         +C_{J_*}[a]^2\langle M\mathcal L^{-1}M\rangle .
                                                                    \tag{4}
$$
这也适用于 $K$ 在包含 $f$ 支撑的任一子集上的主子阵和该主子阵之逆，只需缩小投影空间。

## 三维磁窗

取三维最近邻球面模型，固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态上假设 W，取[纯牛顿平台](../plateau/selector.md)的可积纪录。先送充分大偶周期图的热力学极限，再送 $R$，下文的上极限均按此顺序。给定所有点所有轴的绝对值，只取固定实色 $X$ 的符号图，令
$$
      J_{ij}=\beta_*|s_i^X s_j^X|\mathbf1_{\{i\sim j\}},\qquad
      d_i=\frac{\sqrt2\, |s_i^X|}{R^3\sqrt{g_R}},\qquad
      X_R(v)=\sum_i d_i v(i/R)\sigma_i .
$$
这里 $g_R$ 和[光滑乘法](../plateau/derivative.md#条件核与系数)相同。用 $\mathbb E$ 平均绝对值表。取光滑紧支实窗 $v$，取 $M=X_R(v)$，从条件平衡律出发作上面的单点更新。对每个固定 $0<C<\infty$ 有
$$
       \boxed{\qquad
         \mathbb E\langle M(I-P_{C R^2})M\rangle\longrightarrow0 .
       \qquad}                                                       \tag{5}
$$
这就是两个时刻磁窗改变量的二阶矩的一半。等价地，若 $\nu_M$ 为 $\mathcal L$ 在 $M$ 上的谱测度，则每个固定 $\epsilon>0$ 都有
$$
                 \mathbb E\nu_M([\epsilon/R^2,\infty))\to0 .
$$
正反两向由谱乘子 $1-e^{-CR^2\lambda}$ 和一致的二阶矩即得。

先取 $v\ge0$。固定一座包含支撑的有界开盒，取光滑紧支 $a$ 在盒内等于第一坐标。对格点使用按 $i/R$ 缩放的 $a$，故 $[a]\lesssim1/R$，且在充分大的周期盒上没有跨缝代价。按[一次导数公式 (1)](../plateau/derivative.md#条件核与系数)取依赖绝对值表、支在该盒内的随机测试 $w$，有
$$
       \mathbb E\langle X_R(w)^2\rangle\to0,\qquad
       \mathbb E\langle(X_R(aw)-M)^2\rangle\to0 .                    \tag{6}
$$
这里先固定构造 $w$ 的有限尺度数，最后才令尺度数趋无穷。由 (3) 取 $T=C R^2$ 有 $\mathbb E\|H_T(a)\|_2^2\lesssim_C1$。对 (2) 以 $d_i w(i/R)$ 代 $w_i$，再由 (6) 及 Cauchy 得
$$
       \mathbb E\langle M(M-P_T M)\rangle
         =\mathbb E\langle H_T(a) X_R(w)\rangle+o(1)\to0 .
$$
有号 $v$ 可写成两个非负光滑紧支窗之差，以 $I-P_T$ 半正定即可。注意没有对 $P_T M$ 的线性作假设。

证明还给出一个自适应版本。对 $v\ge0$，$T$ 可按绝对值表选择，包括取无穷，只要 $E_T/R^2$ 在这些表上为紧的，仍有 (5) 的结论。先限制到 $E_T\le A R^2$ 用同一证明，再令 $A\uparrow\infty$ 即可。补事件上用 $0\le\langle M(M-P_T M)\rangle\le\langle M^2\rangle$ 及磁四阶矩。
