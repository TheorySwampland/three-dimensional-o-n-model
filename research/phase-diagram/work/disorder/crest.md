# 在轴向纪录上使用三条路的比较

研究推导，待复核。三维最近邻铁磁单位球面，$N\ge3$，$\beta\in\mathcal D_N$。沿用[长管估计](tube.md)的 $G,g(r)=G(r e_1),X_R$。令
$$
                 p=\frac{11+\sqrt{23}}8=1.97447\ldots .
$$
则
$$
      \boxed{\qquad
          \limsup_{R\to\infty} R^p g(R)>0,\qquad
          \limsup_{R\to\infty} R^{p-3} X_R>0 .
                   \qquad}                                        \tag{1}
$$
这里把[任意分量的长管论证](tube.md)同[三个未来零向量](../anisotropy/null.md)结合。仍未达到 $N=3,4$ 在[齐次场上](stiff.md)的指数。另一方向的[全尺度盒和](overlap.md)不用挑纪录。

## 选择局部上界

若 (1) 第一项不成立，则 $l(r)=r^p g(r)\to0$。取 $\eta=1/4$，有无界的整数列 $R$ 使
$$
          l(r)\le l(R)\max\{1,(R/r)^\eta\}\qquad(r\ge1).           \tag{2}
$$
事实上对任意 $A\to\infty$，最大化 $l(r)\min(1,(r/A)^\eta)$，最大点 $R$ 存在。由[切面下界](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)，$l(A)\ge c A^{p-2}$，$\eta>2-p$，故最大点必趋无穷。在该点将 $r$ 和 $R$ 的两份乘子相除即给 (2)。

以下取这样的 $R$，用 $\ell=l(R)$。除了 $G(x)\le C(1+|x|_\infty)^{-p}$，还有局部的
$$
       G(x)\le C\ell(1+|x|_\infty)^{-p}
                    \max\{1,(R/(1+|x|_\infty))^\eta\}.
$$
原点也成立，因 $\ell\ge c R^{p-2}$。取
$$
      S=C_0\ell R^{3-p},\qquad
      M=R^{-15/16},\qquad t=M/S,\qquad
      \delta=S M^{6/5},\qquad n=\lceil R^{2p-3}\rceil .
$$
在[管场](tube.md#反设与长管场) $A=B_R\times\{0,\ldots,L\}$ 上仍有
$$
  k_i=\sum_{j\in A}G(i-j)/N\le S,\qquad
                    \sum_i k_i^{16/5}\le C |A| S^{16/5}.
$$
确实在三维半径 $R$ 内多用 $p+\eta<3$ 求和，外面与原来完全相同，只多出 $\ell$。固定横向坐标再沿时间卷积时，两维半径 $2R$ 内的时间核行和仍至多 $S$，外面至多 $C\ell R^2|i'|_\infty^{1-p}$。因此[探针估计](probe.md)和[管场式 (2)](tube.md#反设与长管场)全部适用。

## 转角代价的下界

这里把长管的窗换成 $\phi(x')=(1-8|x'|_\infty/R)_+$ 后，仍可选小正方形中 $i'$ 及位移 $x$ 满足
$$
      i',\, i'+x'\in B_R,\quad
      |\phi(i')-\phi(i'+x')|\ge1/2,\quad G(x)\ge c\ell R^{-p}.
$$
更具体地，取小常数 $\epsilon>0$。当 $|x-R e_1|_\infty\le\epsilon R$ 时，反射局部差分给
$$
          |G(x)-g(R)|
                \le C\epsilon g(\lfloor c R\rfloor)
                \le C'\epsilon\ell R^{-p}.
$$
第一步见[轴向局部平均的平移估计](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)，第二步用 (2)。令 $\epsilon$ 充分小后，取 $|i'|_\infty\le\epsilon R/10$，并把 $x$ 限在上述小盒内 $R-\epsilon R\le x_1\le R-\epsilon R/2$。此时全部条件均满足，每个 $i$ 可用至少 $c R^3$ 个位移。

在[长管式 (4)](tube.md#窗口的选法)中用这些点对。每个 $i$ 的下界误差在零层均摊后为
$$
             C R^3 M^2\delta=C S .
$$
为了保证小于主项，须在上述 $M$ 定义中再乘一个充分小的固定常数 $\kappa>0$。此时误差变为 $C\kappa^{16/5}S$，而主项至少 $c S$，其中 $c$ 不依赖 $\kappa$。故固定这样一个 $\kappa$，同时把 $t,\delta$ 依定义更新，得到
$$
               \mathcal W\ge c t^2 R^2 S .
$$

## 近处不再切边

沿用[长管的转动与时间截断 (6)](tube.md#转动与时间截断)，远时差仍按该文 (7) 估计。近处直接用[三条路](../anisotropy/null.md)和[三分量的两块比较](stiff.md#正场下的两类路径)，得
$$
 \sum_{|a|\le n}|c_{ZY}(a)-c_{XY}(a)|
      \le C M^2 R^{-2}
            \sum_i^* \sum_{j\in A_\infty,\ |j_3|\le n} T_{ij}.
$$
确实所有梯度边端仍在管内，绝对值展开后外层梯度均至多 $C/R$。右边先在有限长管使用。对正场的 $T$ 取[探针总误差](probe.md#总误差)中
$$
             T_{ij}\le C(K_{ij}+e_i^2+D_{ij}).
$$
零场一项每行至多 $C n R^{2-p}$，这里直接用全局幂上界在二维求和。第二项每个 $i$ 重数至多 $C n R^2$，又 $\sum_{i\in A} e_i^2\le C |A|M^2\delta$。第三项在两端上的和至多 $C |A| S\delta$，由该文 (5)。对这些界取沿时间平均极限，得到
$$
  \frac{R^2}{S}\le C\left[
       1+n R^{2-p}+n R^2 M^2\delta+S\delta+
                         M^{-2} n^{3-2p}\right].                    \tag{3}
$$
左边是常数乘 $R^{p-1}/\ell$。右边 $nR^{2-p}$ 的幂为 $p-1$，$n R^2M^2\delta$ 同阶或更小，因 $M^{16/5}=\kappa^{16/5}R^{-3}$。$S\delta$ 的幂至多 $2(3-p)-9/8<p-1$。最后
$$
                     15/8-(2p-3)^2=p-1.
$$
所以 (3) 与 $\ell\to0$ 矛盾。再用 $R^3g(R)\le C X_R$ 即得 (1) 的第二项。
