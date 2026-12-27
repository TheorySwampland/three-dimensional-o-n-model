# 单列 Hessian 的符号平均和按二次谐波范数计的弱负部

**研究推导，待复核。** 用[单列判据](column.md)，给定真实可见列 $z$ 后，余下 $d$ 维球面图的长度为 $\sqrt{1-z_i^2}$。以下属于实际 Hessian 的检验，也允许对任意矩阵场单独使用。$W_z,Q_z$ 是给定 $z$ 后的[两种双线性式](mean.md)，$\mathcal W(A)=E W_z(A,A)$。

## 对每个矩阵元对给出条件

先设 $d\le4$。令 $u_i=|z_i|$，$\sigma_i=\operatorname{sgn}(z_i)$。给定 $u$ 后符号与隐藏块独立，符号是零场铁磁 Ising，$W_z,Q_z$ 的系数只读 $u$。写 $A=A(z)$。若对每两对位置有
$$
                      E[A_{ij}A_{kl}\mid u]\ge0,
                                                                    \tag{1}
$$
则
$$
          E Q_z(A,A)\le0,\qquad
        E\operatorname{Var}(C_A\mid z)\le 2d\,\mathcal W(A).
                                                                    \tag{2}
$$
这里 $C_A$ 只取隐藏块。因为每对矩阵元的 $Q_z$ 系数非正，见[异轴负关联](../../../ising-to-o-n/work/os/vector/cluster.md#常数-1-的范围)。条件符号平均必须在与 $Q_z$ 相乘前完成。$A$ 在单张表上不要求所有项同号。

例如若固定 $u$ 后各 $A_{ij}$ 关于全部 $\sigma$ 的 Walsh 展开系数同为非负，或同为非正，(1) 即由 Ising 乘积矩非负得到。更一般地，若每一项可写为同一非负或同一非正的 $B_{ij}(u)$ 乘任意一个符号单项式，仍然成立。固定 $u$ 后可统一改换一次整体符号。特别取
$$
          \psi(z)=F(z_1^2,\ldots,z_n^2),
       \qquad
          F_{ij}\ge0\ (i\ne j),\qquad F_i+2x_i F_{ii}\ge0 .
$$
则 Hessian 满足 (1)，因为异点项的符号仅是 $\sigma_i\sigma_j$。也可把两组导数条件同时反号，或对 $z$ 的单项式系数全非负的多项式直接用 Walsh 形式。

## 弱负部所用的范数

若 $A=B-D$，其中 $B,D$ 分别满足 (1)，则
$$
       E\operatorname{Var}(C_A\mid z)
                    \le 2d(\sqrt{\mathcal W(B)}+
                                      \sqrt{\mathcal W(D)})^2.
                                                                    \tag{3}
$$
这是在减去给定 $z$ 的均值后使用 $L^2$ 的三角式。特别，若
$$
         \sqrt{\mathcal W(D)}\le t \sqrt{\mathcal W(B)},\qquad
         0\le t<\frac{\sqrt{(d+2)/2}-1}{\sqrt{(d+2)/2}+1},
$$
则按 $\sqrt{\mathcal W}$ 的反三角式，(3) 在[单列判据 (1)](column.md)中给出严格常数
$$
                  r=\frac{2}{d+2}
                          \left(\frac{1+t}{1-t}\right)^2<1
$$
的积分版本。$d=4$ 时门槛为 $2-\sqrt3$。若 $B,D$ 中一份只有对角，则那一份的迹在给定 $z$ 后确定，可直接从 (3) 右侧丢掉相应的根号。若 $D$ 只有对角而 $B$ 满足 (1)，上面关于 $t$ 的条件可放到 $t<1-\sqrt{2/(d+2)}$。检验一张固定图时也可以去掉所有条件和外层期望，只要求 $B,D$ 各自的系数同号。

不能将 $\mathcal W$ 换成一般矩阵范数后沿用这些常数。由[任意小的匹配负部](faint.md)，即使一张表上普通矩阵算子范数、逐行绝对和与 Hilbert–Schmidt 范数中的相对负部都很小，判据仍可失效。

## 对更多隐藏分量的一种低维条件

若 $d$ 任意，取
$$
                A=\sum_{j=1}^m (p_j q_j^{\mathsf T}
                                      +q_j p_j^{\mathsf T})/2,
                    \qquad p_j,q_j\ge0 .
$$
各列可以读 $z$。每一项记为 $A_j$，按[非负窗的有号接线](../centerlift/compound.md#非负窗的有号接线有统一余量)逐表有
$\operatorname{Var}(C_{A_j}\mid z)\le2d W_z(A_j,A_j)$。又 $W_z(A_j,A_l)\ge0$，由球面偶矩的非负展开。Cauchy 因而给
$$
            \operatorname{Var}(C_A\mid z)
                        \le 2d m W_z(A,A) .
$$
$m<(d+2)/2$ 时足够有严格余量。例如非负测试支撑的每个点对至少有一个端点属于同一份大小为 $m$ 的点集时，可把每项分给其中一个端点，取相应的 $p_j$ 为坐标向量。若 $q_j$ 允许有号，仍可用未做最后一步的上界 $2d(\sum_j\sqrt{W_z(A_j,A_j)})^2$。这里没有将一般高维的逐项非负矩阵纳入 (2)。

对以上能取得严格 $r$ 的实际 Hessian，单列第二阶式给出
$\|L\psi\|_2^2\ge(1-r)\|\widetilde L\psi\|_2^2+r\Gamma(\psi)$。只在这些测试上验证，没有从这类非线性锥的线性张成推出整个像空间上的相同控制。
