# 每个壳只放一枚层间观测的反对称两点

**研究推导，待复核。** 三维最近邻零场临界自由 XY。暂取[非零全格距磁极限](../normalization.md)，只用它给出的二点正规变化和[严格端点](../endpoint/strict.md)。写 $X,Y$ 为两实坐标，$K(u,v)=\langle X_u X_v\rangle=G(u-v)/2$，
$$
      g(r)=G(re_1)=r^{-q+o(1)},\qquad 1<q=2\Delta<3/2 .
$$
令原自旋 $s$ 与另一份 $s'$ 独立。取 $a=0$，$|b|_\infty=R$，固定 $0<\theta<\theta'<1$。设
$$
 B=\exp(L\sqrt m),\qquad
 R_j=\lfloor R^\theta B^j\rfloor,\qquad
 A_j=\{x:R_j\le |x|_\infty<2R_j\},\qquad 1\le j\le m ,
$$
其中 $L$ 为充分大的固定常数，$m$ 取满足 $R^\theta\exp(Lm^{3/2})\le R^{\theta'}$ 的最大整数。特别 $m\asymp(\log R)^{2/3}$，末壳离 $b$ 仍有一个以上的倍率 $B$。记
$$
             S_j=\sum_{x\in A_j}K(a,x)\asymp R_j^3 g(R_j),
       \qquad V_j=S_j^{-1}\sum_{x\in A_j}s_x\cdot s_x'.
$$

## 两种检验

给 $0<\epsilon\le m^{-1/2}$，有
$$
  \boxed{\quad
 \left|\frac{\langle X_a(X_b-X_b')\prod_{j=1}^m(1+\epsilon V_j)\rangle}
                  {K(a,b)}-(1-\epsilon)^m\right|
                             \le C e^{-2\sqrt m}.
 \quad}                                                            \tag{1}
$$
同时存在 $c_0,C>0$，使任意 $0\le t_j\le c_0$ 满足
$$
  \boxed{\quad
       \frac{\langle X_a(X_b+X_b')\exp(\sum_j t_jV_j)\rangle}
             {K(a,b)}\le C\exp(C\sum_j t_j).
  \quad}                                                            \tag{2}
$$
式 (1) 不把 $1+\epsilon V_j$ 当作概率密度。它允许在[实际双流开迹](replica.md)的时间上控制每个壳只有一次的负项。

## 每个壳至多一次

固定被选的 $k$ 个壳，依次在各壳取一点 $x_i$，记 $x_0=a,x_{k+1}=b$。每个点积取同一实坐标在两层各一枚腿。由每层总腿数的奇偶性，只有偶 $k$ 的 $X_b$ 项、奇 $k$ 的 $-X_b'$ 项能留下，记去掉符号的矩为 $M$。有
$$
           \left|\frac{M}{\prod_{i=1}^{k+1}K(a,x_i)}-1\right|
                                    \le C m^C B^{-\gamma}             \tag{3}
$$
对某个固定 $\gamma>0$ 成立。$M$ 已包含各点积两种坐标的求和。

为证 (3)，先看各层所有腿均取 $X$ 的项。由 Ginibre，此项至少是顺序链 $\prod_{i=0}^k K(x_i,x_{i+1})$，因为同层隔一段取一对，$X$ 的任意乘积都是非负系数的余弦和。上界用[指定配对的逐条抽取](../arm/vacuum.md#记号与抽路)，所有实矩都非负，每个同色同层配对项至多付其 $K$ 乘积。对 $i<j$ 有
$$
           K(x_i,x_j)=K(a,x_j)(1+O(B^{-1})).
$$
确实由[反射谱的一步差](../../xy-threshold/separation.md#二点的固定平移和好壳)及正规变化，误差至多为 $C|x_i|g(|x_j|)/|x_j|$。这里及以下 $|\cdot|$ 是最大范数。写 $u_j=K(a,x_j)$。由位置比较及正规变化，对充分大的 $R$，每个 $u_{j+1}/u_j\le B^{-\gamma_0}$，其中 $\gamma_0>0$ 固定。

把两层的配对边都放在有序表 $0,\ldots,k+1$ 上。横跨第 $i$ 个间隙 $i\mid i+1$ 的边数为奇数 $1+2d_i$，$d_0=d_k=0$。在点 $i$ 接到更早点的腿数是 $1+d_{i-1}-d_i$，故每项除以 (3) 的分母后至多为
$$
       (1+C/B)^{k+1}\prod_{i=1}^{k-1}(u_{i+1}/u_i)^{d_i}.
$$
若 $D=\sum_i d_i=0$，只有顺序链可行。按从内到外的顺序，唯一待接的腿确定所接坐标和层，新的一腿在另一层。若 $D>0$，至多 $2D$ 个内部点满足 $d_{i-1}+d_i>0$。列出这些点，各记坐标及两个腿分别接到哪条已打开的腿，或记为待接。每个普通点都由唯一待接的腿决定。故固定 $D>0$ 的选择数至多 $(Cm)^{CD}$。由于 $B=\exp(L\sqrt m)$，对 $D\ge1$ 求和得到 (3)，可缩小 $\gamma$。

每个选中壳按 $S_j$ 归一求和恰好消掉 (3) 的主项。故误差至多 $C m^C B^{-\gamma}(1+\epsilon)^m$。增大 $L$ 得 (1)。

## 指数检验

按非负实坐标展开与逐项 Wick 上界，(2) 的分子至多为两份协方差 $K$、各有两个独立坐标的高斯场的同一读数。置 $\lambda_x=t_j/S_j$ 于 $A_j$，其余为零，$D=\sqrt\lambda K\sqrt\lambda$。记 $g_j=g(R_j)$。分壳后的 Hilbert–Schmidt 范数满足
$$
       \|D_{ij}\|_{\rm HS}\le C\sqrt{t_it_j}\sqrt{g_j/g_i}
                                      \qquad (i\le j).
$$
对 $i=j$ 用 $q<3/2$ 给 $\sum_{|x|\le 5R_i}G(x)^2\le C R_i^3 g_i^2$，其余用位置比较。因而 $c_0$ 充分小时，$\|D\|_{2\to2}\le 1/2$ 且 $\operatorname{Tr}D^2\le C\sum_j t_j^2$。高斯读数恰为
$$
 \det(1-D^2)^{-1}
  \left[K(a,b)+
        \langle \sqrt\lambda K(\cdot,a),
                  (1-D)^{-1}\sqrt\lambda K(\cdot,b)\rangle\right].
$$
配分因子至多 $\exp(C\sum_jt_j^2)$。

为保留长腿，两个向量在第 $i$ 块的二范数分别至多
$C\sqrt{t_i g_i}$ 和 $CK(a,b)\sqrt{t_i/g_i}$。令
$$
           w_i=\exp(C_1\sum_{j\ge i}t_j),\qquad
           v_i=\sqrt{t_i/g_i}\,w_i .
$$
删去 $t_i=0$ 的块。在各块二范数除以 $v_i$ 取上确界的范数下，$D$ 的算子范数至多
$$
 C\sup_i\left[\sum_{j\ge i} t_j w_j/w_i
              +\sum_{j<i} t_j(g_i/g_j)w_j/w_i\right]\le 1/2.
$$
第一项在 $C_1c_0\le1$ 时由相邻 $w$ 差求和至多 $2/C_1$。先取 $C_1$ 充分大再缩小 $c_0$。第二项由壳间几何衰减吸收。故括号内的整个高斯两点至多为 $C K(a,b)(1+\sum_i t_iw_i)$，得到 (2)。
