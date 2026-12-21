# 全图 Bethe 精度与森林保留区的整体延拓

**研究推导，待复核。** 沿用[割边净流的比较](feedback.md)中的有限零场铁磁 XY 图和单位圆自旋，边作用为 $2T_e\operatorname{Re}(z_i\bar z_j)$。下面把单边比值的两个差分用于全图，得到一个允许混号源的精度比较。与[Ising 的 Bethe 比较](../../embedding/association/port-ising.md)不同，这里不使用逐边单调性。结论中有正定性或正向量条件。

## 两个符号

每条正强度边 $e$ 记
$$
 u_e=I_1(2T_e)/I_0(2T_e),\qquad k_e=u_e/(1-u_e^2),\qquad
 b_i=1+\sum_{e\ni i} k_e u_e .
$$
这一次 $b_i$ 计入**全部**入射边。设 $G$ 是点积二点矩阵，$P$ 是零磁化的 Bethe Hessian，
$$
          P_{ii}=b_i,\qquad P_{ij}=-k_{ij}\quad(i\ne j),
$$
非边取零。令
$$
               M=I-PG,\qquad R=P-PGP=MP .
$$
则无条件有
$$
               \boxed{\qquad M_{ij}\ge0,\qquad
                              R_{ij}\le0\quad(i\ne j).\qquad}     \tag{1}
$$
第一式也包括对角。若 $P\succ0$，则
$$
               \boxed{\qquad G^{-1}\succeq P .\qquad}            \tag{2}
$$
这里及下文 $\succeq$ 表示半正定序。证明 (2) 只需用 (1) 取 $q=P^{-1}\mathbf1>0$，则 $Rq=M\mathbf1\ge0$。确实正定实对称矩阵若非对角非正，取足够大 $\lambda$，用 $\lambda I-P\ge0$ 的几何级数即知 $P^{-1}$ 逐项非负。$\operatorname{diag}(q)R\operatorname{diag}(q)$ 非对角非正，行和非负，故半正定。于是 $PGP\preceq P$，两边作合同变换再取逆即得 (2)。

## 全图净流

给边定任意方向，净流 $n$ 的整数分量在反向时反号，以 $n_{ix}$ 表示沿 $i\to x$ 读取的值。写 $\partial n$ 为出减入，
$$
      W(n)=\prod_e I_{n_e}(2T_e),\qquad
      Z=\sum_{\partial n=0} W(n),\qquad
      r^e_l=I_{l-1}(2T_e)/I_l(2T_e).
$$
与前文一样点名也表示单位电荷。边 Fourier 展开给出 $G_{ij}=Z^{-1}\sum_{\partial n=i-j} W(n)$。在这张源表下令
$$
         a_i(n)=\sum_{x\sim i} k_{ix}r^{ix}_{n_{ix}}-b_i.
