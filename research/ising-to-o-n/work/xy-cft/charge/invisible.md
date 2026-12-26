# 同一低能带内所有有界磁窗特征函数都分不出的正交向量

**条件推导，待复核。** 取[倾斜柱](tilt.md)的三维临界自由 XY，假定非零全格距极限，$T=\mathcal T_R\to\infty$ 为无界纪录。用 $a_R$ 为该页的普通磁场单位，取实际纵场 $h=1/(R^3a_R)$。写
$$
       \delta=1-2\theta>0,\qquad
       K=\lfloor T^{\delta/8}\rfloor,
       \qquad L=\lceil T^{(1+2\theta)/4}\rceil .
$$
以下算子都在[原时间键中点](packet.md)的空间上，实偏移 $v$ 固定后，$P=B_{v,h}/\lambda_{v,h}$，$H=-\log P$。

## 磁测试与结论

令 $D$ 为时间卷积，$U$ 为层内横边势，$X$ 为第一分量层和，$A=e^{vQ/2}D^{1/2}e^{U/2}$，故 $B_{v,h}=A e^{hX}A^*$。给定常数 $C_0<\infty$，取任意 $0\le n\le C_0 R$、任意逐点实向量表 $|g_{t,x}|\le C_0 h$，记
$$
  \mathcal U(g)=
    \prod_{t=1}^n\left(\lambda_{v,h}^{-1}
         A\exp\left(hX+\mathrm i\sum_x g_{t,x}\cdot s_x\right) A^*\right).
$$
允许零表的时间段。每因子范数至多一。这里测试的是原自旋场的 Fourier 特征函数插入，双侧向量可变，未把任意向量的算子读数当作概率特征函数。

在[净荷左右平分](quantile.md)的至少 $cT$ 个不同偏移上，每个偏移都有 $K$ 枚正交单位向量 $w_a$ 满足
$$
 \boxed{\begin{aligned}
   w_a&\in\mathbf1_{\{R H\le T^{-\delta/8}\}}\mathcal H ,
      \\
  \sup_g\max_{a,b}
   |\langle w_a,\mathcal U(g)w_a\rangle-
      \langle w_b,\mathcal U(g)w_b\rangle|
       &\le C_{C_0} T^{-\delta/16}.
 \end{aligned}}                                                     \tag{1}
$$
向量可对所有固定 $C_0$ 共用，每个 $C_0$ 只影响起用的纪录大小。若只取 $d$ 个测试，存在同一能带内维数至少 $\lfloor K/4^d\rfloor$ 的空间，使每个测试在该空间的压缩按算子范数与某个标量算子相差至多 $C_{C_0}T^{-\delta/16}$。测试允许随柱改变。

## 互不相交的荷支撑

在[荷窗移动](packet.md#选偏移及移动试探向量)的好点 $j$ 上取 $\tau=1/2$。把那里 $k$ 换成 $K$，窗宽换成本页的 $L$。证明中只需 $K L=o(T)$，并未在选取中心或位移估计时要求 $L$ 是最后优化值。因此有 $K$ 个非负 Fourier 单位向量 $f_i$，荷窗两两相距至少 $4L$，若 $V_*$ 为由它们作列的等距算子，则
$$
          R V_*^*(1-P)V_*\preceq
       C\left(\frac{T^\theta}{L^2}+\frac{K^2 L^2}T\right)\mathrm{Id}
                 \preceq C T^{-\delta/4}\mathrm{Id}.                 \tag{2}
$$
第一项为 $O(T^{-1/2})$，第二项为 $O(T^{-\delta/4})$。这些向量尚未作谱截止。

## 对有界实源作荷偏移

固定实数 $0<|s|\le1$，有
$$
           \|e^{sQ}\mathcal U(g)e^{-sQ}\|
                               \le \exp(C_{C_0} T^\theta).
                                                                        \tag{3}
$$
采用[相位与实偏移](../../large-charge/narrow.md#以二次场代价移动偏移)的计算。$A$ 与 $Q$ 对易。中间乘算子经共轭以后，正、负一次谐波分别乘 $e^s,e^{-s}$。新指数的实部仍是实向量场对自旋的线性组合，逐点模至多 $C_{C_0}h$。虚部给酉乘子，可在两侧各保留实部一半按范数控制。因此新单步的范数至多为同一偏移下把此实向量场放入正传递所得的首值除以 $\lambda_{v,h}$。将实场按 Fourier 展开后逐项取模，任意方向均可放大至同一纵向正场 $C_{C_0}h$，因两侧 $A,A^*$ 在 Fourier 基中逐元非负。这些运算可以先对单个 Fourier 矩阵元进行，再使用时间卷积平方根的阶乘尾，得到有界的共轭延拓。最后对 $n$ 步用[纵场增压](tilt.md#统一增压与带内矩)，总代价至多为 $C_{C_0}T^\theta$。

在任意两个分离的荷窗之间取合适的 $s=\pm1$。因为 $L/T^\theta\to\infty$，(3) 给出
$$
    |\langle f_i,\mathcal U(g) f_j\rangle|
            \le e^{-4L+C_{C_0} T^\theta}\le e^{-3L}\qquad(i\ne j).
                                                                        \tag{4}
$$
此处在同一对 Fourier 向量上对**整张**时空表同时成立，允许高度振荡的确定权。

## 截谱与换基

设 $\Pi=\mathbf1_{\{RH\le T^{-\delta/8}\}}$。在其补空间上 $R(1-P)\ge\tfrac12 T^{-\delta/8}$。由 (2)，
$$
    \|(1-\Pi)V_*\|\le C T^{-\delta/16}.
$$
取 $W=\Pi V_*(V_*^*\Pi V_*)^{-1/2}$，它是带内等距算子且 $\|W-V_*\|\le C T^{-\delta/16}$。因 $\|\mathcal U(g)\|\le1$，由 (4) 得
$$
   \big\|W^*\mathcal U(g)W-
           \operatorname{diag}\big(\langle f_i,\mathcal U(g) f_i\rangle\big)
          \big\|\le C_{C_0} T^{-\delta/16}.
$$
将 $W$ 右乘归一离散 Fourier 矩阵，每列对任意对角表的二次型都是其对角平均，得到 (1)。

对指定 $d$ 个测试，将这些对角表的实部和虚部分成 $2d$ 个实表。取第一表的中位数，把两侧指标两两配对，在每对中取一个单位向量使该对角表读数恰为中位数。所取列两两支撑不交，故其余对角表压缩后仍对角。依次处理全部实表，每次维数至多损失到向下取整的一半，得所述同时标量压缩。

结论在正场、实偏移下。它没有把这些向量认成零场磁极限中的真空向量。若要由磁窗测试排除无界曲率，只须在该倾斜柱上给趋于零的 $R H$ 谱带内任意两正交态取得一致的磁测试分离。仅有固定阶磁矩的极限还未给此项。
