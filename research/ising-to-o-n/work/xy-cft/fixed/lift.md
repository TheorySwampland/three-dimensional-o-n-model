# 由磁外网的交并恢复整份物理代数

**研究推导，待复核。** 三维自由 XY，$\beta_\chi$，任一方差单位磁场聚点、实现列及**固定**自由超滤。采用[物理 Lorentz 网](../armmotion/boost.md) $\mathcal F$、其紧交换群 $G$、物理真空生成空间 $\mathcal K$ 和磁空间 $\mathcal H=\mathcal K^G$。写 $p$ 为到 $\mathcal H$ 的投影，$c(X)=pX|_{\mathcal H}$。$\mathcal N$ 表[由磁双锥的外楔交生成的网](../pulserow/join.md#时空中的同一代数)。本页不要求 W 或 $p=1$。近光试验可以在**另一份**超滤上作，只要两者有同一磁聚点。

## 共同小盒

若 $D$ 是 $G$ 保持的冯诺依曼代数，则
$$
                  c(D)=c(D^G),
$$
因为 Haar 平均不改变压缩。右侧是正规表示的像，因而是冯诺依曼代数。如果 $\Omega$ 分离 $D$，此表示忠实。以下有两条传递规则。

* 若 $\Omega$ 分离 $D$，且 $D$ 含一只非空小开双锥的物理代数 $L$，则
  $$
                      D=L\vee D^G .                                 \tag{1}
  $$
* 若 $\Omega$ 对 $D$ 循环，则
  $$
                      c(D')=c(D)' .                                 \tag{2}
  $$

为证 (1)，可先把 $L$ 缩小到有非空开类空补的双锥。对 $D$ 中按 $\chi$ 变换的本征算子 $Y$，令 $X_j\in L$ 也按 $\chi$ 变换，置 $R=\sum_{j=1}^l X_j X_j^*$。则
$$
                 R(R+\epsilon)^{-1}Y
                      =(R+\epsilon)^{-1}\sum_j X_j(X_j^*Y)
                                                \in L\vee D^G .
$$
由[各荷的支撑 (5)](../armmotion/boost.md#用一只重叠开盒补入各荷)，先送 $\epsilon$ 到零，再取有限表的增极限即得 $Y$。这里 $Y\ne0$ 时 $Y\Omega\ne0$，所以相应特征标确实出现。最后用紧群的本征算子生成性即可。

式 (2) 向右的包含用两侧同时取 $G$ 不动元。反向，若 $T\in c(D)'$，在稠密域 $D\mathcal H$ 的线性包上置
$$
            \widetilde T\sum_i A_i\xi_i=\sum_i A_i T\xi_i ,
                  \qquad A_i\in D,\quad\xi_i\in\mathcal H .
$$
正 Gram 矩阵 $[c(A_i^*A_j)]$ 同对角作用的 $T,T^*$ 对易，故右边范数至多为输入范数的 $\|T\|$ 倍。此有界延拓在 $D'$ 中，限制于 $\mathcal H$ 为 $T$，由定义还同 $G$ 对易。这个证明与[开重叠外端的提升](../pulserow/join.md#外端的压缩对偶)相同。

特别，考虑同一只 $L$ 和同一份有分离真空的 $G$ 不变上盖 $R$ 之间的全部 $G$ 不变代数。则
$$
       \boxed{\quad
           L\subset D_i\subset R\quad\Longrightarrow\quad
           \begin{cases}
             D_1\subset D_2\ \Longleftrightarrow\ c(D_1)\subset c(D_2),\\
             c(\bigcap_iD_i)=\bigcap_i c(D_i).
           \end{cases}
          \quad}                                                    \tag{3}
$$
事实上 $c$ 在 $R^G$ 上忠实，故所有不动部分都可按 $c$ 判包含，且交自动提升。再用 (1)。这里只对非空族使用交公式。对相互无共同上盖的物理代数，本页不假设磁压缩能判包含。

## 连通开区的单次压缩

任意连通非空时空开集 $O$ 满足
$$
                    \boxed{\qquad c(\mathcal F(O))=\mathcal N(O).
                                                               \qquad} \tag{4}
$$
先将一只紧内闭双锥 $K$ 搬到时间零底为闭盘的参考系。[物理开片的发展 (1)](../armmotion/boost.md#水平投影与物理网)及[紧凸片的提升 (3)](../pulserow/convex.md#每个方向的同一提升)把 $\widehat M(K)$ 提升到任一稍大的同心双锥中的物理代数。物理 Lorentz 表示限制到磁空间为原表示，故可搬回。取全部 $K$ 得 $\mathcal N(O)\subset c(\mathcal F(O))$。

反向，在任一紧内开双锥 $D$ 上有
$$
                  c(\mathcal F(D))\subset
                                \widehat M(\overline D),
$$
由[所有方向的楔不动部分 (3)](../armmotion/boost.md#群与楔)逐个外楔得到。再由[物理开覆盖可加性](../armmotion/boost.md#水平投影与物理网)，只须把在有开重叠的两份区域上分别已得的包含传到其并。确实若 $O_1,O_2$ 交于一只小双锥，则取交内小盒代数 $L$。有
$$
                         1\in\overline{\operatorname{span} LpL}^{\,s}.
$$
因为 $pXp=\left(\int_G gXg^*\,dg\right)p$ 对 $X\in L$ 成立，该线性包自伴且对乘法封闭，而 $L\Omega$ 稠密。于是照[插入磁投影 (2)](../pulserow/join.md#连通开集)，在两份区域的交替词中逐处插入，压缩后得到两端的单次压缩的乘积。因此并的单次压缩属于这两个单次压缩生成的代数。最后对覆盖 $O$ 的小双锥，任何有限组均可沿 $O$ 内路径补成逐次有开重叠的有限组，得到 (4)。这里没有把不相交的两份物理区域各自先作压缩后再相乘。

## 光面的物理对偶

沿用[开几何内区](cap.md#开几何内区)的 $u=x+t,v=x-t$ 及 $W_h,W'_h$。若 $|h(y)|\le C(1+y^2)$ 逐点成立，则两开区都非空连通。以正侧为例，若一点在内区，减小 $u$ 而保持正值、增大 $v$ 仍在内区。故任意两点可先移到同一充分小的 $u>0$，再增大到同一充分大的 $v$，其间的有界横段均在内区，因上二次界和横向平方项。反侧用反射。

设 $h^*,h_*$ 为该文的逐点上、下正则化，$\mathcal A_h$ 为磁光面代数。按 (2)、(4) 和[几何认同 (2)](cap.md#开几何内区)，
$$
    c(\mathcal F(W_h))=\mathcal A_{h^*},\qquad
    c(\mathcal F(W'_h)')=\mathcal A_{h_*}.
$$
两份物理代数有包含，左边含有小双锥代数，右边真空分离。故由 (3)，
$$
       \boxed{\qquad \mathcal F(W_h)'=\mathcal F(W'_h)
                        \quad\text{若 }h\text{ 几乎处处连续}.\qquad} \tag{5}
$$
若磁光向动量的正谱空间非零，该充分条件也是必要的。特别是**整个物理空间**的纯抛物线切口也满足对偶。此处只要求磁场层面上的[圆盘试验](../aperture/quadratic.md#结论)，不用另给物理激发选格距。

## 所有 Borel 剖面

对任一至多二次增长的 Borel 函数 $h$，取 $q=C(1+y^2)$，$C>0$ 充分大使 $-q\le h\le q$。存在唯一的 $G$ 不变代数 $\mathcal C_h$ 满足
$$
        \mathcal F(W_q)\subset \mathcal C_h\subset\mathcal F(W_{-q}),
              \qquad c(\mathcal C_h)=\mathcal A_h.                   \tag{6}
$$
在任意更大的 $C$ 上仍为同一份代数。事实上由 (3) 有唯一性。取递增紧集 $K_j$，在每个 $K_j$ 上 $h$ 连续，其并模零集覆盖实线。可在各有界紧段上用 Lusin 定理后取有限并。置
$$
                   h_j=-q+(h+q)\mathbf1_{K_j} .
$$
这些函数上半连续，$h_j\uparrow h$ 几乎处处。由 (4) 和[可测切口的交并 (1)](cap.md#可测剖面)，取
$$
                         \mathcal C_h=\bigcap_j\mathcal F(W_{h_j})
$$
即满足 (6)。因此 $\mathcal C_h$ 只依赖 Lebesgue 等价类。对一般给定的逐点代表，有
$$
        \boxed{\qquad \mathcal F(W_h)=\mathcal C_{h^*},\qquad
                     \mathcal F(W'_h)=\mathcal C_{h_*}' .\qquad}     \tag{7}
$$
用 (5) 对 $\pm q$ 保证两侧在相应公共区间内，然后按 (3) 及压缩公式判等。两份正则化已定义时 (7) 也适用于不可测的原函数。

当非空族 $h_i$ 有共同二次增长界时，
$$
           \boxed{\quad
             \bigcap_i\mathcal C_{h_i}=\mathcal C_{\operatorname{ess\,sup}_i h_i},
             \qquad
             \bigvee_i\mathcal C_{h_i}=\mathcal C_{\operatorname{ess\,inf}_i h_i}.
           \quad}                                                   \tag{8}
$$
第一式由 (3) 及磁层的交得到。第二式的左边包含各不动部分，故其压缩包含磁层的并。右边包含各项，也包含左边，再按 (3) 即得。最后以 $J_{\rm p}$ 表物理平楔的模共轭。有
$$
                      J_{\rm p}\mathcal C_hJ_{\rm p}=\mathcal C_{-h}'.
                                                                    \tag{9}
$$
两边都在 $\mathcal F(W_{-q})'$ 与 $\mathcal F(W_q)'$ 之间，前者仍含小双锥代数。由[物理几何反射](../armmotion/boost.md#正确的群律)、(2) 及磁反射公式，两者磁压缩相等，故由 (3) 得证。