$$
固定 $i\ne j$。由[单边比值的第一条差分](feedback.md#单边比值的两个差分)，
$k_e r^e_l\ge k_e u_e+l$，故 $a_i(n)\ge0$，$a_j(-n)\ge0$。把从邻点出发的流统一移回从 $i$ 出发的流，得到
$$
          M_{ij}=\frac1Z\sum_{\partial n=i-j} W(n)a_i(n).
$$
具体地，乘上 $r^{ix}_{n_{ix}}$ 就是沿 $i\to x$ 减去一单位，把源 $i-j$ 换成 $x-j$。若 $i=j$，同样的式子在真空上成立，只须把 $a_i(n)$ 换成 $1+a_i(n)$，这也非负。

对 $i\ne j$ 同时移动两个端点。若两次选择了同一条边 $e=ij$，两次都从 $i\to j$ 的净流上减一，故乘子应是 $r^e_{n_{ij}}r^e_{n_{ij}-1}$，而不是 $(r^e_{n_{ij}})^2$。逐项整理并将此边先减一，得到
$$
 \begin{aligned}
  (PGP)_{ij}
     &=\frac1Z\sum_{\partial n=i-j}W(n)a_i(n)a_j(-n)
       - k_{ij}^2\,\mathbb E_{\rm vac}
                           \big[r^{ij}_{m_{ij}+1}-r^{ij}_{m_{ij}}\big].
 \end{aligned}                                                       \tag{3}
$$
非邻点略去末项，$m$ 的分布为真空 $W/Z$。所有换指标都在绝对可和的整数流和式内完成。由真空反号对称及[单边比值的第二条差分](feedback.md#单边比值的两个差分)，末项的绝对值至多
$k_{ij}^2(1/u_{ij}-u_{ij})=k_{ij}$。因此 $(PGP)_{ij}\ge P_{ij}$，证明 (1)。

## 保留区的正向量条件

对任意分割 $D\sqcup S$，写
$$
    A=G^S,\qquad K=-P_{DS},\qquad
    V'_{ia}=\frac{k_{ia}}{1+\sum_{j\in D} k_{ja}u_{ja}}
                         \quad(i\in D,\ a\in S).
$$
$V'$ 只按 $a$ 的入射割边归一。仍有无条件的逐项比较
$$
                    \boxed{\quad M_{DS}\le M_{DD} V'A .\quad}       \tag{4}
$$
因此若 $P_{DD}\succ0$ 且有 $q>0$ 满足
$$
              (P_{DD}-V' A K^{\mathsf T})q\ge0 ,                    \tag{5}
$$
则
$$
 \begin{aligned}
 (G^{-1})_{DD}&\succeq P_{DD},\\
 \mathbb E\left|w^{\mathsf T}z_D-
              w^{\mathsf T}P_{DD}^{-1}K z_S\right|^2
          &\le w^{\mathsf T}P_{DD}^{-1}w
                           \qquad(w\in\mathbb R^D).                 \tag{6}
 \end{aligned}
$$
事实上 $R_{DD}=M_{DD}P_{DD}-M_{DS}K^{\mathsf T}$，故 (4)–(5) 给 $R_{DD}q\ge0$。同 (2) 的证明有 $R_{DD}\succeq0$，亦即 $(PGP)_{DD}\preceq P_{DD}$。在两侧用 $P_{DD}^{-1}w$ 即得第二式。最优预测的残差矩阵是 $((G^{-1})_{DD})^{-1}$，因此有第一式。若全图 $P\succ0$，也可直接使用 $R\succeq0$ 得出 (6)，无须另验 (5)。

### 证明跨侧比较

设 $M_D^0(p)$ 为自由 $D$ 的字期望，$M_S^0$ 同理。只在割上展开净流，按 $i\to a$ 记流 $n_e$，$p_i,q_a$ 为相应两侧各点的入射割边净流之和，$\sigma$ 为全割净流之和。记
$$
             W_c(n)=\prod_{e\text{ 为割边}} I_{n_e}(2T_e),\qquad
             Z_c=\sum_{\sigma=0}W_c(n)M_D^0(-p)M_S^0(q).
$$
固定 $x\in D$。定义
$$
 \begin{aligned}
  D_y(n)&=\mathbf1_{x=y}M_D^0(-p)
     +\sum_{a\in S} k_{xa}r^{xa}_{n_{xa}} M_D^0(x-y-p)
     -\sum_{i\in D} P_{xi} M_D^0(i-y-p)
                          &&(\sigma=0,\ y\in D),\\
  E(n)&=\sum_{a\in S} k_{xa}r^{xa}_{n_{xa}} M_D^0(x-p)
     -\sum_{i\in D} P_{xi} M_D^0(i-p)
                          &&(\sigma=1).
 \end{aligned}
$$
非边的项略去。这两个量均非负。确实再展开 $D$ 的内部净流后，前者是内部源 $x-y-p$ 的和，插入的因子为 $a_x+\mathbf1_{x=y}$，后者是内部源 $x-p$ 的和，插入因子为 $a_x$。两种情况下内部流和指定割流在 $x$ 的合计出度分别为 $1-\mathbf1_{x=y}$ 和一。因此上一节证明中的逐项线性下界都适用。

由割上换指标，
$$
 \begin{aligned}
  Z_c M_{xy}&=\sum_{\sigma=0}W_c(n)D_y(n)M_S^0(q),\\
  Z_c M_{xs}&=\sum_{\sigma=1}W_c(n)E(n)M_S^0(q-s)\qquad(s\in S).
 \end{aligned}
$$
对第二式 $S$ 侧使用[按位置的首达比较和净流支付](feedback.md#同一条边上的补偿)，在每条 $e=ia$ 上将 $n$ 换成 $m=n-\mathbf1_e$，得到
$$
   Z_c M_{xs}\le
      \sum_{\sigma(m)=0}\sum_{e=ia} W_c(m)v'_e A_{as}
                            E(m+\mathbf1_e) M_S^0(q(m)).
$$
此时恰有
$$
 D_i(m)-E(m+\mathbf1_e)
 =\mathbf1_{x=i} M_D^0(-p(m))
          \big[1-k_e(r^e_{m_e+1}-r^e_{m_e})\big].
$$
这个差在真空平均下非负，仍由 (3) 所用的第二差分。故可以在上界中把 $E(m+\mathbf1_e)$ 换成 $D_i(m)$，恢复第一式，即得 (4)。

## 森林保留区

若 $D$ 的诱导子图为森林，则
$$
     P_{DD}=(G^D)^{-1}
          +\operatorname{diag}_{i\in D}\sum_{a\in S}
                          \frac{u_{ia}^2}{1-u_{ia}^2} .             \tag{7}
$$
由树上沿路乘积，逐行相乘即可验证。特别地 $P_{DD}\succ0$。因此 (5) 或全图 $P\succ0$ 任一条件都保证所有实源的整体延拓，还保留了 (7) 中的边界精度。预测系数只用到贴边出口，非负源的预测系数非负。一个方便的充分条件是
$$
           \rho(P_{DD}^{-1}V'A K^{\mathsf T})<1 .
$$
此时取 $q=(I-P_{DD}^{-1}V'A K^{\mathsf T})^{-1}P_{DD}^{-1}\mathbf1$ 即可。

与[森林保留区的弱割结果](../../embedding/association/port-forest.md)相比，这里只用一次矩阵检查，不要求每条割边都在依赖整张图的小邻域中，也不要求割边总量小。比如独立保留点时 (5) 的直接检查就给[两部正则图的条件](feedback.md#独立保留点)。

对于实心保留盒，$P_{DD}$ 的内部部分一般没有 (7) 中的树上等号。全图 $P$ 非正定时，(1) 中两个逐项符号也没有直接给出 (2)。本文没有得到这一范围的普遍精度比较，或三维临界实心盒所需的[正源延拓](../../large-charge/positiveobstacle.md#与随机删点的关系)。
