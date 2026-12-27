# 整张粗表的回拉与物理磁记录

**研究推导待复核。** 工作在[固定场上的字母核](../modulus/label.md#在真磁场上实现固定字母)。这一页只需一份共形基场及其平稳报告链，不用全格距收敛。给出任意效率的整张表估计，再用于[单个三次方层权](upgrade.md#三次方权的势和根)的临界势。关键是各输出位在给定真磁场后有独立的整棵子树，任意多位的最大相关仍然只需一棵树上的代价。

## 算子与单点影响

记 $q$ 为平稳字母律，$P$ 为真磁场律，$A=A^0$ 是第一层字母表，$A^n$ 是经 $n$ 次重块后的表。固定通道 $K$，写
$$
 \begin{aligned}
     B^n F&=E[F(A^n)\mid A],\qquad
                     \mathcal L^n=(B^n)^*,\\
        U F&=E[F(A)\mid\Phi],\qquad
                     \mathcal R W=E[W(\Phi)\mid A]=U^*W .
 \end{aligned}
$$
伴随先在真实二阶空间取。$D_N$ 为将物理读数支撑放大 $N$ 倍的归一伸缩，真场律不变。由固定核实现，$N=b^n$ 时
$$
                   U B^n=D_N U .                                  \tag{1}
$$
使用严格正字母概率下界 $\kappa_0$，一次输出至多读取 $M$ 枚细字母，不同输出读位不相交。改动其中一位，输出条件律的总变差至多为 $\kappa$。只需
$$
                     c_*=\sqrt M\,\kappa<1 .                       \tag{2}
$$
例如[普通固定通道](../relative/reverse.md#擦去初始中心)中 $M\le b^3$、$\kappa\le C b^{h_0-3}$。在[稀疏重块](../multiplication/sparse.md#通道)取 $M\le m^3$、$\kappa\le C b^{h_0}/m^3$，$m^3/b^{2h_0}$ 充分大即可。只用同一份通道的单次上界。

## 任意表的预报

对所有 $1<p<\infty$、$F\in L^p(q)$，有
$$
  \boxed{\quad
    \|B^n F(A)-D_N U F(\Phi)\|_{L^p}
             \le C_p c_*^{\,\alpha_p n}\|F\|_p,\qquad
               \alpha_p=\min(2/p,\,2-2/p).
     \quad}                                                        \tag{3}
$$
上界在同一个联合样本中计算，与 $F$ 所用的格位数无关。另有
$$
     0\le \mathcal L^n B^n-\mathcal R U
                  \le C c_*^{2n}\operatorname{id}
                      \quad\text{在 }L^2(q)\text{ 上}.               \tag{4}
$$

先固定 $\Phi$。对任一终端字母 $Y$，给定相应全部底层字母 $Z$ 后，概率 $p_d(Z)=\Pr(Y=d\mid Z)$ 改动一枚底层字母至多变化 $\kappa^n$。事实上沿唯一路径逐层耦合，若途中相同则后续也可相同。$Z$ 的各位在给定 $\Phi$ 后独立，数目至多 $M^n$。设 $f(Y)$ 在此次条件律下二阶范数一，则 $\|f\|_\infty\le\kappa_0^{-1/2}$。有界差分的方差估计给
$$
           \operatorname{Var}\big(E[f(Y)\mid Z]\mid\Phi\big)
                               \le C_{\kappa_0}(M\kappa^2)^n .
$$
因此一枚终端字母的条件平均在中心化空间上的二阶范数至多 $\min(1,C_{\kappa_0} c_*^n)$。

给定 $\Phi$，不同终端位及各自的底层子树两两成组独立。对任意有限多个输出位，将函数空间按每一位的常数和均值零子空间作正交张量展开。条件平均保持这种正交分解，在每个非常数块至少有一项上述小因子，其余均为收缩。积分回 $\Phi$，再由柱函数稠密性，得到 (3) 的二阶式。两项分别是一次条件平均算子到共同空间，在一阶和无穷范数下各自收缩，插值给其余各阶。最后 (1) 说明 (3) 的二阶误差平方恰为 (4) 中的算子差二次型。

## 在临界三次方权中求和

给物理测试用 $\mathcal B_p^{\rm mag}$ 表与[三次方权 $\mathcal B_p$](upgrade.md#三次方权的势和根)同样的层分解，支撑改为物理 $Q_r$，半径至少取一。此节估计允许尚未作有限群平均。任意 $1<s<p<\infty$ 下，
$$
 \begin{aligned}
   \|N^{-3}\mathcal R D_N W\|_{\mathcal B_s}
                           &\le C\|W\|_{\mathcal B_p^{\rm mag}},\\
   \|N^{-3}(B^n-\mathcal R D_N U)F\|_{\mathcal B_s}
                           &\le C e^{-\epsilon n}\|F\|_{\mathcal B_p}.
 \end{aligned}                                                       \tag{5}
$$
确实对半宽 $r$ 的一项，$\mathcal R D_N W_r$ 在半径 $2N(r+1)+l$ 外的 $s$ 阶层尾由 $C e^{-c_s(N(r+1)+l)}\|W_r\|_p$ 上盖，见[物理后验的局部性](../modulus/label.md#后验的局部性)，使用[三次方权的一次预测](upgrade.md#三次方权的势和根)中从 $p$ 到 $s$ 的条件总变差插值。半径 $2N(r+1)$ 以内整份作一项，只付 $C N^3(1+r)^3$ 的权。这给第一式。$B^n F_r$ 在该盒内有精确支撑，$UF_r$ 只读相应物理 $Q_{r+1}$。把 (3) 的差先给定 $A$，在盒内保留 $e^{-\epsilon n}$，其余仍用外尾，给第二式。

同时有
$$
           \|\partial N^{-3} B^n F\|_p
                      \le C\kappa^n \|F\|_{\mathcal B_p}.             \tag{6}
$$
对半宽 $r$ 的柱，给定 $A$ 后不同终端字母独立，有共同概率下界。改动一枚底层字母只改一个终端条件概率向量，似然相对变化至多 $C\kappa^n$。故相应的 $B^n F$ 变化在 $L^p(q)$ 中至多 $C\kappa^n\|F\|_p$，并可用单点改写的边缘上盖。根处受影响的平移至多 $C N^3(1+r)^3$ 个，求和即得 (6)。若只计真正使用的位置，还可把 $\kappa^n$ 换成 $(M\kappa/b^3)^n$。

## 哪一部分仍需提升

设 $F_n\in\mathcal B_p$，范数随 $n$ 至多次指数增长。由 (5)、(6)，
$$
 \begin{aligned}
      h&=\sum_{n\ge0}\partial b^{-3n} B^n F_n,\\
      h_{\rm mag}&=\sum_{n\ge0}\partial b^{-3n}\mathcal R D_{b^n} U F_n
 \end{aligned}
$$
均在 $L^s$ 收敛，且
$$
       h-h_{\rm mag}
           =\partial\sum_{n\ge0} b^{-3n}
                           (B^n-\mathcal R D_{b^n}U)F_n
                                  \in\partial\mathcal B_s .          \tag{7}
$$
因此临界提升只剩给定真磁场后的势。若 $U F_n=0$ 逐项成立，便直接得到所需的提升。也可允许下列更一般的物理等式
$$
        U F_n=U G_n-b^{-3}D_b U G_{n+1}+W_n+
                                 \sum_d(\tau_d-1)Z_{n,d} .          \tag{8}
$$
这里 $G_n\in\mathcal B_p$ 范数次指数增长，$\sum_n\|W_n\|_{\mathcal B_p^{\rm mag}}<\infty$，$d$ 为整数向量，每个 $n$ 取有限和，$Z_{n,d}\in\mathcal B_p^{\rm mag}$。最后一项经 $D_{b^n}$ 后仍是整格平移差，$\mathcal R$ 与整格平移交换，根梯度消去它。前两项望远镜，末端梯度由 (5)、(6) 消失。于是 $h\in\partial\mathcal B_s$，可作为[驻定根的弱矩入口](upgrade.md#每一阶只验一次弱矩)。

这些条件只约束与真场配对后的局部测试。$U F=0$ 比所有远处球面读数 $J_\lambda F=0$ 强，后者可能仅仅排除了球外可见分量。尚未证明每份真实细表后验的得分增量满足 (8)。
