# 中心一步的导数具有共同的驻定配对

**研究推导，待复核。** 取[中心形式图及真实柱](center.md)，$T(z)=z+f(z)$，$x=\Phi(z)$，$x$ 上的一步为 $x+F(x)$。采用[保留中心空格的通道](../relative/lift.md#改动一枚输入)。先说明该选择的相容性。

在[逐档的固定更新 (6)](../interior/ladder.md#固定的正向更新)中将正中央一枚输入对 $Z^K$ 的标记贡献换为零，噪声不变。若原来这一位已经不活动，则不作更换。初次生成粗字母的核不再读中心，其后补读仍可读该位。中心位的确定性标记改动对输出为 $O(b^{h_0-3})$，核间比较保留[省去一位的收缩余量](../relative/lift.md#改动一枚输入)，稀疏权仅为固定常数。若连 $Z^K$ 一同公开，则高斯均值之差至多 $C\sqrt H b^{h_0-3/2}$。固定 $H$ 后增大 $b$，这项在固定数量粗胞上总变差任意小，允许同时给出全部细字母及其余私有数。在更细的局部检验中，已知细输入的给定区域可以把这一个私有噪声直接平均；未预给时可用同一总变差比较。每个检测格及其固定倍邻域至多碰固定多枚此种位。取整、量化保持这个不读输入的性质。空间群、有限二面群、[真壁一阶收缩](../analytic/cover.md#真壁收缩与逐档补读兼用)都保留，因中心求积权为零仍是有界掩膜且只改了一位。故可从头在这一共同规则上应用[真实一步](update.md)。

## 先求导再取驻定商

任取一份实有限局部代数 $\mathcal A$，剩余域实，把 $z$ 代入其极大理想，满足 $f(z)=0$。因此 $W(z)$ 给一份[驻定势](center.md#两份形式图)。以下的 $DT,DW$ 都在代入以前计算，任意有限阶均可先多取一阶。记
$$
          \mathscr P X=\sum_{e\in J_b}\mathscr L(W(z))\tau_e X,
    \qquad K=\mathscr J_3 P_{\rm c} DW .
$$
这里 $P_{\rm c}$ 是[形式整格势一步在一处的谱投影](../relative/variation.md#正式中心和局部标记的比较)，$\mathscr J_3$ 是局部测试的三次标记读数。维三标记的一步幺幂矩阵记作 $U_{\rm loc}$，避免与实势提升 $U$ 混淆。则
$$
             \boxed{\quad K\,DT=U_{\rm loc}K,\qquad K(0)=1.\quad}    \tag{1}
$$

对[中心方程 (1)](center.md#两份形式图)第一行求导，再在 $\mathcal A$ 中用 $T(z)=z$。由[省根预测的导数 (7)](../relative/variation.md#势的条件协方差)和[更新的根梯度 (4)](../weakform/upgrade.md#每一阶只验一次弱矩)，
$$
              \partial\big(\mathscr P DW-DW\, DT\big)=0 .
$$
这个求导不要求每个变化方向都保持驻定。由[形式谱的零梯度相容](../relative/variation.md#记号与结论)，$P_{\rm c}$ 保持零根梯度。又在其像上 $\partial$ 单射。确实模极大理想后即[实三次单射](../modulus/detect.md)，若存在核元，取在极大理想幂过滤中首个非零分量就会给实部核。

于是 $P_{\rm c}DW$ 使 $DT$ 与 $\mathscr P$ 的中心部分交织。由[正式标记同构 (1)](../relative/variation.md#记号与结论)即得 (1)。零次读数为 $J U=1$，故 $K$ 可逆。由 $\Phi(T(z))=\Phi(z)+F(\Phi(z))$ 再得
$$
        K_x(1+DF)=U_{\rm loc}K_x,\qquad
                          K_x=K (D\Phi)^{-1}.                       \tag{2}
$$

## 全部有限弧上的同一配对

在 $\mathcal A_m=\mathbb R[[x]]/(F,\mathfrak m^{m+1})$ 上取 $z=\Phi^{-1}(x)$。它满足 $f(z)=0$。用[固定点标记的二点核](../relative/product.md#逐级细分点上的极限)，取一个坐标单位方向 $e$，写 $H(a,b)=K_{\rm field}(0,e;a,b)$。定义
$$
                         G_m=K_x^{\mathsf T} H K_x.
$$
二点核、正式投影、逆矩阵及归一不变泛函全都在同一份 $\mathcal A_m$ 上计算。有限代数商映射或投到一份复弧与每个步骤交换，因为有限阶幺幂计算及有限维系数的极限都相容，驻定泛函又唯一。实部 $G_0$ 是严格正定的，正是实三次内积在 $D\Phi(0)$ 下的换基。

任一有限复弧通过 $\mathcal A_m$ 代入后，[单轴互易 (1)](../weakform/reciprocity.md)给 $H=H^\mathsf T$ 及 $H U_{\rm loc}=U_{\rm loc}^{\mathsf T}H$。用 (2) 即得
$$
              G_m=G_m^{\mathsf T},\qquad
              G_m DF=(G_m DF)^{\mathsf T}
$$
在[可由一元弧分开的共同商](../weakform/jet.md#只取能被一元弧分开的商)上成立。

取 $G_m$ 的对称部分，不改变各弧等式。按[复弧整依赖及形式截断](../relative/finite.md#从形式配对取得-3)得到每个固定 $m\ge2$ 上的实对称矩阵多项式 $B_m$，常数项 $G_0$ 共同，且
$$
  \boxed{\quad
    \left|\operatorname{skew}\!\left(B_m(x)\,D[F]_m(x)\right)\right|
                     \le C_m\big(|[F]_m(x)|+|x|^m\big).
        \quad}                                                      \tag{3}
$$
具体地，$G_m$ 本身随 $m$ 相容，故可先取共同形式矩阵提升。提升系数不唯一，只须按次修正到在较低次数彼此一致，因 $\mathcal A_{m+1}\to\mathcal A_m$ 的核来自 $\mathfrak m^{m+1}$。其反对称误差的各个分量在全部有限复弧上为零。用[弧判据](../weakform/jet.md#证明解析上盖)得整依赖，截到足够高阶后降回 $m$ 阶，正如所引有限阶证明。这里 $DF(0)=0$，故所有方向的[峰正性](../relative/direction.md#两种真实峰)都由 $G_0$ 给出。没有使用 $F$ 的收敛性，亦未从一元弧上的等式断言它在不可由弧分开的商上已经成立。
