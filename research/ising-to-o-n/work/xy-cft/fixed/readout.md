# 有界局部量子算子的球面标记

**研究推导，待复核。** 使用[不动场的模幂换图](cayley.md)的条件及记号。对固定场取任一物理实现 $\mathcal F$，用 $p$ 表其磁投影，$c(X)=pX|_{\mathcal H}$。先给出所有能级同时适用的二阶读数，再对任意固定截止给出全部有限矩的同一份球面真场代表。这些结论在磁压缩上读取，不要求 $p=1$。

## 同一份读数

对于 $X\in\mathcal F(D_r)$，由[物理压缩 (4)](lift.md#连通开区的单次压缩)和[原磁网的认同 (1)](equal.md#不动场的原磁网等于磁外网)，$c(X)\in M(D_r)$。取任意 $R\ge r$，令
$$
       v_R(X)=\mathcal J L_{1/R}c(X)\Omega,\qquad
       J_\lambda(X)=R^\lambda E_\lambda v_R(X),
$$
其中 $E_\lambda$ 表径向能量 $\lambda$ 的复正交投影。也可直接取 $X\in M(D_r)$ 并略去 $c$。由[模幂的缩放 (1)–(2)](cayley.md#映射)，
$$
     \boxed{\quad
        \|v_r(X)\|\le\|X\|,\qquad
          v_R(X)=(r/R)^D v_r(X)
            =\sum_\lambda R^{-\lambda} J_\lambda(X).
              \quad}                                               \tag{1}
$$
因此 $J_\lambda$ 不依赖所选半径。真空项等于 $\langle\Omega,X\Omega\rangle\Omega$。若 $h$ 是给定的非负截止，$\lambda_+$ 为首个大于 $h$ 的能量，则去掉 $\lambda\le h$ 后误差至多
$$
                      (r/R)^{\lambda_+}\|X\| .
$$
用 $(r/R)^h$ 也可，此时常数一对全部不动场共同适用。若无更高能量，余项为零。任一项均用径向 Hilbert 范数，不给出现实时间算子范数下的无穷级数。

以 $\alpha_{t,y}$ 表真实时空平移的共轭。对任意实 $t,y$ 有
$$
     J_\lambda(\alpha_{t,y}X)=
          \sum_{\substack{m\ge0\\m\le\lambda}}
            \frac{(-itP_0+y\cdot\mathbf P)^m}{m!}
                                  J_{\lambda-m}(X),                 \tag{2}
$$
不存在的能级取零。只须取 $R>|t|+|y|+r$ 再用[有限谱带上的平移 (3)](cayley.md#映射)。在磁网按真长度放大 $s$ 倍时，各 $J_\lambda$ 乘以 $s^\lambda$。在整个物理空间上若给定保真空伸缩且在磁层限制到这一伸缩，同样成立。对原格沿收敛列取得的局域有界算子，先在每份固定的几何量上取单次压缩。公式未要求压缩与两个未知算子的乘积交换。

## 类空外端的误差

取 $Y\in M(D_R)'$，令
$$
        v_R'(Y)= C e^{\pi B/2} L_{1/R}Y\Omega .
$$
由对易代数的 Tomita 图，$\|v_R'(Y)\|\le\|Y\|$。谱演算直接给
$$
 \begin{aligned}
    \langle Y\Omega,c(X)\Omega\rangle
         &=\langle v_R'(Y),v_R(X)\rangle,\\
    \left|\langle Y\Omega,c(X)\Omega\rangle
       -\sum_{\lambda\le h} R^{-\lambda}
                   \langle v_R'(Y),J_\lambda(X)\rangle\right|
         &\le(r/R)^{\lambda_+}\|Y\|\,\|X\| .
 \end{aligned}                                                       \tag{3}
$$
若 $Y$ 来自物理的 $\mathcal F(D_R)'$，以 $c(Y)$ 代替即可。因为磁盘内每个算子有同盘紧群不动提升，故 $c(Y)\in M(D_R)'$。若 $X,Y$ 至少有一枚与 $p$ 对易，则 (3) 左边也等于原物理真空配对。两枚都带非平凡物理荷时，未包含两端间通过非磁扇区的项。

作为例子，若 $X$ 在磁自旋共同反号下为奇，则首能级为 $\Delta$，其整个空间只有[两个磁分量](../stress/fusion.md#只假定共形子列时)。偶且去均值时，首能级至少 $2\Delta$。每个固定场上在保留任意给定有限带后，有实谱的严格幂次余量。

## 同半径的真磁场代表

[球面芽和有限带的实矩 (2)](../oddgain/fixed.md#有限带在真球上的矩)将 $\mathcal H_{\rm rad}$ 等距实现为单位球面的真磁场共同芽上的 $L^2$，每份有限带中的同一向量有全部有限矩。复系数可分实虚两份。故有如下两种局部随机变量，均通过缩放至半径 $r$ 的球面读出。

* $F_{r}(X)$ 取 $v_r(X)$ 的球面代表，有 $\|F_r(X)\|_2\le\|X\|$。
* $F_{r,h}(X)$ 取 $E_{\le h}v_r(X)$ 的同一份代表，对任意固定 $1\le q<\infty$ 有
  $$
             \|F_{r,h}(X)\|_q\le C_{P,h,q}\|X\| .
  $$
  常数可依不动场 $P$，与半径和 $X$ 无关。

两份变量从半径 $r$ 的球面向半径 $R>r$ 的球外取条件平均后，二阶误差至多 $(r/R)^{\lambda_+}\|X\|$。这正是 (1)，因为同心径向热半群是[缩小后投到外球面](../multiplication/germ.md#共形时传到能量)，球面芽给定后内外独立。特别可在若干互离小球中同时读出固定截断。替换其中一项时，只要其余读数的积位于相应外端且二阶可积，误差由该二阶范数乘以上式控制。对其它各球的有限带代表用 Hölder 即有此界。

若已使用[不动场上固定报告的真实实现](../modulus/label.md#在真磁场上实现固定字母)，对 $F_{r,h}(X)$ 取其给定全部字母的条件平均 $\mathcal R F_{r,h}(X)$。由该文的[局部读数 (3)–(4)](../modulus/label.md#从一格字母读到全部有限能带)，对每个径向能级 $\lambda$ 都有
$$
        J_\lambda^{\rm 字母}(\mathcal R F_{r,h}(X))
                  =\mathbf1_{\lambda\le h}\,J_\lambda(X).          \tag{4}
$$
其中任取比球略大的读数盒即可。单位球的外侧正余量由按定义先嵌入更大球获得。由[真实后验局部性 (5)](../modulus/label.md#后验的局部性)与任意固定高矩插值，该报告函数属于[全部有限矩的层权空间](../relative/lift.md#实部的二阶估计)。式 (4) 是在同一真场的实部配对上得到的，未把它延伸到驻定代数的非零阶系数。

最后，每份固定的有限带允许用有界磁盘算子实现任意标记。确实 $\mathcal J M(D_1)\Omega$ 稠密，因为 $M(D_1)\Omega$ 是 $\Delta_{M(D_1)}^{1/2}$ 的核心，故也是其四分之一次幂的核心，后者的像稠密。投影到有限维即满射。选取一组基的有界原像，固定场、固定能带下即有有界线性右逆。由紧群不动提升可将这些原像放入同一物理盘。这里没有给出跨场一致的右逆范数。
