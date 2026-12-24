# 条件横向核的大谱只按泄出的对角量计费

**研究推导，待复核。** 沿用[弱轴旋转](weaker.md)中 $N\ge4$ 的易平面图、稀疏高斯记录及符号。该页 (5) 中的 $p/r$ 来自对整个高频谱一次估计。如果先按 $K_{ij}$ 的大小选用两个不同尺度，且让大谱的一部分按场腿求和，就能在大多数端点上把这项费用乘以 $M^2$。这里给出具体矩阵计算及新的适用区间。低磁化端的异常费用仍是问题。

## 先分出谱，再保留对角

令 $\ell=\log(2/h)$，$0<h\le p\le 1/2$，$t=h/p$，$t\ell\le M^3$。取 $\sqrt p\le r\le c_0 M^2/\ell$，$c_0$ 固定充分小。按[谱估计](weaker.md#二值探针下的谱估计)取分块平均 $Q$，$P=I-Q$。用 $C$ 表示不读参数和体积的常数，可逐式改变。$h$ 在正紧区间时，所有余项一致消失。

存在逐记录的非负表 $d_i$ 和矩阵 $E$，满足
$$
 \begin{gathered}
  |K_{ij}|\le
    (\sqrt{(Q K Q)_{ii}}+\sqrt{d_i})
    (\sqrt{(Q K Q)_{jj}}+\sqrt{d_j})+|E_{ij}|,\\
     \frac1V\mathbb E\sum_i d_i\le C p/r+o_V(1),\qquad
              V^{-1}\sum_{ij}|E_{ij}|^2\le C r^{-2}.                \tag{1}
 \end{gathered}
$$
事实上以 $U=K^{1/2}$ 的各列表示 Gram 向量，分解
$$
      U=U Q+U P J+U P(I-J)=V_1+V_2+V_3,
$$
其中 $J$ 为 $P K P$ 上大于 $C'/r^2$ 的谱投影，常数取[探针下的谱截断](weaker.md#二值探针下的谱估计)中的值。取 $d_i=(V_2^*V_2)_{ii}$。其总和正是大谱的迹，由该截断和新旧记录互信息有 (1) 的均值上界。令 $E=V_3^*U+(U-V_3)^*V_3$。由 $\|V_3\|^2\le C'/r^2$、$\operatorname{tr}K\le V$，有最后一式。其余部分正是 $V_1+V_2$ 的 Gram 矩阵，得到逐项式。

## 两个尺度

仍取 $A=\mu(X_i^2-W_i^2)$，$P_0=p M^{-4}\ell$。另取 $\sqrt p\le y\le c_0 M^2/\ell$。则
$$
 \boxed{\begin{aligned}
   \frac{hM}V\operatorname{Var}\sum_iY_i^2\le C\bigg[
     \frac tM + A r\ell+\frac{M^2 p}r+\frac h{M r^2}
       + M^2\ell P_0+\sqrt{y\ell}\,P_0
       +\frac p y+\frac{h/M+pP_0}{y^2}+h^5
                      \bigg]+o_V(1).
 \end{aligned}}                                                     \tag{2}
$$
为简化式子，在此加上 $y\le c_0 M^2/\ell$ 的原限制，后面逐项的计算不要求 $y\le r$ 或 $r\le y$。

同[两点强制](weaker.md#低频保留实际二次谐波)，只须在 $i\ne j$ 且 $i,j\notin S$ 的和中估计
$$
              \frac hV \mathbb E\sum_{ij} M R_{ij}^{a_{ij}}.
$$
第一端点异常、抽样偏差的大尾及对角费用已在 $C(t/M+M^2\ell P_0+h^5)+o_V(1)$ 以内。对第二端点异常在尺度 $y$ 上完整用[弱轴原估计](weaker.md#低频保留实际二次谐波)，代价至多
$$
        C\left[\sqrt{y\ell}\,P_0+p/y+(h/M+pP_0)/y^2+h^5\right]+o_V(1).
$$
余下两端都正常，且第一端 $b_i^{a_{ij}}\le CM$。若 $K_{ij}> M^2/16$，仍取尺度 $y$。用[同一原估计](weaker.md#低频保留实际二次谐波)中的尾部删除及 $(Q_yKQ_y)_{ii},(Q_yKQ_y)_{jj}\le C y\ell$，可令 $K_{ij}>2|(Q_yKQ_y)_{ij}|$。用原估计的 (4) 两行即可，被积费用已列出。

当 $K_{ij}\le M^2/16$，由 $m_i,m_j\ge M/2$、实场比较，有 $M_{ij}^{a_{ij}}\ge m_i m_j-2 K_{ij}\ge M^2/8$。简写 $H_{ij}=H_{ij}^{a_{ij}}$。因此
$$
                M R_{ij}^{a_{ij}}\le C H_{ij} K_{ij},\qquad
                M R_{ij}^{a_{ij}}\le C K_{ij}^2/M .
$$
这一步切换至尺度 $r$，删除 $(Q K Q)_{kk}>C r\ell$ 的端点 $k=i,j$ 仍只付 $C h^5+o_V(1)$。若 $K_{ij}\le2|E_{ij}|$，用后一式及 (1)，代价至多 $C h/(M r^2)$。否则在 (1) 保留两个对角量，得
$$
                M R_{ij}^{a_{ij}}\le C H_{ij}(r\ell+d_i+d_j).
$$
在当前两端都正常的和中，直接用 $H_{ij}\le C M K_{ij}$ 得
$$
                   h\sum_j H_{ij}\le C M^2,\qquad
                   h\sum_i H_{ij}\le C M^2.
$$
因此含 $d$ 的两项由 (1) 至多支付 $C M^2 p/r+o_V(1)$。仅剩 $r\ell$ 项，取[保留 $A$ 的行和](weaker.md#低频保留实际二次谐波)，
$$
          \frac hV\mathbb E\sum H_{ij}\le C(A+t M+t^2).
$$
其中后两项再乘 $r\ell$ 后并入 $C t/M$。故得 (2)。


## 按点选择尺度

还能把第二端异常和大 $K$ 部分的 $p/y$ 改成 $p/M^2$ 乘对数。方法是用同一批记录构造多张 (1)，逐点挑一张，再沿 $H$ 行和、$K$ 列和各付一次费用。下述版本在 $M$ 较大时有用。设
$$
    \sqrt p\le r\le c_0 M^2/\ell,\qquad
         \sqrt p\le c_0 M^3/\ell,\qquad t\ell\le M^3.
$$
则有
$$
 \boxed{\begin{aligned}
  \frac{h M}V\operatorname{Var}\sum_iY_i^2
        \le C\bigg[
           \frac tM+A r\ell+\frac{M^2p}r+\frac h{M r^2}
                     +\ell^4\left(\frac p{M^2}+\frac h{M^9}\right)
                     +h^5\bigg]+o_V(1).
 \end{aligned}}                                                     \tag{3}
$$

以下继续只考虑第一端 $i$ 正常、$b_i^{a_{ij}}\le C M$，简记 $b_k=b_k^{a_{ij}}$，$B_{ij}=M_{ij}^{a_{ij}}$，$A_i^*=M_{ii}^{a_{ii}}$，$H_{ij}=H_{ij}^{a_{ij}}$，$R_{ij}=H_{ij}^2/B_{ij}$。有
$$
                H_{ij}\le\tfrac12 b_j .
$$
事实上由[两路标记 (1)](../anisotropy/virtual.md#条件图和一对标签)的同一配对，
$$
     2 H_{ij}
        =\langle (W_i^2-Z_i^2)W_j W_{a_{ij}}\rangle
        \le\langle W_i^2 W_j W_{a_{ij}}\rangle\le b_j .
$$
末步只需完整给定平面外资料及角图中各坐标绝对值，用 $W$ 符号的非负二点。从[第一端的二阶主子式 (3)](../anisotropy/modulus.md#有限体积的目标)、$A_i^*\ge c M^4$ 以及 $H_{ij}\le C M K_{ij}$，得到
$$
    B_{ij}\ge c A_i^* b_j/M,\qquad
    M R_{ij}\le C K_{ij}/M .
$$
所以 $m_j\le M^3/4$ 时按 $j$ 求列，用 $h\sum_i K_{ij}=m_j$，总费用至多 $C M^2 P_0+o_V(1)$。现在只剩 $m_j>M^3/4$，此时
$$
 \begin{aligned}
      M R_{ij}&\le C K_{ij}^2/m_j,\\
      M R_{ij}&\le C (M^3/m_j)\,K_{ij} H_{ij}/A_i^*
                                      \le C K_{ij} H_{ij}/A_i^*.
 \end{aligned}                                                       \tag{4}
$$
故 $j$ 异常且 $K_{ij}\le M^2/16$ 时仍由列和至多支付 $C M^2 P_0+o_V(1)$。$j$ 正常且 $K_{ij}\le M^2/16$ 上沿用 (2) 的尺度 $r$ 部分，不动。

考虑所有 $K_{ij}>M^2/16$、$m_j>M^3/4$ 的余项。以 $v_0=c_0 M^3$ 起，取二进尺度 $v=v_0,2v_0,\ldots$，直至首次不小于一。可按需将 $c_0$ 取得更小。对每个 $v$，以块参数 $v/\ell$ 采用 (1) 的分解。这里 $v/\ell$ 不要求小于 $c_0 M^2/\ell$，因为 (1) 的谱截断只用 $\sqrt p\le v/\ell\le1$，并未用磁化均值的尾。可限于足够小的 $h$。对于 $Q_v K Q_v$ 的各自对角仍有上界 $C v$，只有概率 $O(h^{20})+o_V(1)$ 的例外。这是[块平均二阶读数](../anisotropy/posterior.md#带噪记录及带权平方和)的同一尾估计，也可直接用块平均 $W$ 减全图均值的次高斯指数矩和条件 Jensen，全图均值二阶矩为 $M/(hV)$。常数 $C$ 选得充分大即可，不读 $c_0$。有限个尺度上的所有例外端点均可删除，用 (4) 第一式、$m_j>M^3/4$、$h\sum_j K_{ij}^2\le1$ 和 $M\ge t\ge h$ 即知费用为 $O(h^5)+o_V(1)$。

对任一保留端点 $i$，取第一个使 $d_i^v\le v$ 的尺度 $v_i$。若此前无合格尺度，最后一档直接取 $U_i$ 自身为向量，长度平方至多一，正则余项为零。令 $n_v$ 为 $v_i=v$ 的点数，则
$$
          V^{-1}\mathbb E n_v
                      \le C p\ell/v^2+o_V(1)\quad(v>v_0).
$$
这是在前一档用 (1) 的第一矩。对固定两档 $v,w$，相应列向量分别按各自分解取前两项之和 $V_1+V_2$ 与余项 $V_3$，于是
$$
   K_{ij}\le C_1\sqrt{v w}+|E^{vw}_{ij}|\quad(v_i=v,\ v_j=w),\qquad
     V^{-1}\sum_{ij}|E^{vw}_{ij}|^2\le C\ell^2/v_0^2 .
$$
确实两边仍然使用同一个 $K^{1/2}$ 的列，余项含至少一个范数至多 $C\ell/v_0$ 的算子，与 (1) 的计算相同。最后一档统一使用原列即可。若 $K_{ij}>2 C_1\sqrt{v w}$，由 (4) 第一式总共只付 $C h\ell^4/M^9$，因为档数是 $O(\ell)$。

现在 $\sqrt{v w}\ge c M^2$，按 (4) 第二式、[行和 (13)](../anisotropy/modulus.md#划分端点)及 (4) 第一式的列和分别支付。固定两档的费用至多为
$$
            C\sqrt{v w}\,V^{-1}
                    \min\{\mathbb E n_v,\mathbb E n_w\}.
$$
事实上 $h\sum_j H_{ij}\le C A_i^*$。在较大那一档，尺度严格大于 $v_0$，这只须一开始让 $c_0$ 充分小。上式故至多为
$$
       C p\ell\sqrt{v w}/\max\{v,w\}^2+o_V(1)
           \le C p\ell/M^2+o_V(1).
$$
合各档即得 (3)。

例如取任意 $20<q<21$，$u=(h M)^{1/q}$，在 $M\ge u$ 的区域取
$$
            t=M u^8,\qquad p=u^{q-8}/M^2,\qquad
                         r=c_0 u^4/\ell .
$$
于是 (3) 给
$$
          \frac{h M}V\operatorname{Var}\sum_iY_i^2
                    \le C_q(u^8+u^4 A)+o_V(1).
$$
同一式还用于 $M\ge u^{1+\epsilon}$，只需 $0<4\epsilon<q-20$。这个场区间比[局部缺口](deficit.md)中采用的 $q>68/3$ 强，但后者在 $M$ 低至 $u^2$ 时也能用。不能直接把本页的 $q$ 代入易平面压强结论。
