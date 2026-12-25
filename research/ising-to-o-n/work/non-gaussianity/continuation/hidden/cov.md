# 余图二点的整张协方差和固定分割

**研究推导，待复核。** 取[追加独立对](append.md)的方窗与场，$N=3,4$。下文取 $s$ 在固定正紧区间，$L=s/(2\tau)$，$\tau=\sqrt d\to0$。用 $\mathcal B_s$ 读全部实际路径和时间，令
$$
       W^a_{ij}=v_iK^a_{ij}v_j,\qquad W_{ij}=v_iK_{ij}v_j,
       \qquad Z_{ij}=W^a_{ij}-W_{ij}.
$$
这里 $W$ 是原图端点对概率。$W^a$ 未归一，总质量为 $V_a$。以下仅在估计原图分割、二点密度时使用方窗的谱假设。

## 逐项取绝对值的二阶估计

有
$$
    \boxed{\quad \sum_{i,j,k,l}
              |\mathbb E_{\mathcal B_s} Z_{ij}Z_{kl}|\lesssim\tau .\quad}        \tag{1}
$$
关键是扣掉余图的两桥亏损以后，剩下的一项可以在给定振幅时按另一张单色表的差分控制。这里绝对值仍在期望外面。

取与场正交的两根实轴 $U,V$，场轴记作 $X$，均用 $Y$ 单位。记
$$
    F^a_{ij,kl}=\langle U_i U_j V_k V_l\rangle_a,\qquad
    E^a_{ij,kl}= K^a_{ij} K^a_{kl}- F^a_{ij,kl}.
$$
由[零场两块反序](../../../os/vector/cluster.md#振幅单调差与正链权)，把 $U,V$ 放在不同块，得 $E^a\ge0$ 逐项成立。四腿各乘相应的 $v$ 再求和，以旋转不变性得 $d_a$。由[强场余图 (1)](flow.md#结论)，其均值为 $O(\tau)$。初图 $E^0$ 的加权总和是 $d$。

另一方面由场桥展开，$\mathbb E F^a_{ij,kl}=\langle U_i U_j V_k V_l\rangle_t$，$t=\sqrt{2L}$。现在改把 $U,V$ 放在同一个 XY 块，互补块含 $X$。记第一块的平方振幅为 $r$，将第一块四腿给定 $r$ 的条件矩记为 $p(r)$，把四腿全换成 $U$ 的记为 $P(r)$。[振幅单调差 (3)](../../../os/vector/cluster.md#振幅单调差与正链权)说 $P\pm p$ 都递增。实场引入的条件配分比随 $r$ 递减，因另一块是 Ising 或 XY，对指数展开的非负偶项逐项用单调性即可。零场振幅满足 FKG，故
$$
   |\mathbb E F^a_{ij,kl}-F^0_{ij,kl}|
    \le \langle U_i U_j U_k U_l\rangle_0
                              -\langle U_i U_j U_k U_l\rangle_t .
$$
再乘四个 $v$ 求和。由 [Ward 及配对](flow.md#加入独立时刻)，记号沿用该页，右侧之和为
$$
   3(1-d)-3P_0''(L)/P_0(L)
       =3(1-d-C_0(L)^2+B_0(L))\le 6Ld .
$$
确实给 $U$ 再加同窗场 $b$，配分是 $P_0(L+b^2/2)$，四次导数正给此式。合并三项，$\mathbb E W^a\otimes W^a-W\otimes W$ 的一范数为 $O(\tau)$。最后[横向二点比较 (2)](../space/bridge.md#单层试验)给 $\|\mathbb E W^a-W\|_1\le Ld$，即证 (1)。

## 可以分辨多少个端点事件

给任一事先确定的端点对空间分割 $D_1,\ldots,D_m$，不要求是两个空间分割的积。把 $W^a$ 换回概率 $\gamma^a=W^a/V_a$。有
$$
    \mathbb E\sum_{b=1}^m|\gamma^a(D_b)-W(D_b)|
                                     \lesssim\sqrt{m\tau}.
                                                                    \tag{2}
$$
未归一时对每格先平方求均值，再对格求和，由 (1) 至多 $C\tau$。用 Cauchy 得结论，归一化只多付 $\mathbb E|1-V_a|\lesssim\sqrt\tau$。同理对任一事先固定的 $|F|\le1$ 有
$$
             \mathbb E|\gamma^a(F)-W(F)|^2\lesssim\tau .
$$
这些上界一致于事先选定的格点级测试。特别可对任意 $o(1/\tau)$ 个事先给定的测试同时要求误差的最大值趋零，或先把两个端点各粗化到 $o(\tau^{-1/2})$ 格再用总变差。最后的测试可以随已读桥在这些格上任意选择。

例如令 $r^a$ 为 $\gamma^a$ 的边缘，$\pi_i=v_i^2$ 为 $W$ 的边缘。方窗的[二点谱条件](../../../dimer-hit/projected.md#略超临界的余迹)给 $W\ge\alpha\,\pi\otimes\pi$。对预选的 $o(1/\tau)$ 个集合，或对某个预定的 $o(\tau^{-1/2})$ 格空间分割的任意并，依概率同时有
$$
        \gamma^a(S,S^c)\ge\alpha r^a(S)(1-r^a(S))-o_{\Pr}(1).
$$
因此[分割检验](mix.md#两个检验)中可能失败的分割不能只依赖这些格。又 $\|K\|_{\rm F}^2$ 一致有界，即原图密度相对 $\pi\otimes\pi$ 有界于二阶范数。对同一粗化，取决于余表的任意格子对集合 $D$ 也有
$$
  \gamma^a(D)\le C\sqrt{(r^a\otimes r^a)(D)}+o_{\Pr}(1).
$$
只须先对 $W,\pi$ 用 Cauchy，再用 (2) 同时替换端点律和两个边缘。故两个粗化检验都通过，包括按自身联合抽样的粗化密度紧性。这个结论没有给单点尺度的紧性。

## 为何整张二阶界仍不足

取偶数 $n$ 个位置，$\pi$ 均匀，$W=\pi\otimes\pi$。从恰有一半正号的符号列 $\sigma$ 中均匀抽一列。令
$$
 W^a_{ij}=n^{-2}(1+(1-1/n)\sigma_i\sigma_j).
$$
这是正项半正定矩阵，总质量和边缘恰为一及 $\pi$。(1) 的左边为 $O(n^{-2})$。确实 $b_k=\mathbb E\prod_{i=1}^k\sigma_i$ 满足 $b_0=1,\ (n-k+1)b_k=-(k-1)b_{k-2}$，将前 $k-1$ 枚之积乘 $\sum_i\sigma_i=0$ 即得。四下标互异时付 $|b_4|=O(n^{-2})$，恰三个互异时付 $|b_2|=O(n^{-1})$，其它只有 $O(n^2)$ 项。可是按符号分成两块，两边质量都等于 $1/2$，跨块质量趋零，尽管相对密度至多二。此例只是随机矩阵，未实现为物理余图。它说明需要再利用余图生成的结构，才能把 (1) 提升到对任意依赖旧桥的分割的估计。
