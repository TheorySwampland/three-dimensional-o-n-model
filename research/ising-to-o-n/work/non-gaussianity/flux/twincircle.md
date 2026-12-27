# 零场圈表上一并指定许多访问

**研究推导，待复核。** 采用[无色圈的独立染色](../amplitude/sparse.md#给定无色圈的独立染色)的有限图展开。以下先只对经过边的圈作标记。固定有限 $N\ge3$。

## 一份圈表

逐边展开并在每个点配对。给定无色圈，各圈独立均匀选色。若点 $i$ 上有 $k_i$ 个接合，给每个接合形状一，余量形状 $N/2$，按 Dirichlet 分配总质量一，不同点独立。写 $T_i^\gamma$ 为属于圈 $\gamma$ 的份额和，$r_i$ 为余量。于是单轴平方减去均值 $q_i=(s_i^1)^2-p$，$p=1/N$，可实现为
$$
           q_i=\sum_\gamma T_i^\gamma(\xi_\gamma-p)
                         + r_i (\eta_i-p) ,
$$
其中 $\xi_\gamma$ 独立 Bernoulli$(p)$，$\eta_i$ 独立 $\operatorname{Beta}(1/2,(N-1)/2)$，这两族独立于无色圈及份额。

取 $k$ 处带编号的标记 $x_1,\ldots,x_k$，位置可重合。给每枚标记指定一枚经过边的圈，允许几枚标记取同一圈。以 $\mathcal F$ 表每个用到的圈都至少有两枚标记的所有指派。则有
$$
     \boxed{\qquad
           \mathbb E\sum_{f\in\mathcal F}\prod_{a=1}^k
                      T_{x_a}^{f(a)}
                \le C_N^k\operatorname{per}
                   \left[\mathbf1_{a\ne b}G_{x_a x_b}\right].
         \qquad}                                                     \tag{1}
$$
$G$ 为普通复二点。左边已对指派求和，包括所有标记投在同一圈的项。这里只对总和给出上界，未按每种循环次序分别归一。若取极限还需以二荷单位除过标记，(1) 本身保留普通二点与二荷的比值。

事实上令 $M_l=\mathbb E(\eta_i-p)^l$。对 Beta 密度作一次分部得到
$$
       (N/2+l-1) M_l=(l-1)
           \big[p(1-p)M_{l-2}+(1-2p)M_{l-1}\big],\qquad l\ge2 .
$$
因此各 $M_l$ 非负，因 $M_0=1,M_1=0,p<1/2$。同样 Bernoulli 中心矩在一次为零，$l\ge2$ 时至少 $c_N^l$，直接按两点概率计算。将 $\mathbb E\prod_a q_{x_a}$ 按圈及余量分组，固定份额后每项非负，留下 $\mathcal F$ 的项即可，再用[无迹二次词 (1)](twinword.md#有限图)得 (1)。

## 带任意非负势的一枚圈

给非负格点权 $v$，在[有指定根的场估计](twindet.md#结论)中取 $h_i=C_N v_i$，常数放大到足以用于上式 (1)，并要求相应的 $\|L\|_{\rm op}<1$。对两点 $i,j$，有
$$
   \mathbb E\sum_\gamma
       T_i^\gamma T_j^\gamma
        \exp\left(\sum_u v_u T_u^\gamma\right)
       \le C_N^2\frac{e^{-\operatorname{tr}L}}{\det(I-L)}
        \left[M_{ij}^2+(M-G)_{ii}(M-G)_{jj}\right] .
$$
确实逐次展开指数，对 $k\ge2$ 枚全部落在同圈上的标记用 (1)，再按[穿根与不穿根的分组](twindet.md#圈与根之间的路径)计算。这里的左侧不对余量作任何额外分解，未将只占一个格点而不经过边的圈加入求和。
