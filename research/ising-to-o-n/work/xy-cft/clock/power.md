# 跨时刻方向矩的阶数和成团费用

**条件原格推导，待复核。** 在三维 $\beta_\chi$ 自由 XY 下，假设 W、H，沿用[后验方向的联合矩](../operator/direction.md)中相隔的时刻、真胞、公开设计和方向，记 $\beta=3-2\Delta$，$d=1-\beta/3=2\Delta/3$。可以在每一层分别提高方向平方的指数，费用只随该指数的 $3/\beta$ 次幂增长。由此[联合抽源后的成团费用](../operator/sparse.md#所需的联合矩)中的 $\log\log$ 可取 $d$ 次幂。

## 逐层提高补充精度

第 $j$ 层预选任意确定数 $\lambda_j\ge1$，在 $k_j$ 个不同胞 $D_j$ 上各取一枚单位方向 $e_{ji}$，可在看过所有报告后选择。对 $T_{ji}=\sqrt{t_j}X|_i$，有
$$
  \boxed{\quad
   E\prod_j\mu_j\exp\left(
         \lambda_j\sum_{i\in D_j}|e_{ji}\cdot T_{ji}|^2\right)
          \le \exp\left(C\sum_j k_j\lambda_j^{3/\beta}\right).
       \quad}                                                       \tag{1}
$$
$C$ 允许依赖固定胞宽倍数 $b$。固定所有有限参数及上界后，原格可先取充分大外截断、再取充分小格距。下文对一个固定球面只用有限个指数。这里不要求改变底表的设计。

记 $E_j$ 为所取各胞的并，$s_j=t_j^{-1/\beta}$，$U_j$ 为这些胞心半径 $C_b s_j$ 球的并，$C_b$ 取足够大。按[附带方向 (3)](../isolation/pilot.md#附带独立方向)，逐样本上盖是 $e^{C k_j}f_j$，其中
$$
 f_j=\sqrt{g_{E_j}(B\lambda_j t_j,Y_{t_j})}
$$
为补充报告的条件密度二阶范数，$B$ 充分大固定。给出所有设计，对固定 $q\ge1$，
$$
          E[f_j^q\mid Y_{t_j}|_{U_j^c}]
                   \le \exp(C_q k_j\lambda_j^{3/\beta}).           \tag{2}
$$
事实上以重叠的 Jensen 将 $q$ 次幂变成 $q$ 倍补充精度，在长度 $s_j\lambda_j^{-1/\beta}$ 上以至多 $C k_j\lambda_j^{3/\beta}$ 个球覆盖 $E_j$。这些球统一扩大一个固定倍数仍在 $U_j$ 内。以新长度为自然单位，底表属于降级，补充强度是固定比例，遂由[给定更外部的多球估计 (2)](../exit/many.md#一层内用真外部隔开各盒)及[原格实现](../isolation/pilot.md#取整表)得 (2)。也可先在小球扩大并外作条件估计，再收回 $U_j^c$。

按[各位置的高斯桥](../operator/direction.md#各位置的桥并不等长)取路径倾斜律 $\nu$，记 $D$ 为给定设计后的总相对熵。由[时间步条件熵 (4)](../exit/many.md#多区域的条件熵)，$\sum_j d_{t_j}^\nu(U_j)\le C\sum_j k_j+C'D$。这里用的是**旧长度**和本来的时刻表，无需让 $\lambda_j t_j$ 相互有间隔。在 (2) 上作条件熵变分，取 $q>C'$，再作总路径变分即得 (1)。常数统一于设计，故可以对设计平均。

## 只给大读数付随档增长的指数

在[大值位置的估计](../operator/sparse.md#只点出读数大的位置)保留原来的 $\eta_l=(1+l)^{-D_1}$、$D_1>A+2$，将截断改为
$$
              K_l^2=K_*^2+C_1\log(2+l)^d .
$$
用同一方向 $F_i$ 和上述新截断定义 $W_{i,l}$，取
$$
   W_U=\max_{i\in U}\max_{1\le l\le\lceil\log(e+1+\#V)\rceil+1}
                 \mu W_{i,l},
$$
其中 $\#V$ 是该层有限球面图的胞数。任意固定 $L\ge1$ 都可取 $K_*,C_1$ 足够大，使
$$
                    E e^{L\sum_j W_{U_j}}\le C_L^m\prod_j|U_j|.   \tag{3}
$$
给出改动处。沿用从根往返记录大位置的证明，在选定一层的 $l$ 及非空有序表后，放大本层指数至
$$
                  a_l=L+\log(2+l)^{\beta/3}.
$$
只在正超额上作此放大。对指数的正部最大值用一加各项的和上盖。列表为 $v_1,\ldots,v_k$，根为 $v_0$ 时，一项的上盖为
$$
      \exp\left(2a_l\sum_{p=1}^k |F_{v_p}|^2
                  -a_lK_l^2 k
                  -\tfrac12 a_l\eta_l\sum_{p=1}^k
                                  d_0(v_{p-1},v_p)\right).
$$
取后验 Jensen 后，对每层预选的列表组合用 (1)。每个新位置求和只付
$$
                   C\eta_l^{-3}\exp(C(2a_l)^{3/\beta}-a_lK_l^2)
                              \le(2+l)^{-2}
$$
因为 $a_l^{3/\beta}\le C_L+C\log(2+l)$，$a_l K_l^2\ge L K_*^2+C_1\log(2+l)$。按 $k,l$、根依次求和即得 (3)。有限球面图的[预算 $X$](../operator/sparse.md#逐层选定的预算)至多是一加全图胞数，故所取的 $l$ 已足以代入下文，无须对原格上全部无界剂量同时取极限。

## 使用范围

假设[多源矩 (2)](../operator/sparse.md#所需的联合矩)，允许该文末尾的源数放宽。例如可用[小孔单层检验](mismatch.md#提高标签检验中的相关门槛)及[多层留孔](nest.md)。采用该文的同一成团数 $N_U$ 及 $h(x)=\log(e+\log(e+x))$。任给 $a>0$，以足够小的常数定义 $N_U$，则有
$$
 \boxed{\quad
       \|C_U\|_{\rm op}\le R_U+C_a N_U h(N_U)^d,\qquad
       E e^{a\sum_j R_{U_j}}\le C_a^m\prod_j |U_j|.
       \quad}                                                       \tag{4}
$$
事实上在[截断和分组](../operator/sparse.md#截断和分组)取 $l=\lceil\log(e+X)\rceil$，$K^2\le C h(X)^d$。所有按 $K^2$ 乘低相关项和较远分片的估计仍成立。保留行和时 $n\ge X/(4\log(e+X))$，故 $K^2 n\le C n h(n)^d$。其余仍按该文吸收，用 (3) 代入即得 (4)。空间加权绝对值矩阵只用固定方向指数，结论不变。这里 $d<1/2$，但 (4) 仍未给出最后一项本身的足够高联合指数矩。
