# 固定外边缘的态导数与局部生成元

**研究推导，待复核。** 以下是一个与格点几何无关的引理。取可分 Hilbert 空间三因子 $A,B,C$ 和单位向量 $\psi\in A\otimes B\otimes C$。在 $AC$ 上给出近似正的一条曲线，$C$ 边缘固定，$B$ 不观测。目标是用一个只作用于 $AB$ 的自伴算子产生给定的一阶变化。只控制生成元作用在 $\psi$ 上的范数。

## 引理

令 $s\in[-1,1]$，$\ell_s$ 是作用于 $\mathcal B(A\otimes C)$ 的正规厄米泛函，满足
$$
 \ell_0(F)=\langle\psi,F\psi\rangle,\qquad
           \ell_s(I_A\otimes Z)=\ell_0(I_A\otimes Z).
$$
假设 $\ell_s$ 在迹范数下三次连续可微，且
$$
  \max_{0\le j\le3}\sup_s\|\partial_s^j\ell_s\|_1\le K,\qquad
          \sup_s\|(\ell_s)_-\|_1\le\epsilon,\quad 0<\epsilon<1 .
$$
记 $L=\partial_s\ell_s|_{s=0}$，$K\ge1$。存在有界自伴算子 $T$ 作用于 $AB$，使
$$
 \boxed{\qquad
      \|T\psi\|\le C_K,\qquad
      \sup_{\substack{F=F^*\text{ 在 }AC\\ \|F\|\le1}}
            |L(F)-i\langle\psi,[T,F]\psi\rangle|
                                 \le C_K \epsilon^{1/16}.
 \qquad}                                                            \tag{1}
$$
常数不依赖任何维数。$\epsilon=0$ 时允许误差任意小。对更短的固定参数区间只需相应地换元。本页未要求 $C$ 有限维，也不要求 $\psi$ 在任一侧有满 Schmidt 支撑。

## 标量谱表

先对任意有限正算子分解 $\sum_i E_i=1$，写
$p_i(s)=\ell_s(E_i)$。由迹范数下的导数界和基本定理，
$$
       \sum_i\sup_s |p_i^{(j)}(s)|\le 3K\qquad(0\le j\le2).
$$
事实上在零点和对下一阶导数积分时，绝对值和分别由对应迹范数控制。令 $d_i=\sup_s(-p_i(s))_+$。用步长不超过 $\sqrt\epsilon$ 的等距网格，各节点的负部和至多 $\epsilon$，相邻节点间用一阶导数上界，故
$$
                       \sum_i d_i\le C_K\sqrt\epsilon.
$$
对 $p_i+d_i$ 在零点朝导数反向作 Taylor 估计，取步长
$\sqrt{(p_i(0)+d_i)/M_i}$，其中
$M_i=p_i(0)+d_i+\sup|p_i''|$。零值按极限处理。由非负性，
$$
          |p_i'(0)|\le 2\sqrt{(p_i(0)+d_i) M_i}.
$$
取 $F=F^*$ 的谱简单函数，按 Cauchy 求和，再以算子范数逼近，得到
$$
             |L(F)|\le C_K
                  \left(\|F\psi\|+\epsilon^{1/4}\|F\|\right).        \tag{2}
$$

## 去掉固定边缘

对任意 $C$ 上投影 $P$（省略恒等因子），置 $u=\|(1-P)\psi\|$。由于 $\ell_s$ 的正部质量至多 $1+\epsilon$，在 $1-P$ 上质量至多 $u^2+\epsilon$，对正部用 Cauchy 后加回负部，有
$$
        |\ell_s(F-PFP)|\le C(u+\sqrt\epsilon)\|F\|.
$$
取步长 $\min(1,\sqrt{u+\sqrt\epsilon})$ 的一次差商，二阶余项由假设控制，所以
$$
              |L(F-PFP)|\le C_K(\sqrt u+\epsilon^{1/4})\|F\| .       \tag{3}
$$
定义
$$
       d(F)=\inf_{Z=Z^*\text{ 在 }C}\|(F-Z)\psi\| ,
$$
下确界只取有界算子。希望在 (2) 中以 $d(F)$ 代 $\|F\psi\|$，不能直接用近最优 $Z$，因其算子范数可能很大。

先设 $\|F\|\le1$，取 $\|(F-Z)\psi\|\le d(F)+\epsilon$，于是 $\|Z\psi\|\le3$。取 $P=\mathbf1_{\{|Z|\le m\}}$，$m=\epsilon^{-1/8}$。有 $u\le3/m$。由于 $PZ(1-P)=0$，
$$
   \|P(F-Z)P\psi\|\le d(F)+\epsilon+3/m,\qquad
   \|P(F-Z)P\|\le 1+m .
$$
对 $P(F-Z)P$ 使用 (2)，利用 $L(PZP)=0$ 和 (3)，再作缩放，得到
$$
                |L(F)|\le C_K
                     \left(d(F)+\epsilon^{1/16}\|F\|\right).         \tag{4}
$$

## 实空间对偶

