# 幂小的易轴和场下仍可使用生成树

研究推导，待复核。三维最近邻 $N=3,4$，$m_*(\beta)=0$。先按原温度、原零场平移不变态 $\pi$ 抽取一张平面长度表 $r$。令 $L=\log(eR)$，在 $Q_{2R}$ 上作自由圆周图 $H$，其指数为
$$
          \beta\sum_{ij} r_i r_j\cos(\theta_i-\theta_j)
            +\sum_i (u X_i^2+h X_i),\qquad X_i=r_i\cos\theta_i .
$$
给定 $\kappa>0$ 固定，允许 $0\le u,h\le R^{-\kappa}$。写
$$
             K_H(i,j)=\langle\cos\theta_i\cos\theta_j\rangle_H,\quad
             G_H(i,j)=\langle\cos(\theta_i-\theta_j)\rangle_H .
$$
都有 $0\le K_H\le G_H\le1$，由给定绝对余弦后的两套铁磁符号图即得。

## 多对二点

对连接位置集 $T$ 的任意 $m$ 对 $E$，按[生成树](../tree/charge.md)定义 $w(T)$。每个二的幂 $k$ 均有
$$
       \boxed{\quad
        \pi\left[\left(\prod_{ij\in E}G_H(i,j)\right)^{k^2}\right]
               \le (Ckm)^{Ckm}\exp[-c_\kappa k w(T)] .
              \quad}                                                \tag{1}
$$
因此给定 $A>0$，除概率 $e^{-A L}$，对全部长度至多 $L$ 的序列 $v_0,\ldots,v_j$ 都有
$$
       \prod_{i<j}K_H(v_i,v_{i+1})
         \le\exp[C L+C j\log(ej)-c w(\{v_i\})] .                    \tag{2}
$$
这里 $c>0$ 可以依赖 $\kappa$，但不随 $R$ 改变。(2) 由同一[树的计数](../tree/charge.md#同时限制一批序列)取得。证明的要点是即使 $\kappa$ 很小仍能在所有尺度同时收取树长的一个固定比例。

## 给真实球面同样小的扰动

在大偶周期上，先把原球面也加上 $u X_i^2+h X_i$。其半径平方律支配原周期的无势零场表。因给定半径时，配分对这两个参数的对数导数都是随半径递增的读数，且原表满足格条件。增图及角 Ginibre 后，欲估上界的乘积可按该真实模型 $\mu$ 的全周期角图计算。

写 $Z_i=X_i+\mathrm iY_i$，$Y$ 为平面内另一轴。对该真实模型，在周期趋于无穷的任意聚点上，有
$$
   \begin{aligned}
      0\le\mu Z_i,\ \mu(Z_i Z_j)&\le C R^{-\nu},\\
      0\le\mu(Z_i\bar Z_j)&\le C\big((1+|i-j|_\infty)^{-1}+R^{-\nu}\big)
   \end{aligned}                                                     \tag{3}
$$
其中 $\nu=\nu(\kappa)>0$。第一行也控制共轭量。具体固定 $R$ 后，对聚点切一边长 $n\gg R$ 的盒，其全自旋边缘相对 $\pi$ 的熵至多 $C n^3(u+h+1/n)$，只用局部作用和去穿边代价。由[整盒输运 (2)](../sampling/sparse.md#结论)，有耦合使平均不等率至多 $C(u+h+1/n)^c$，$c>0$。对同一位移的两个位置一起平移取平均，再送 $n$ 到无穷，得任意一、二点读数与 $\pi$ 的差至多 $C R^{-c\kappa}$。对 $\pi$ 用转动不变性及点值红外界即得 (3)。没有对 $\mu$ 假设无磁化。

## 容许同号收缩

按[奇分量选边](../tree/charge.md#选哪些点对上荷)选择 $E'$，距离权改成
$$
             d(i,j)=\min\{\log(1+|i-j|_\infty),\nu\log R\}.
$$
在 $Q_{2R}$ 内，这个截断代价仍至少是未截断值的固定正倍。动用[角度整倍下界](../anisotropy/clock.md#角度的整数线性形式)和 Ginibre。各个方向分派的 $k$ 倍整数角荷矩仍非负且随半径递增，因为新增场和易轴只使用非负系数的余弦项。逐处乘回实际长度仍只付 $C^{Ckm}$，于是归到 $\mu$ 的多点矩。可先固定 $R$ 和全部标签，在周期上比较，再沿所选聚点取极限。

记正负位置表为 $p_i,q_j$，各有 $n=k|E'|$ 枚，空表直接处理。按最短匹配对偶取
$$
        a_i+b_j\le d(p_i,q_j),\qquad
                \sum_i(a_i+b_i)\ge c_\kappa k w(T) .
$$
将 $a_i,b_j$ 向相反方向平移使两组最大值相等，则全部至多 $\nu\log R/2$。令
$$
      W=\sum_i e^{a_i}Z_{p_i}+\sum_j e^{b_j}\bar Z_{q_j}.
$$
由 (3)，$\mu W\le C n,\ \mu W^2\le C n^2$，正负权乘积用于异号项，各自的最大值用于同号项。由[实锥的系数界 (4)](../anisotropy/clock.md#有效的荷矩母函数)，$\mu W^{2n}\le(C n)^{C n}$。读数非负，留下全部标签各一次，得到 (1)。此处容许同号收缩的代价是把 $w$ 的系数减小，不会产生按位置数另付的 $R$ 的幂。
