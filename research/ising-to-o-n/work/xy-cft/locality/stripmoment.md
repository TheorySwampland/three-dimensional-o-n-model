# 分散行系数的二次读数高矩集中

**条件引理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，假设[标准柱曲率](../../os/vector/twist.md)一致有界。固定
$$
       0<\varepsilon\le1/4,\qquad
       G(x)=E s_0^1 s_x^1\le C(1+|x|)^{-1-\varepsilon},
                   \qquad \kappa=\varepsilon/200
$$
见[严格点值幂](../smoothing/scale.md)。坐标 $x,y\in\mathbb Z$ 位于同一平面内，可各用一层或相邻两层自旋的固定有界线性组合 $Z,Z'$。取系数 $a,b$ 满足
$$
   \|a\|_2,\|b\|_2\le C,\quad
   \sup_x\|b(x,\cdot)\|_2\le L^{-1/4},\quad
             \#(\operatorname{supp}a\cup\operatorname{supp}b)
                                          \le L^{C_0}.
$$
任意固定 $p\ge2$、任意整格位移 $h$，置
$$
    D=\sum_{x,y,z} b(x,y)a(x+h,z) Z_{x,y} Z'_{x+h,z}.
$$
则
$$
                 \boxed{\quad\|D-E D\|_p\le C_p L^{-\kappa}.\quad}   \tag{1}
$$
这里每个时间行内两因子的空间系数可以任意振荡、重叠或高度集中。关键是对第二个空间坐标的远对只做**无中心化**估计，对近对使用[多盒的各自反号比较](sign.md#许多小盒)。若 $h$ 很大，近对也可直接按远对处理。

## 相距较远的两点

只须做单层对单层、各一分量。取 $M=\lceil L^{1/100}\rceil$。满足 $|y-z|>M$ 或 $|h|>M$ 的项记为 $D_f$。把其系数取绝对值并对指标对称化得到非负元对称矩阵 $K$，按需要包含法向的两张层。由[磁矩 Wick 上界 (2)](../../os/cluster.md#分量不等式)，对任意偶数 $p$，
$$
            E|D_f|^p\le E|\mathcal G^\top K\mathcal G|^p ,
$$
其中 $\mathcal G$ 是同一位置集合上协方差 $G$ 的中心高斯向量，颜色标签可全部忘掉。由高斯正交对角化，
$$
       \|D_f\|_p\le C_p\left(
                   \operatorname{Tr}(K G)+
                         \sqrt{\operatorname{Tr}(K G K G)}\right).    \tag{2}
$$
确实，去掉迹后是独立的中心化标准高斯平方的加权和，展开偶次矩只留各下标至少出现两次的分拆，各项由特征值平方和的相应幂控制。

写 $w_x=\|b(x,\cdot)\|_2\|a(x+h,\cdot)\|_2$，则 $\sum w_x\le C$，$\max w_x\le C L^{-1/4}$。相距 $k$ 的两平行线间的二点行列和至多 $C(1+|k|)^{-\varepsilon}$。在远对条件下行列和至多 $C M^{-\varepsilon}$，故第一迹至多 $C M^{-\varepsilon}\sum w_x$。第二迹全取非负项，可放开远对限制。两份系数所用的行是 $x,x+h$ 与 $x',x'+h$。两个交叉收缩分别用线间的行列和；无论配法，两者中至少一份的行距不小于 $|x-x'|$。故第二迹至多
$$
       C\sum_{x,x'} w_x w_{x'}(1+|x-x'|)^{-\varepsilon}
                            \le C(L^{-1/4+1/10}+L^{-\varepsilon/10}).
$$
最后按行距 $L^{1/10}$ 分开。代回 (2) 得所需远对界。

## 相距较近的两点

设 $|h|\le M$。固定 $|l|\le M$，先取 $z=y+l$。对每个格点 $j=(x,y)$ 记实系数 $c_j=b(x,y)a(x+h,y+l)$，读数 $U_j= Z_{x,y} Z'_{x+h,y+l}$。有
$$
           \sum_j|c_j|\le C,\qquad \sum_j |c_j|^2\le C L^{-1/2}.
$$
以 $D_0=\lceil L^{1/8}\rceil$，按 $j$ 的两坐标模 $D_0$ 及 $|c_j|$ 的二进大小分组。略去 $|c_j|<L^{-C_0-3}$，总损失 $O(L^{-3})$，余下组数至多 $C D_0^2\log L$。

每个 $U_j$ 只用半径 $2M$ 的盒，且在本盒同时反号下不变。写 $\delta=(M/D_0)^{1+2\epsilon_0}$，其中 $\epsilon_0>0$ 为[独立反号比较 (3)](sign.md#许多小盒)中的常数。对一组有 $n$ 项且 $w/2\le|c_j|\le w$ 的读数，联合律由独立自由盒的乘积律乘 $\exp(C n\delta)$ 上盖，每个单项与该自由盒律的总变差至多 $C\delta$。故
$$
              \left\|\sum_{\rm 组} c_j(U_j-E U_j)\right\|_p
                         \le C_p w(\sqrt n+n\sqrt\delta).
$$
确实，改用自由盒均值只花 $C wn\delta$，在独立律下中心化和超过 $u w\sqrt n$ 的概率至多 $2e^{-c u^2}$，由有界变量的指数矩直接得到。乘回比较费用，从 $u\ge C\sqrt{n\delta}$ 起仍为高斯尾，积分即得。

各组用三角不等式，第一项由 Cauchy 至多 $C_pD_0\sqrt{\log L}\, L^{-1/4}$，第二项至多 $C_p\sqrt\delta$。再乘 $2M+1$，仍为 $O_p(L^{-\kappa})$，证明 (1)。