令 $P_0$ 为 $\psi$ 在 $C$ 上的 Schmidt 支撑。由 (3)，把 $F$ 换成 $P_0 F P_0$ 只付 $C_K\epsilon^{1/4}\|F\|$。在 $AB\otimes P_0 C$ 上考虑以实部为内积的 Hilbert 空间，以及两个实闭子空间
$$
    E=\overline{\{T\psi:T=T^*\text{ 在 }AB\}},\qquad
    E'=\overline{\{Z\psi:Z=Z^*\text{ 在 }P_0 C\}} .
$$
有 $(iE)^\perp=E'$。确实写
$\psi=\sum_j s_j e_j\otimes f_j$，$s_j>0$，$\{f_j\}$ 张成 $P_0 C$。$AB$ 上正交于 $\{e_j\}$ 的分量与每个 $f_j$ 的任意复张量都由 $E$ 包含，因可自由指定自伴矩阵从 $e_j$ 到其余正交部分的系数。故正交条件的检验只剩各对 $e_i\otimes f_j,e_j\otimes f_i$。对于 $i\ne j$，$E$ 在这对坐标上为 $(s_j z,s_i\bar z)$，把它乘 $i$ 后的实正交补是 $(s_i w,s_j\bar w)$，正是 $E'$ 的坐标。对角只有实直线。有限表的截断与稠密性给出结论。

对 $P_0 F P_0$ 在 (4) 的下确界限制 $Z$ 支在 $P_0 C$，放宽上界。此时距离等于到 $iE$ 的正交投影范数。对自伴 $T,F$ 有
$$
     i\langle\psi,[T,F]\psi\rangle
                          =-2\Re\langle iT\psi,F\psi\rangle .
$$
右边对 $P_0 F P_0$ 与 $F$ 相同。故
$$
 |L(F)|\le C_K\sup_{\substack{T=T^*\text{ 在 }AB\\ \|T\psi\|\le1}}
         |i\langle\psi,[T,F]\psi\rangle|
              +C_K\epsilon^{1/16}\|F\|.
$$
这些交换子的正规泛函构成迹类实空间中的平衡凸集。用 $\mathcal B(A\otimes C)_{\rm sa}$ 作为其对偶作实分离，得到 $L$ 到放大后该集合的迹范数距离至多 $C_K\epsilon^{1/16}$。允许再加一个同阶误差取到有界自伴 $T$，即得 (1)。

## 同一个生成元与有限输入表

现令 $C$ 还包含输入参考空间。设 $P$ 是 $A\otimes B\otimes C_0$ 上一份投影，给定厄米线性映射
$$
      \mathcal L:\mathcal B(A\otimes C_0)\longrightarrow
                                 \mathcal B(P\mathcal H).
$$
设对每个有限维参考空间 $D$、每个单位向量 $\psi\in P\mathcal H\otimes D$，以 $C=C_0\otimes D$ 取到引理中的曲线，其导数为
$$
             L_\psi(F)=\langle\psi,(\mathcal L\otimes{\rm id}_D)
                                                   (F)\psi\rangle
$$
且有相同的 $K,\epsilon$。对任意有限维子空间 $V\subset P\mathcal H$，存在同一份有界自伴 $T$ 支在 $AB$，使
$$
 \begin{split}
      &\|T|_V\|\le C'_K ,\\
      &\sup_{D,\psi,F}
        |L_\psi(F)-i\langle\psi,[T,F]\psi\rangle|
                                     \le C'_K\epsilon^{1/16}.        \tag{5}
 \end{split}
$$
第二式对任意 $D$、$V\otimes D$ 中单位向量及 $AC_0 D$ 上自伴收缩取上确界。只需在每个有限输入表上选择算子，不必对其全空间范数有先验界。

事实上给每个 $V$ 上密度矩阵 $\rho$ 取一份纯化 $\psi_\rho$，令 $e_\rho(T)$ 为 (5) 中固定该纯化后的误差上确界。更换纯化不改变该值，因为参考空间的等距嵌入和反向压缩都保收缩。$\rho\mapsto e_\rho(T)$ 连续、凹。连续性可在固定有限维 $D$ 中用 $\sqrt\rho$ 的向量化及矩阵元界。凹性由对凸组合用相互正交标号标记各份纯化，再分别测试对角块得到。对 $T$ 而言则连续、凸。令 $\delta=\epsilon^{1/16}$，由 (1) 对每个 $\rho$ 有
$$
         \inf_T\left[e_\rho(T)+\delta\,\operatorname{Tr}\rho T^2\right]
                                               \le C'_K\delta .
$$
在紧凸的密度矩阵集合与有界自伴算子实空间之间作极小极大交换，得到同一 $T$ 使对全部 $\rho$ 都有这个上界，允许增大常数。两项分别非负，在第二项取纯态即得 (5)。此处固定 $\rho$ 时 $\operatorname{Tr}\rho T^2=\|T\psi_\rho\|^2$，无需对 $T$ 本身施加随 $\psi_\rho$ 变化的限制。
