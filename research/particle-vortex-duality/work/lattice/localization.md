# 整数磁荷扇区在整个外部的酉等价

**研究推导，待复核。** 取配平点上[全部整数点词空间](point.md) $\mathcal H=\bigoplus_b\mathcal H_b^{\rm pt}$。实时间中用[热场、磁流的中性代数](algebra.md#短距磁通的实时间-weyl-关系与局部代数) $\mathfrak A$ 和[点单极](real.md)。记
$$
   \mathcal H_{\rm vac}
     =\overline{\mathfrak A(\mathbb R^{1+2})\Omega}
                          \subset\mathcal H_0^{\rm pt} .
$$
不要求其等于所有中性的点词。以下用[坐标方向的单位速度](light.md#结论)，两开集称为分离，若任意一对点都满足 $|t-s|<|x-y|_\infty$。

## 整个外部

设开集 $\mathcal R$ 与某个非空开集 $O$ 分离。$\mathcal R$ 可取任意有界区，也可取给定非空开区的**全部开外部**，即所有与之分离的开集之并。则在
$$
             \mathcal H_{\rm vac},\qquad
             \mathcal H_b^{\rm pt}\quad(b\in\mathbb Z)
$$
上的 $\mathfrak A(\mathcal R)$ 表示均忠实、正规且彼此酉等价。特别存在酉算子 $S_O$ 作用于全空间，使
$$
     \boxed{\quad
       S_O\in\mathfrak A(\mathcal R)',\qquad
       S_O\mathcal H_b^{\rm pt}=\mathcal H_{b+1}^{\rm pt},\qquad
       e^{iu\boldsymbol Q} S_O e^{-iu\boldsymbol Q}=e^{iu}S_O .
      \quad}                                                       \tag{1}
$$
另一方面，实时间全空间的中性观测在两个不同整数扇区上没有非零有界交织算子。

**忠实性。** 每个 $X\in\mathfrak A(\mathcal R)$ 都与 $O$ 内热场、磁流及点场的闭包交换，具体是 $X$ 保持闭算子的定义域并在其上交换。确实[实时间局域性](causal.md#实时间的边值)先给生成酉群及逆群的相应公式，所以每个上述闭算子的图投影与它们在两份空间的直和交换，因而也与 $X\oplus X$ 交换。对共同域上的有限词逐项应用此性质，并不要求 $X$ 本身保持共同域。

若 $X\Omega=0$，则 $X$ 消去 $O$ 内全部场多项式作用于 $\Omega$ 的结果；若 $X$ 消去整个 $\mathcal H_b^{\rm pt}$，同样消去这些多项式作用于该扇区共同域向量的结果。由[两种循环性 (3)](cyclic.md#任意实时间开集)两者均推出 $X=0$。特别 $\Omega$ 对该中性代数分离。令 $P$ 表上述任一空间的正交投影，它属于 $N=\mathfrak A(\mathcal R)'$。因 $N$ 与 $\mathfrak A(\mathcal R)$ 的中心相同，忠实性正给 $P$ 在 $N$ 内的中心支撑为一。


**空间实现。** 给定其中两个投影 $P,Q$，在 $N$ 中取极大族部分等距 $w_i$，满足 $w_i^*w_i\le P$ 非零且互斥，$w_iw_i^*\le Q$。其源之和为 $P$。否则尚余非零投影 $p$，因 $Q$ 的中心支撑为一，有 $QNp\ne0$；取一非零项的极分解矛盾。可分性使此族至多可数。按[局部无限性 (7)](algebra.md#排除有限分量)，在 $\mathfrak A(O)\subset N$ 中取 $s_i^*s_j=\delta_{ij}I$。它们都与 $Q$ 交换，故
$$
             u=\sum_i s_i w_i\in N,\qquad
                         u^*u=P,\quad uu^*\le Q.
$$
此为强收敛和。反向同理有 $v^*v=Q$、$vv^*\le P$。令 $p_0=P-vv^*$，$p_*=\sum_{j\ge0}(vu)^j p_0 ((vu)^*)^j$，其中各项互斥。则
$$
                         u p_*+v^*(P-p_*)
$$
的源为 $P$、像为 $Q$，因 $v u p_*u^*v^*=p_*-p_0$。故得到属于 $N$ 的空间交织。特别对每个 $b$ 将 $b$ 映到 $b+1$，再作直和就得 (1)。

对于全空间，固定一份[局部磁荷的对数耗尽 (4)](ward.md#耗尽到整个空间)。生成它的各酉算子均属于全空间中性代数，极限在 $b$ 扇区为 $e^{iub}I$。交织此族必须保留所有整数标号，给出所述全空间的不等价。

这个结果使用了点单极实现循环性，(1) 的具体酉算子则依赖投影等价的选择。未断言它是某一枚点场的极分解，也未断言两个分离区所选的这种酉算子彼此交换。结论比较的是同一中性可观测量代数在不同整数荷上的作用，尚不足以确定全部超选择扇区、统计或融合规则。


## 楔区是因子

取 $W=\{x_1>|t|\}$，$M=\mathfrak A(W)$。则
$$
                        \boxed{ M\ \text{是}\ \mathrm{III}_1
                                           \ \text{型因子}. }        \tag{2}
$$
相反楔区与它分离，故 $\Omega$ 对 $M$ 分离，[两侧磁通的模谱定理](modular.md#适用的代数)也适用。只须证明中心平凡。

取中心元 $Z=Z^*$，沿 $v_\pm=(\pm1,1,0)$ 平移，记酉群为 $U_\pm(s)$。当 $s\ge0$，$W+s v_\pm\subset W$，故 $Z$ 与 $U_\pm(s)Z U_\pm(s)^*$ 交换；当 $s<0$ 同样，因可把两个算子同时平移 $-s v_\pm$ 再交换。由真空平移不变，
$$
              (Z\Omega,U_\pm(s) Z\Omega)
                        =(Z\Omega,U_\pm(-s) Z\Omega).
$$
每个方向的生成元由[单位谱锥 (1)](light.md#结论)有确定符号，故其在 $Z\Omega$ 上的对称谱测度只能集中于零。两条方向合成时间平移，得到 $Z\Omega\in\ker H$。由[中性真空唯一性和非零磁荷隙](cyclic.md#任意实时间开集)，$Z\Omega$ 是真空倍数，分离性给 $Z$ 为常数。这证明 (2)，同样适用于另一个坐标及平移后的楔。

在[有界双锥的例子](modular.md#适用的代数)中，取 $a\ge1$ 即得每个非零投影的角代数有全部模谱。上面的楔区论证用了沿两条无界射线的包含关系，不能仅据此再断言这些有界区的中心也平凡。
