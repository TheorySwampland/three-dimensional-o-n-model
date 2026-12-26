# 只读一个分量的双面预测与壳内振幅

研究推导，待复核。三维最近邻零场铁磁单位球面，$N\ge3$，取偶周期立方极限，$\beta\in\mathcal D_N$ 且 $m_*=0$。$X,Y,Z$ 表示三根正交内轴，$G(x)$ 是点积二点，$g(r)=G(r e_1)$，$Q_R=\{|x|_\infty\le R\}$，$X_R=\sum_{Q_R}G$。下文 $X_i$ 下标为格点时表示自旋分量，下标为半径时表示盒和。置
$$
         u=X_R/R,\qquad f_i=\frac{\mathbf1_{Q_R}(i)}{\sqrt{R^3 X_R}},
            \qquad X_f=\sum_i f_i X_i .
$$

## 读数

选整数 $k\in[2R,3R]$ 和 $b\in[5R,6R]$。记 $d_i=|i|_\infty$，
$$
    S=\{i:k<d_i<b\},\qquad
      L_-=\{d_i=k\},\quad L_+=\{d_i=b\},\quad L=L_-\cup L_+.
$$
在 $S$ 上读出全部 $X_j$，另在两面 $i\in L_\pm$ 读出
$$
    P_i=\sqrt{t_i} X_i+W_i,\qquad t_i=t_\pm\in[1,2].
$$
噪声是独立标准高斯。整份记录记作 $\mathcal F$，预测 $H=\mathbb E[X_f\mid\mathcal F]$。在所有允许的 $k,b,t_-,t_+$ 上作乘积均匀平均，记为 $\operatorname{Av}$。

给出预测的一个具体函数版本。记
$$
  v_i=\sqrt{t_i}P_i+\beta\sum_{j\in S:j\sim i}X_j\quad(i\in L),
                \qquad a_j=X_j^2\quad(j\in S).
$$
则 $H=H(v,a)$，定义
$$
     D_i=\partial_{v_i}H,\qquad A_j=\partial_{a_j}H,\qquad
     \mathcal R=2\sum_{j\in S}\mathbb E[Z_f Z_j X_j A_j].
$$
$D_i$ 正好是 $\operatorname{Cov}(X_f,X_i\mid\mathcal F)$。$A_j$ 求导时固定两面的 $v$，不把接触面的直接场另算进去。下文说明光滑性与体极限的约定。

## 结论

有只依赖模型参数的正常数 $c,C$ 使
$$
 \boxed{\begin{aligned}
      c u^{-2}\le M:=\mathbb E H^2&\le C ,\\
      \operatorname{Av}\sum_{i\in L}\mathbb E D_i^2&\le C/R,\\
      \operatorname{Av}|M-\mathcal R|&\le C R^{-1/6}u^{1/3}.
 \end{aligned}}                                                     \tag{1}
$$
特别是在任何 $X_R=o(R^{15/14})$ 的序列上，$\operatorname{Av}|1-\mathcal R/M|\to0$。所以在此反设下，远处磁窗的预测必须从保持两个面场不变时的内部振幅导数取得几乎全部旋转响应。反过来，若对所有充分大 $R$ 能证 $\operatorname{Av}\mathcal R\le (1-c_0)\operatorname{Av} M$，其中 $c_0>0$ 固定，则 $X_R\gtrsim R^{15/14}$。还未证明振幅项的这个上界。

