# 多层嵌套时条件失配量的乘积有任意高的比例幂

**研究推导，待复核。** 在[正试验的真实参数](../tag/wall.md#变尺度路径)上，以下验证[一段环的要求 (3)](../tag/portion.md#需要的环估计)。内外端为 $X_i,Z_i$ 两个真磁球面芽，取[环内反链](../sixshell/radial.md#只保留环内反链)为 $Y_i$。令 $P_i$ 为 $(X_i,Y_i,Z_i)$ 的实际联合律，$Q_i$ 为同一 $Y_i$ 边缘上 $X_i$、$Z_i$ 给定 $Y_i$ 的条件乘积。用
$$
                          e_i=\frac{d(P_i-Q_i)_+}{dP_i}.
$$
允许两端的条件联结带奇异部分。

给定任意 $M>0$，先固定足够大的外扩倍数 $A$。有固定 $T\ge A$ 和 $\kappa>0$，在共同小参数域，凡有限批同心球环 $r_i<s_i=|x-o_i|<R_i=T r_i$，加宽为 $r_i/A<s_i<A R_i$ 后两两分离，均可使每份相容的 $Y_i$ 值概率至少为 $\kappa$，并有
$$
             \boxed{\qquad
                       E_t\prod_{i\in I} e_i \le T^{-M |I|}
                     \qquad}                                      \tag{1}
$$
对每个子批 $I$ 同时成立。这里不同球环可有不同球心，允许一只内孔中并置任意多只孩子。所用 $A$ 只由[径向嵌套 (1)](radialnest.md)的固定几何余量确定。加宽环互离保证其中一只完整处于另一只内孔，或相应两外球互离。确实每个环连通，故位于另一环补的一侧；若互在外侧，沿球心连线或由外球面互不相交即得外球互离。因而直接孩子各放大 $A$ 倍后仍在母孔半径 $r_i/A$ 内。

## 对两份条件样本分别留账

为说明指数，允许每一个 $R_i/r_i=b^{n_i+O(1)}$，各 $n_i$ 充分大。取预定 $D>0$，$\epsilon_i=e^{-D n_i}$。由[单样本穿越 (4a)、(5)](../sixshell/radial.md#指定的穿越费用)，在微观试验上有 $B_i=\mathbf1_{\mathcal E_i}$。应用[双壁替代 (1)](ringmark.md#结论)有真实的 $0\le A_i=A_i(X_i,Y_i,Z_i)\le1$，且
$$
                E_t\prod_{i\in I} A_i\le\prod_{i\in I}\epsilon_i .
                                                                    \tag{2}
$$
设
$$
       b_i=(e_i-A_i)_+,\qquad
       h_i(Y_i)=\min\{1,\epsilon_i+E_t[A_i\mid Y_i]\}.
$$
则
$$
             \boxed{\qquad
                     E_t[b_i\mid Y_i,Z_i]\le h_i(Y_i).
                    \qquad}                                       \tag{3}
$$

先固定端点的有限分箱及其有限报告逼近。在原始试验中写 $X,Y,Z$ 为这些有限变量，$P,Q$ 为相应两律。给定 $Y,Z$ 后作两份条件抽样，第一份保留所给 $Z$，第二份只给 $Y$。第二份的外侧初值从给定 $Y$ 的边缘另取。两份的源按各自边缘取后，用上述 (4a) 的耦合。因 $X'$ 在给定 $Y,Z$ 下的边缘为 $P(X\in\cdot\mid Y)$，若 $0\le g(X,Y,Z)\le\mathbf1_E(Y,Z)$，
$$
 \begin{split}
       \int g\,d(P-Q)
         &=E_{\rm coup}\big(g(X,Y,Z)-g(X',Y,Z)\big)\\
         &\le E[g B_i]+E\big[\mathbf1_E(Y,Z)
                                     (\epsilon_i+E[B_i\mid Y])\big].
 \end{split}                                                       \tag{4}
$$
第一项保留同一份原始样本上的 $g$ 和坏事件。第二项只对另一份的边缘以及算法例外计费。

由[双壁替代](ringmark.md#给极限附加原始坏事件)，先固定有限表送试验极限，再送误判误差至零，(4) 对两芽的任意有限分箱成立，$B_i$ 换为 $A_i$。取生成各自事件域的递增有限分箱，固定 $E$ 为其中的柱事件。对所有 $g$ 为 $\{(Y_i,Z_i)\in E\}$ 内子事件的指标取上确界，按有穷测度逼近或条件鞅即得
$$
        (P_i-Q_i-A_i P_i)_+\{(Y_i,Z_i)\in E\}
                \le E_t[\mathbf1_E(\epsilon_i+E_t[A_i\mid Y_i])].
$$
由于 $A_i\ge0$，左侧恰为 $\int_{\{(Y_i,Z_i)\in E\}} b_i\,dP_i$。放开 $E$ 并用 $b_i\le1$ 得 (3)。这里无需选取原始耦合本身的极限。

## 沿包含关系向内计第二份

在任意给定子批 $J$ 中按外环先于子环的次序排列。当前第 $i$ 环以前的所有因子只在本环外球之外使用磁资料和各自的私有数。由[球面条件分隔](../tag/wall.md#任意固定分隔面)和 (3)，给定此前全部因子及当前 $Z_i,Y_i$ 时有
$$
                    E_t[b_i/h_i\mid\text{此前},Z_i,Y_i]\le1.
$$
确实 $X_i,Y_i$ 是本环外球内的资料和私有数，$h_i\ge\epsilon_i$。故逐个向回积分，
$$
                   E_t\prod_{i\in J}(b_i/h_i)\le1,\qquad
                   E_t\prod_{i\in J} b_i
                        \le\left(E_t\prod_{i\in J} h_i\right)^{1/2}.
                                                                    \tag{5}
$$
后一项用 Cauchy 和 $b_i\le1$ 得到。无需把另一份样本的整条记录共同实现为真磁场。

由 (2)，$E_t h_i\le2\epsilon_i$。$h_i$ 只读 $Y_i$，即[径向反链](../sixshell/radial.md#只保留环内反链)的私有处理，故可用[径向嵌套 (1)](radialnest.md)。取该处固定的 $\delta>0$，总层费的系数取为一，将有界倍率差收入每环常数，得
$$
               E_t\prod_{i\in J} h_i
                     \le C^{|J|} \exp\{(1-\delta D)\sum_{i\in J} n_i\}.
                                                                    \tag{6}
$$
这里 $C$ 可依赖 $D$、每档格数及局部试验参数，但与全部半径、个数和嵌套层数无关。

最后 $e_i\le A_i+b_i$。乘开后按选 $A_i$ 的一组和选 $b_i$ 的一组作一次 Cauchy，各因子均在 $[0,1]$ 内。结合 (2)、(5)、(6) 合计得
$$
            E_t\prod_{i\in I}e_i
                    \le C_1^{|I|}\exp\{-c_D\sum_{i\in I}n_i\},
           \qquad c_D=\min\{D/2,\,(\delta D-1)/4\}.                \tag{7}
$$

## 常数次序

先固定基础探测和空环所需的保护比，取 $A$ 充分大。$\delta$ 不依赖每档所用字母数。取 $D$ 使 $c_D>M\log b+1$，再按[指定穿越](../sixshell/radial.md#指定的穿越费用)增大 $C_w$，固定每档字母数上盖及其相对格宽。按 (6) 所需缩小实参数域。此时 $C_1$ 和 (7) 所需的 $n_i$ 下限已定。取一固定 $n$ 足够大，$T=b^n\ge A$，且 $\log C_1\le n$，即得 (1)。反链的整个字母数这时也有固定上盖，每只末位及所用私有处理的相容概率有共同正底，故整环的 $\kappa$ 确实可统一选择。它可以很小，(7) 不需要以它去乘失败概率。
