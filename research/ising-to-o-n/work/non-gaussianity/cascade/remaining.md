# 任意多条桥同用一份终窗时的余图负矩

**研究推导，待复核。** 在任意有限零场铁磁球面图上，任选 $k$ 份不同起窗，终窗都取同一非负窗 $f$。读完指定桥，再对余图磁化取平均，仍有实轴 Lee–Yang 乘积。其单色方差至少为原窗方差的 $c/(k+1)$，与起窗位置或总桥质量无关。因此[半径负矩](radius.md)适用于这一混合律，给定实际路径时的余图方差也有负矩。这里 $N\ge2$ 为任意固定有限整数。

## 记号与结论

取[普通链的绝对时间](../traceaxis/active.md#普通链的绝对时间)中的有限图，初始半径可为正的任意确定值，零半径点先删去。下文的 $s_i$ 指带实际半径的自旋，$M=\sum_i f_i s_i$，$f_i\ge0$，归一化到 $\mathbb E(M^1)^2=1$。写 $z=s^1+\mathrm i s^2$。取 $k\ge1$ 及非负窗 $g_1,\ldots,g_k$，指定桥 $(g_j,f)$。按该页 (4) 的复腿单位取未归一测度 $\Pi_k$，假设总质量为正。将其归一化，以 $q$ 表扣去所有桥的停留时间后的平方半径。对 $q$ 重取零场物理自旋，在同一窗 $f$ 上得向量 $Y$，记
$$
    S(q)=\langle (Y^1)^2\rangle_q,\qquad
    d=1-\mathbb E (M^1)^4/3 .
$$
用 $\mathbb E_k$ 表归一桥律及余图的联合期望。则
$$
 \boxed{\begin{aligned}
          1\ge \mathbb E_k S(q)
                &\ge \max\{1-\sqrt{kd},\ c/(k+1)\},\\
     \mathbb E_k |Y|^{-\delta}+\mathbb E_k S(q)^{-\delta/2}
                &\lesssim_{N,\delta}(k+1)^{\delta/2},
                   \qquad 0<\delta<(N-1)/2 .
 \end{aligned}}                                                      \tag{1}
$$
两种桥的常用单位只差每条的固定因子，归一以后结果相同。

## 剩余磁窗仍有负根乘积

记
$$
       F_j(x)=\mathbb E\left[
               \prod_{\ell=1}^j z_{g_\ell}\,
                       e^{x z_f+\bar z_f}\right],
             \qquad 0\le j\le k .
$$
荷平衡和指定配对给
$$
              F_j(0)=\Pi_j(1),\qquad
              F_j(-t^2/4)/F_j(0)=\mathbb E_j e^{\mathrm i t Y^1} . \tag{2}
$$
$j=0$ 用原图。具体在展开 $x^l$ 项时，反端数为 $j+l$。每枚指定正端都须连到一枚反端，选出这些反端的 $(j+l)!/l!$ 种有序方式，抵消反端阶乘中的相应部分。每条指定桥后留真实余图，余下正、反端各 $l$ 枚，系数 $x^l/(l!)^2$。反端用同一窗使各方式完全一致。于是其余磁读数就是 $\langle e^{x z_f+\bar z_f}\rangle_q$。取 $x=-t^2/4$，再按荷平衡即等于 $\langle e^{\mathrm i t Y^1}\rangle_q$。所用的是余图与桥共同积分的特征函数。

取[荷源的多项式逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)。固定反号源 $f$，则正号源变量有非负系数的实稳定逼近，见[同号源的代换](../traceaxis/active.md#一访的矩阵)。对正号源逐一沿 $g_1,\ldots,g_j$ 求导，再将其置为 $x f$，得到逼近 $F_j$ 的多项式 $f_j$。全部 $F_j(0)>0$，因末项总质量为正且可按次序取前缀，故逼近充分好时各 $f_j(0)>0$。有
$$
               f_j(x)/f_j(0)=\prod_l(1+4 b_{j,l}x),
         \qquad b_{j,l}\ge0,\quad b_{j,l}\ge b_{j,l+1}.
$$
末尾补零。对相邻两组有
$$
                        b_{j,l}\ge b_{j+1,l}\ge b_{j,l+1}.          \tag{3}
$$
事实上在 $j$ 次导数以后把正源置为 $x f+u g_{j+1}$，以 $\Im x>0$ 固定，所有关于 $u$ 的根都在闭下半平面。因此 $\Im(f_{j+1}/f_j)\le0$，这是在 $u=0$ 取对数导数。实极点只能是一阶且留数为正，多项式部分只能是常数或斜率非正的一次式，后者由正半轴取正排除。消去公因子后在相邻极点间各有一根，在最靠零的极点右侧没有根，左端至多添一根。恢复公因子即得 (3)。

## 不能删掉过多的系数

先在逼近上写 $b_l=b_{0,l}$。由[实轴四阶系数](mode.md#单磁窗的四阶亏损)，
$$
               \sum_l b_l\longrightarrow\tfrac12,\qquad
               \sum_l b_l^2\longrightarrow d/4 .
$$
(3) 给 $\sum_l b_l\ge \sum_l b_{k,l}\ge\sum_{l>k}b_l$。故 (2) 上的单色方差至多一，至少为 $1-\sqrt{kd}$。对于 $k$ 大的情形还可不用 $d$，如下证明
$$
                  \liminf\sum_{l>k} b_l\gtrsim 1/k .                \tag{4}
$$

取子列使所有固定位置的 $b_l$ 有极限 $\lambda_l$。原窗的特征函数为
$$
         f(t)=e^{-a t^2}\prod_l(1-\lambda_l t^2),
                  \qquad a\ge0,\quad a+\sum_l\lambda_l=1/2 .
$$
这是因排序后的有限尾部平方和至多为该尾最大系数乘总和，按次数先取固定前项再送前项数趋于无穷，剩下一次和入指数。记 $\sigma=a+\sum_{l>k}\lambda_l$，正是 (4) 左侧相应的极限。$\sigma=0$ 会使特征函数为非恒定多项式，不可能。令 $p(t)$ 为前 $2k$ 个因子的乘积，$B^2=k/(2\sigma)$。对 $l>2k$ 有 $\lambda_l\le\sigma/k$，故在 $|t|\le B$，
$$
          |p(t)|\le e^{2\sigma t^2},
   \qquad Q(t)=p(t)(1-t^2/B^2)^k,\quad |Q(t)|\le1 .
$$
确实 $|f|\le1$，而余下各因子在此区间都不小于 $e^{-2\lambda_l t^2}$。现在 $\deg Q\le6k$，$|Q''(0)|=2(\sum_{l\le2k}\lambda_l+2\sigma)\ge1$。令 $q(z)=Q(B\sin z)$，为频率至多 $6k$ 的三角多项式，实轴上模至多一。分别乘 $e^{\pm6k\mathrm i z}$，按单位圆盘上的最大模原理得 $|q(z)|\le e^{6k|\Im z|}$。在半径 $1/k$ 的盘用 Cauchy，
$$
                    B^2\le |q''(0)|\lesssim k^2 .
$$
这就证明 (4)。例如原磁窗只读一个单位球面点，取 $k$ 条同点桥，则余下的方差比正比于 $1/(N+2k)$，所以固定 $N$ 时幂次不能提高。

## 负矩

(2) 给出的余图混合向量仍旋转不变。其归一特征函数有上面的实根逼近，故可以对 $\mathbb E_k S$ 的平方根定标后直接使用[半径负矩](radius.md#一个尺度纪录)，不要求这一混合律来自一张确定铁磁图。再用
$$
              S(q)^{-\delta/2}\le
                      N^{\delta/2}\langle |Y|^{-\delta}\rangle_q
$$
即为 (1)。同法还给 $\mathbb E_k |Y|^p\lesssim_{N,p}1$ 对每个固定正阶 $p$ 一致成立，因为混合律在单个实轴有方差至多一的 Lee–Yang 上界。
