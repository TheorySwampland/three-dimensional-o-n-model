# 将两份正平移的每次增加沿横向切开

**条件定理，研究推导待复核。** 三维零场自由 XY 在 $\beta_\chi$。取[非零全格距磁极限 W](../normalization.md)、[二进压强前缀均值有界](../entropy/mean.md)、[一次项的算子核心](../modulus/sum.md#附加的算子条件)。若再有
$$
 \boxed{\quad
       \mathcal R(\xi)=Q[H\xi]-\Re\langle H^2\xi,Q\xi\rangle
                              \ \le\ H[\xi],\qquad
               H=P_u,\quad Q=P_{y^2},
       \quad}                                                       \tag{1}
$$
则全部磁矩共形。测试取 [反向曲率](../weakform/return.md#等价条件)中 $p=P_v$ 支在正紧段、$Q$ 有界段的 $\operatorname{Dom}H^2$ 向量。等价地，可在任一非空相对开形状上给 $F[w]=2\Im\langle Cw,bw\rangle$ 有限的常数下界 $-K_0\|w\|^2$，测试和算子表示按该处约定。

这个符号与[正下界判据](curvature.md)相反。这里**没有**以 W 证明 (1)、压强条件或自伴核心。证明中也没有先由平移分裂认定余项为零。

## 一条递减的楔代数列

由[两份正平移](remainder.md)有
$$
          H=H_\infty+H_{\rm r},\qquad
       Z_t H Z_{-t}=H_\infty+e^{-2t}H_{\rm r}.
$$
两项强交换，各自的正向平移都将右楔 $\mathcal M$ 共轭至其中。$Z_t$ 保真空、楔、光向动量 $p$ 及横向平移。假设不共形，使用[一次磁信号](signal.md#一步的下界)和其中的 $d=\Delta-1/2$、$K$。取足够大的整数 $n$，令
$$
    \epsilon=\frac1n,\quad w=K\epsilon^{-d},\quad
    A_j=e^{i((1+j\epsilon)H_\infty+2^j H_{\rm r}-p)},\quad
    \mathcal M_j=A_j\mathcal M A_j^*
               \qquad(0\le j\le n).
$$
最初 $\mathcal M_0$ 是向正 $x$ 轴平移一的物理右楔。每一步有
$$
       A_{j-1}^* A_j=Z_{t_j} e^{i\epsilon H} Z_{-t_j},\qquad
                   e^{-2t_j}=2^{j-1}/\epsilon ,\qquad 1\le j\le n .
                                                                    \tag{2}
$$
这给出递减列。第 $j$ 步用 $A_{j-1} Z_{t_j}$ 把原楔送到当前起点。回到原楔坐标，对侧的平移恰为
$$
        Z_{-t_j} A_{j-1}^* Z_{t_j}
                    =e^{i(p-(1+(j-1)\epsilon)H_\infty
                                           -\epsilon H_{\rm r})}.   \tag{3}
$$
这里按 $2^{j-1}$ 与 $\epsilon$ 的比值选 $t_j$，(2) 给一份完整的物理 $H$，(3) 使此前累积的余项也只需支付 $\epsilon$。两者同时成立。

## 一步中用多个不相容的试验

用 [另一张光面](signal.md)给出的 $\widetilde P_f$。取任意整数 $k\ge1$，选中心
$$
                      y_i=5wi,\qquad 1\le i\le k .
$$
取一份连续 $0\le f\le1$ 在 $[-w,w]$ 等于一、在 $[-2w,2w]$ 外等于零。置 $f_i(y)=f(y-y_i)$，$g_i=\sum_{\ell<i} f_\ell$。在第 $j$ 步的原楔坐标中，先逐次作
$$
                   \theta_i=\operatorname{Ad}
                                e^{i\epsilon\widetilde P_{f_i}}
                       \quad(1\le i\le k),
$$
最后补上 $1-\sum_i f_i$ 的同类内移。它们的复合正好是 $\operatorname{Ad}e^{i\epsilon H}$。各步所用的相反光面是相对于 (2) 的坐标选择，不要求它们跨步交换。

设 $\mathcal B$ 为左侧原反楔 $\mathcal M'$ 中一份有界内区代数，稍后选取。以 $I(\mathcal D:\mathcal B)$ 记楔侧子代数 $\mathcal D\subset\mathcal M_0$ 和它的真空互信息。按[一边截成有限方窗](loss.md#一边截成有限方窗)，所有联合态都可以用正规空间张量积读出，且互信息有限。等同 $\mathcal M_{j-1}$ 与 $\mathcal M$ 后，用 $\alpha=\theta_1\cdots\theta_{i-1}$ 的像作为当前右代数。从 $\alpha$ 变到 $\alpha\theta_i$ 的互信息降量记为 $L_{ji}$。这些同态保持真空边缘，余下的补足内移只会再降低互信息。因此
$$
             \sum_{j=1}^n\sum_{i=1}^k L_{ji}
                               \le I(\mathcal M_0:\mathcal B).       \tag{4}
$$

对每个 $L_{ji}$，用[一步恢复 (3)](loss.md#一步的恢复通道)。这里模推进对另一张光面位移的权与该处反号，KMS 伴随仍为同一通道，旋转后只把 $t$ 换作 $-t$，即仍用 $ds/s^2$ 于 $s\ge1$。这是因为 $x$ 反射把右楔换为其对易代数，模算子取逆、模共轭不变。也可直接用正生成元的半侧模包含公式。被比较的两个态在右槽已分别使用
$$
    \operatorname{Ad}e^{i\epsilon\widetilde P_{g_i}},
         \qquad
    \int_1^\infty\operatorname{Ad}e^{i\epsilon\widetilde P_{g_i+s f_i}}
                                                    \frac{ds}{s^2}.
$$
右槽测试取 [信号 (1)](signal.md#一步的下界)的自伴 $X$ 平移 $y_i$。左槽希望使用
$$
          B_{ji}^{\,0}=T_y(y_i) Z_{t_j} Y Z_{-t_j} T_y(-y_i)
                                      \in\mathcal M'.
$$
将真空配对中的 $A_{j-1}Z_{t_j}$ 及横移撤去，就得到 (3) 的平移。移回中心后的 $g_i$ 在 $[-w,w]$ 等于零，且全局至多一。因此两个期望之差至少 $c\epsilon^d$。这里左槽的非局域算子只作目标，下一节给出实际的局域读数。

## 左侧的同一张方窗

记 $M=C\sqrt{\log(1/\epsilon)}$，取足够大的常数使 $\|X\|,\|Y\|\le M$。先固定 $n$，将 $n$ 个 $Z_{t_j}YZ_{-t_j}$ 分别按有界内区穷竭用局部自伴算子 $B_j$ 强逼近，范数至多 $M$，使在真空上的误差至多 $c\epsilon^d/(4M)$。它们可以放在同一个轴向左方窗的局域区，边长记为 $L_n$。不要求 $L_n$ 随 $n$ 的任何上界。令 $B_{ji}=T_y(y_i)B_jT_y(-y_i)$。把全部局域窗放入一张边长至多 $L_n+5kw$ 的左方窗，取其内区生成 $\mathcal B$。它与物理初始右楔有固定正距，故[线性信息上界 (2)](loss.md#一边截成有限方窗)给
$$
                I(\mathcal M_0:\mathcal B)
                        \le C'(1+L_n+5kw).                           \tag{5}
$$

因每个右侧试验是范数至多 $M$ 的自伴元，替换左槽读数使两个期望之差最多改变 $c\epsilon^d/2$。于是用右槽横移的 $X$ 和左槽 $B_{ji}$ 的乘积 $T$ 取二值效果 $(1+T/M^2)/2$，两态概率之差至少 $c\epsilon^d/(4M^2)$。二值 Pinsker 不等式及恢复界给
$$
                     L_{ji}\ge c'\epsilon^{2d}/M^4 .                \tag{6}
$$
所有左读数可互不相容，每次只检验当次降量。既不需要将 $k$ 个逼近误差相加，也不必估计不同角向群参数下的算子是否在远处对易。

由 (4)–(6) 同除 $k$，先送 $k\to\infty$，
$$
                \frac{n^{1-2d}}{(\log n)^2}\le C'' n^d .
$$
再送 $n\to\infty$。这与 $3d<1$ 矛盾，得全阶磁共形。用到的严格维数范围来自[全列磁指数](../normalization.md)。本证明没有以分裂后的高频角谱为离散谱，也没有在第二张光面上另设新的假设。