[整层观测](../xy/slice.md)读的是所有分量，对面场求导时有两半条件独立。这里只读一根轴。留下另外两轴使[记录分部积分](../xy/stein.md#每个固定内轴上的投影)的系数是真实后验二点，而且能用二荷矩。代价是壳内的振幅仍可从两面以外传递信息。

## 有限图的旋转

先在充分大的偶周期图上工作。给定 $X_j$ 后，$j\in S$ 的余坐标是半径 $\sqrt{1-a_j}$ 的球面变量。所有在 $S$ 内的第一轴作用只是常数。连接 $S$ 到其余点的第一轴作用和观测密度中含自旋的项恰给
$$
          \sum_{i\in L}(v_i X_i-t_i X_i^2/2).
$$
其余轴的作用只通过振幅依赖已读数值。逐点把 $S$ 内余坐标反号，不改变该点积分，所以条件分子分母关于每个 $\sqrt{1-a_j}$ 都是偶整函数。实际参数上分母严格正，由此取对 $a_j$ 的光滑版本。对固定有限图，导数可直接在条件积分中计算。即使 $v$ 无界，各项关于旋转的一阶导数也有只依赖有限图的界。对 $a_j$ 的导数可先单独积掉该点，余坐标的入射场有一致上界，球面 Laplace 变换在该紧集上的对数对平方半径的导数有界。

把全部自旋同时绕 $XZ$ 平面旋转，使 $X_i'=Z_i,Z_i'=-X_i$，观测噪声保持不动。对 $Z_f H$ 微分，用 $\mathbb E[X_f H]=M$，得
$$
     M=\sum_{i\in L}\mathbb E\left[
            Z_f\left(t_i Z_i+\beta\sum_{j\in S:j\sim i} Z_j\right)D_i
                     \right]+\mathcal R .                           \tag{2}
$$
这一步没有把已读单轴的外侧当作条件独立的完整截面。

## 两面的导数预算

对固定 $k,b$，$M$ 随两份精度增加。沿一面有
$$
                \partial_{t_\pm}M=\sum_{i\in L_\pm}\mathbb E D_i^2 .
                                                                    \tag{3}
$$
这是高斯信道的微分式。把已有记录保留，另读 $\sqrt\epsilon X_i+W_i'$。两份记录正交变换后只增加精度 $\epsilon$。更新预测量的一次项为 $\sqrt\epsilon\sum_i D_i W_i'$，均方余项为 $O(\epsilon^2)$，因固定图自旋有界。新旧预测的二阶矩差等于更新的二阶矩。取极限即得 (3)。

对内面固定 $b,t_+$，精度从零到无穷的增加量，正是从已读 $k<d_j<b$ 到再读 $d_j=k$ 的增量，外面记录不变。按 $k$ 求和望远镜。外面固定 $k,t_-$ 同理。两次总增量各至多 $\mathbb E X_f^2$。这给 (1) 的导数界。允许在有限图上先作全部运算再送体积。

## 未读平面的矩

对 $j\in L$ 或其邻点，记
$$
            T_j=\mathbb E[Z_f Z_j\mid\mathcal F],\quad
            z=Z+\mathrm iY,\quad C(f,j)=\langle z_f\bar z_j\rangle .
$$
对任意只读第一轴的记录，均有
$$
   T_j\ge0,\qquad \mathbb E T_j=C(f,j)/2,\qquad
                 \mathbb E T_j^4\le C\, C(f,j)^2 C(f,f).           \tag{4}
$$
事实上给定全格 $YZ$ 两轴外的坐标，再给观测噪声，余下为给定各半径的铁磁圆周。其条件二点记为 $C_a$，于是 $T_j=\tfrac12\mathbb E[C_a(f,j)\mid\mathcal F]$。由[双角后再用余弦比较 (2)](../../../ising-to-o-n/work/non-gaussianity/continuation/response/all.md#一条桥以后的一根探针)，
$$
    \mathbb E C_a(f,j)^4
         \le \langle z_j^2\bar z_f^2 |z_f|^2\rangle
         \le C\, C(f,j)^2 C(f,f).
$$
末项由[真空抽对](../../../ising-to-o-n/work/large-charge/labelexchange.md#多标签交换)在非负权下先抽出唯一的 $z_f$，再抽出一枚 $z_j$。故 (4) 由条件 Jensen 成立。

## 壳和体积极限

在极限态 $C(f,f)\le C$，用 $X_{2R}\le C X_R$。[轴界与放大](interval.md#零场输入与选管径)给 $C(f,j)\le C\sqrt{u}/R$，因为 $j$ 距起窗至少 $R-1$。由 (4) 一次矩与四次矩插值，
$$
        \mathbb E T_j^2\le C u^{2/3} R^{-4/3}.
$$
对 (2) 的首项先取给定记录的期望，再对位置和记录用 Cauchy。两面及一层邻点有 $O(R^2)$ 个位置，重数有界。配合 (3) 得到 (1) 末行。

最后用 $3R<d_i<5R$ 上第一轴之和除以 $\sqrt{R^3 X_R}$ 作记录中的线性测试，其二阶矩有界。它与 $X_f$ 的相关至少为 $cR/X_R$，因为两窗间[逐向旋转 (1)](../neutrality/rotation.md#结论)和 $g(d)\ge c d^{-2}$ 给 $G(i-j)\ge c R^{-2}$。这就给出 $M$ 的下界。

所有极限先固定 $R$。说明条件读数的传递。将已读壳 $S$ 内的自旋先按独立球面替换，固定外部，其余条件积分的相对权只含有限条边。消去壳内各点已读坐标的先验边缘后，未归一分子分母在实参数紧集上一致收敛，因为只需壳与其一层邻点、起窗的联合律。具体可先在原测度中乘回所有触壳边的负指数，再把这些边按上述条件值重新接上，乘数在固定 $R$ 下上下有界。对振幅求导可用前述偶整函数的紧集收敛。归一分母在实紧集有正下界。$H,D_i,A_j$ 在固定 $R$ 上都有一致界，观测的高斯尾可一致截去。故各式传给原偶周期极限，不需对任意边界的态作假设。
