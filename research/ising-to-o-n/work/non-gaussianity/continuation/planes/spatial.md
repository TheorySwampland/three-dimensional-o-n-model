# 极点处空间不均匀部分的定量界

**研究推导，待复核。** 取[矩阵极限](pressure.md#假设与尺度)的 $N=3,4$、三维平方尾假设、$d\to0$ 的子列及 $K,v,\eta,W,T$。即便有额外高秩质量，它也必须具有与预言主项相同的空间分布，且对随半径变化的确定性测试亦然。

## 结论

用 $\mathbb E_W$ 表示按 $e^W$ 加权并归一化。对任意确定实表 $|a_i|\le1$，令
$$
 \bar a=\sum_i v_i^2 a_i,\quad B=\operatorname{diag}(a_i-\bar a),\quad
 \sigma=\|K^{1/2}Bv\|,\quad T(a)=\eta^2\sum_i a_iY_i{Y'_i}^{\mathsf T}.
$$
有与半径及 $a$ 无关的常数 $c,C>0$，使
$$
 \boxed{\quad
 \mathbb E_W\exp\left(
 c\,\frac{\|\operatorname{sym}(T(a)-\bar a T)\|_{\rm F}}
               {\eta^2+\eta\sigma}
 +c\,\frac{\|\operatorname{skew}T(a)\|_{\rm F}}{\eta}\right)\le C .
 \quad}                                                       \tag{1}
$$
对称与反对称部分各含因子 $1/2$。因此可同时测试 $m$ 个确定性表，$\|T(a)-\bar a T\|_{\rm F}$ 的最大值的 $L^p(\mathbb P_W)$ 范数至多为 $C_p\eta(1+\log m)$，$1\le p<\infty$。这包括窗的任意一组 $\log m=o(1/\eta)$ 的子集，不能直接取所有子集。若先取期望，则可选逐项符号，给出
$$
 \boxed{\quad
 \sum_i\left\|\eta^2\mathbb E_W Y_i{Y'_i}^{\mathsf T}-
                   v_i^2 \mathbb E_W T\right\|_{\rm F}\le C\eta .
 \quad}                                                       \tag{2}
$$

## 将二维块略微移到极点以下

有 $K\succeq0$、$\|K\|=1$、$K|_{v^\perp}\preceq (1-\gamma)I$、$\operatorname{tr}K^2\le C_0$，其中 $\gamma>0$ 固定。记
$$
       W_E(h)=\sum_i h_i Y_i^{\mathsf T} E Y'_i
$$
为正交投影 $E$ 在非负空间表上的耦合。先取 $E$ 的秩为二。令
$$
 t=\frac{c_0\eta}{\eta+\sigma},\qquad
 A=\operatorname{diag}(h_i)=(1-\eta^2)I\pm tB .
$$
两种符号均用。对充分大的窗和充分小的固定 $c_0$，$A$ 非负，且
$$
 \|K^{1/2} A K^{1/2}\|\le1-\eta^2/2 .                            \tag{3}
$$
确实在 $\mathbb R v\oplus v^\perp$ 上左上角为 $1-\eta^2$，右下不超过 $1-\gamma+2c_0$，非对角块范数为 $t\sigma\le c_0\eta$。对 $(1-\eta^2/2)I$ 减该矩阵用 Schur 补即得。第二特征值至多 $1-\gamma/2$，平方迹由 $0\le K^{1/2}AK^{1/2}\le 2K$ 有界。

由[任意阶点积比较](../../../dimer-hit/vector.md#任意阶点积比较)中两轴的逐色 Wick 界，两层各自对 $e^{W_E(h)}$ 的展开使用一次，得
$$
 \mathbb E e^{W_E(h)}
   \le \det(I-(K^{1/2} A K^{1/2})^2)^{-1}\le C\eta^{-2}.            \tag{4}
$$
确实将 $E$ 选为前两轴，展开中只出现两种实颜色的单层矩，均非负。替换为独立高斯颜色后先对第二层积分，再对第一层积分即为行列式。其首项用 (3)，余项用次谱隙及平方迹。只对 $E$ 加权而让正交补保持恒定。由[两块逐项比较](pressure.md#两块的联合密度比较)，
$$
 \mathbb E e^{W_E(h)+W_{I-E}(\mathbf1)}
   \le \mathbb E e^{W_E(h)}\ \mathbb E e^{W_{I-E}(\mathbf1)}
   \le C\eta^{-N}.                                               \tag{5}
$$
非负的空间系数不改变这一证明。第二个因子用[投影临界剖面 (3)](../../../dimer-hit/projected.md#记号与结论)。

由[矩阵极限 (2)](pressure.md#矩阵极限)及其紧性证明，
$\mathbb E e^W\gtrsim\eta^{-N}$ 且 $\mathbb E_W e^{b\|T\|_{\rm F}}\le C$，$b>0$ 固定。故 (5) 给
$$
 \mathbb E_W\exp\left\{
    \pm t\eta^{-2}\operatorname{tr}(E(T(a)-\bar a T))
                     -\operatorname{tr}(ET)\right\}\le C .
$$
用 Hölder 将指数乘一个小常数，再去掉末项即可。二维投影张成全部对称矩阵空间。确实若一个对称矩阵与它们全正交，在其特征基中每对不同下标的特征值之和均为零，故全为零。固定有限个投影作基，利用 $t\eta^{-2}=c_0/(\eta^2+\eta\sigma)$ 得 (1) 的对称部分。

## 各处不同的反对称扰动

设 $J^{\mathsf T}=-J$ 且 $\|J\|\le1$。令 $A_i=I+b_0\eta a_i J$，则 $\|A_i\|\le1+b_0^2\eta^2/2$。在拼接的空间和颜色坐标上用直和矩阵 $\bigoplus_i A_i$，两份独立样本的同阶矩张量相同。故
$$
 \mathbb E\exp\left(\sum_iY_i^{\mathsf T} A_iY'_i\right)
       \le \mathbb E e^{(1+b_0^2\eta^2/2)W}\le C\eta^{-N}
$$
对足够小的 $b_0>0$ 成立。第一步逐阶取算子范数，第二步用[两块极点上界](pressure.md#矩阵极限)。再除以 $\mathbb E e^W$ 并对两种符号和有限组反对称基用 Hölder，完成 (1)。最大值结论由并集界积分，(2) 由逐元素取期望后选择 $a_i$ 得到。

## 竖边位置的平方误差

在原始两层的指数级数中，把每个位置的竖边次数 $n_i$ 保留，取质量
$$
 \Pr((n_i)_i)=\frac1{\mathbb E e^W}\,
 \frac{\mathbb E\prod_i(Y_i\cdot Y'_i)^{n_i}}{\prod_i n_i!}.
$$
非负性由展开后每个矩均为两份相同实数的乘积。令 $n=\sum_i n_i$，有
$$
 \mathbb E\left|\eta^2\sum_i a_i(n_i-v_i^2 n)\right|^2
                      \le C(\eta^4+\eta^2\sigma^2+\eta^2\|B\|^2).    \tag{6}
$$
在级数上作两次对数变量的普通微分，左边恰为
$$
 \mathbb E_W\big|\operatorname{tr}(T(a)-\bar a T)\big|^2
       +\eta^4\mathbb E_W\sum_i B_{ii}^2 Y_i\cdot Y'_i .
$$
第一项用 (1)，第二项利用 $\mathbb E_W Y_i\cdot Y'_i\ge0$ 和迹的一阶矩即可。这里没有将给定自旋后的次数误当作参数可为负的 Poisson 变量。

**局限。** (2) 确定的是跨层二点矩阵的空间对角。即使全部这些均值都精确正比于 $v_i^2$，也未确定跨位置的矩阵元。例如空间矩阵 $\operatorname{diag}(v_i^2)$ 与 $vv^{\mathsf T}$ 均半正定，迹和对角相同，在 $v$ 上的二次型分别为 $\sum_i v_i^4$ 和一。它们只是线性代数例子。要应用[余迹判据 (8)](pressure.md#只需余迹在极点尺度下消失)，还需控制不同位置之间的相干性。
