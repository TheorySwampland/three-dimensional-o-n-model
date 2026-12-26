# 任意邻层片上的最大条件方差至多为点数的三分之一次幂乘对数

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY，$\beta_\chi$。假定[标准柱曲率](../../os/vector/twist.md)一致有界。以 $X$ 表完整零层真角，$Y$ 表时间一真层。对任意预定的 $m\ge1$ 个位置 $I$，两色合起来取
$$
               \Lambda_I=\|\operatorname{Cov}(Y_I\mid X)\|_{\rm op}.
$$
则
$$
      \boxed{\qquad \Pr\{\Lambda_I>A m^{1/3} u\}
                         \le C m \log(2m)\,e^{-c u},
                              \qquad u\ge1 .\qquad}                 \tag{1}
$$
对完整[高斯接缝](../locality/gaussian.md) $X=\sqrt{\beta_\chi}(Y+Y')+N$ 和正侧相邻真层 $Y$ 也成立。在两种情形中，用一个 $O(\log(2m))$ 的对数因子即可给任意固定矩。另一版本是给任意 $\delta>0$，右边取 $C_\delta e^{-c_\delta u}$、左边阈值取 $A_\delta m^{1/3+\delta}u$。这里将[不预设曲率的估计](../separated/maximum.md)中的普通磁二点换成**同时转回各条开路**的平方和。只处理紧邻的真层，位置不必填满任何方块。

## 同时进行的平方和

给定 $X$ 后，在正半图取[指定的标号开路](../separated/finite.md#结论)。有序表 $\mathbf i,\mathbf j$ 分别为 $n$ 枚首端和 $n$ 枚末端，允许相同位置，记 $K_{\mathbf i,\mathbf j}(X)$ 为单色归一的逐对相连权。对任意固定 $\mathbf i$ 及 $r_l\ge1$，
$$
       \boxed{\quad
       \sum_{\mathbf j:\ 1+|i_l-j_l|_\infty\ge r_l\ (1\le l\le n)}
               E[K_{\mathbf i,\mathbf j}(X)^2]
                   \le \prod_{l=1}^n C r_l^{-1-\epsilon}.
       \quad}                                                     \tag{2}
$$
在有限柱或有限图中先计算。真面用[过点镜面换到键面](return.md#过点镜面换到键面)，高斯面用[两半图的平方公式](cross.md#跨边的实坐标展开)。右端均可放大为正侧指定开路表的键面反射范数平方，前一种情况至多另付 (5) 的一个趋一因子。用[相邻端点接通](return.md#键面处的反射范数)，在 $j_l$ 处添加唯一一条穿缝边副本，把第 $l$ 条和它的镜像接成从 $i_l$ 到其镜点的桥。$n$ 条桥记着各自标签。端点表 $\mathbf j$ 不同则穿越记录不同，故对其求和可直接用[任意弱图中的短桥 (3)](return.md#任意弱图中的短桥)，再乘 $\beta_\chi^{-n}$。即得 (2)。取 $r_l=1$ 时该因子仍是同一个常数量级。

在全格中，(2) 也可将条件开迹定义为有限开迹的正和。真面用[给定整面后的局部改动](fold.md#无限整面的读法)，高斯面用[两半空间分隔](../locality/gaussian.md)，在相同的两份有限路径记录上取条件平均的乘积，再按真实 $X$ 平均。右边是有限改动在真图中的期望。高斯耦合的有限改动有一致的二阶矩，因其均值有界，故可用有限盒极限传递。最后扩充开迹表及 $j_l$ 的取值范围。

## 自适应单位向量

取有限位置集 $I$ 上的单位向量紧集 $\mathcal V$，$D=\sqrt{|I|}$。每点有两个实分量。按 $r\le1+|i-j|_\infty<2r$ 分二进档 $\mathcal D_r$，令
$$
        b_r^2=\sup_{v\in\mathcal V}
                      \sum_{(i,j)\in\mathcal D_r}|v_i|^2|v_j|^2,
           \qquad W=C D\sum_r b_r r^{-(1+\epsilon)/2}.
$$
置 $M_X(v)=E[e^{v\cdot Y_I}\mid X]$。用[两组相反平移](../separated/finite.md#结论)，按[自适应单位向量](../separated/maximum.md#自适应的线性读数)的逐档 Cauchy，
$$
       \left\|\sup_{v\in\mathcal V}
             \sqrt{M_X(tv)M_X(-tv)}\right\|_2\le e^{t^2W/2}.       \tag{3}
$$
具体地，每次指定 $n$ 对标签及各自距离档 $r_l$ 后，先对全部 $2n$ 个位置同时作 Cauchy。系数侧至多为 $\prod_l b_{r_l}$，路径侧的二阶范数由 (2) 至多为 $\prod_l CD r_l^{-(1+\epsilon)/2}$。求和得到 $W^n$，配对数 $(2n-1)!!$ 再给 (3)。可以在有限柱先做，真面的换面因子只付一次。取极限用有限表条件均值的镜像平方，因 $Y$ 在正侧，给定 $X$ 后另一侧独立同分布，故对真面和高斯面均可用[有限表逼近](fold.md#无限整面的读法)传递。再用紧集的有限子集逼近。

对 $Y_I$ 给定 $X$ 后取独立同律副本，按双曲余弦作用于平方根后的凸性，
$$
            M_X(tv)M_X(-tv)\ge
               \cosh(t\sqrt{2v^\mathsf T\Gamma_I v}),
                    \qquad\Gamma_I=\operatorname{Cov}(Y_I\mid X).
$$
用 (3)，取 $t=\sqrt{2L}/(2W)$ 得
$$
              \Pr\{\sup_{\mathcal V}v^\mathsf T\Gamma_I v>L\}
                              \le2 e^{-L/(2W)} .                  \tag{4}
$$

## 最小例外方块

取同一族嵌套二进平面方格。考虑 $I$ 及它与每个边长至多 $\sqrt m$ 的二进方格的非空交集，共至多 $C m\log(2m)$ 个集合。称其中的 $J$ 例外，若
$$
                     \Lambda_J>A u |J|^{1/3}.
$$
若 $I$ 例外，则有点数最少的例外 $J$。在 $J$ 内取单位最大特征向量 $v$，$D=\sqrt{|J|}$。对每个边长 $r\le D/4$ 的方格，与 $J$ 的交集 $B$ 若非空则属于前述表且点数较少。由 $\Gamma_J\succeq \Lambda_J vv^\mathsf T$，
$$
          \sum_{i\in B}|v_i|^2\le \Lambda_B/\Lambda_J
                            \le (r/D)^{2/3}.
$$

取同时满足这些限制的全部单位向量为 $\mathcal V$。一片半径 $2r$ 的方片只碰常数个边长 $r$ 的方格，故 $b_r\le C\min(1,(r/D)^{1/3})$。于是
$$
           W\le C D^{2/3}
                    \sum_{r\ {\rm 二幂}} r^{1/3-(1+\epsilon)/2}
                        \le C' D^{2/3}.
$$
按 (4)，指定 $J$ 为这样一个最小例外的概率至多 $2e^{-cAu}$。对同一张方格表作一次并界即得 (1)。

## 预测的角梯度和报告梯度

设 $F$ 只读 $Y$ 正侧相距至少 $R\ge1$ 处的记录，$2<p\le\infty$。用 $v(Y)=E[F\mid Y]$，给定 $Y$ 后 $F$ 与 $X$ 条件独立。真面上按各点的角度、高斯面上按各点的报告实坐标求导，分别有
$$
           |\nabla_I E[F\mid X]|^2
                      \le C\Lambda_I\,\operatorname{Var}(v(Y)\mid X).
$$
真面使用[一步角微分](../smoothing/slit.md#一步条件波动)，高斯面因给定 $X$ 后左右独立，只保留正侧的 $\sqrt{\beta_\chi}\operatorname{Cov}(v(Y),Y_I\mid X)$。两种情况均有
$$
             E\operatorname{Var}(v(Y)\mid X)\le C R^{-1}\|F\|_2^2
$$
由真层正转移谱得到，高斯面还用[完整接缝的预测损失](../locality/gaussian.md#随切口参数的耗散)。在 (1) 中取足够大的 $u=C_p\log(2mR)$，尾部用 Hölder，即得
$$
   \boxed{\quad E|\nabla_I E[F\mid X]|^2
            \le C_p \frac{m^{1/3}\log(2mR)}{R}\,\|F\|_p^2 .\quad}   \tag{5}
$$
例如整片 $m=O(R^2)$ 时有 $R^{-1/3}\log(2R)$；对定宽长 $O(R)$ 的线缝，有 $R^{-2/3}\log(2R)$。后一情形给[重抽狭缝](../smoothing/slit.md#遮去狭缝)的充分条件为条件 Poincaré 常数 $o_{\Pr}(R^{2/3}/\log R)$。未由梯度本身推出一次重抽的损失。
