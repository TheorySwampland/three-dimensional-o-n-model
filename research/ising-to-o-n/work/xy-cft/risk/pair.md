# 两张真角表之间的条件二点检验

三维最近邻自由 XY，沿用[真角揭露](walk.md)及[整表移植](../exit/endpoint.md)的前提。这里取已有资料 $U=S_{a,t}$ 为稀疏真角。两道格层中间留出正比例空隙，只用同一份真实格点样本。结论有一个有号的等价检验，另有一个逐对平方的充分检验。后者移植[两份创新的停时](../pressure/covariance.md)，用圆密度取代高斯条件均值。以下为研究推导，待复核。

## 两张表

先将两张分隔格层放在观测壳 $H$ 的两侧缓冲区，半径取整前满足 $r<r_X<u<v<r_Y<R$。也可取两张层都在 $H$ 内作充分检验。去掉 $U$ 已读点，按任意预定顺序写成
$$
             X=(\theta_{a_i})_{1\le i\le m},\qquad
             Y=(\theta_{b_j})_{1\le j\le n}.
$$
临时用 $X_i,Y_j$ 表真角，$s(x)=(\cos x,\sin x)$。给定前段
$\mathcal F_{ij}=\sigma(U,X_{<i},Y_{<j})$，令
$$
   r_{ij}(x,y)=p(X_i=x,Y_j=y\mid\mathcal F_{ij}),\qquad
   p_{ij}(x),q_{ij}(y)\text{ 为各自边缘},\qquad
   K_{ij}=r_{ij}-p_{ij}q_{ij}.
$$
$p_{i,n+1}$ 是已知整张 $Y$ 后对 $X_i$ 的预测，$q_{m+1,j}$ 同理。所有密度相对归一 Haar 概率。单点和双点密度均有统一严格正下界与有限上界，因固定邻域后的局部场模至多 $6\beta$。下文各种常数可只依赖 $\beta$。

记 $d(X,Y\mid U)$ 为平均条件总变差。外端 $B$ 取 $Q_R$ 以外的真格记录。给定 $U$ 后有链 $A-X-Y-B$，故
$$
                      d(A,B\mid U)\le d(X,Y\mid U).                 \tag{1}
$$
这里以及下文均可将 $U$ 中已读的格层点补回，因为给定 $U$ 后它们已是常量。对两张层在两侧缓冲区的情形，(S) 等价于对所有半径组有
$$
          \lim_{t\to\infty}\limsup_{a\downarrow0}d(X,Y\mid U)=0 .
                                                                   \tag{2}
$$
充分方向用 (1) 与[整表移植](../exit/collision.md#对确定稀疏真角的检验)。必要方向取真内端 $A'$ 包含 $X$ 并与 $H$ 留出正距，给定 $H$ 后 $A'$ 与 $Y$ 独立。故 $d(X,Y\mid U)$ 至多为给定 $H$ 与给定 $U$ 时预测 $A'$ 的总变差均值。由[单端等价](../pressure/sparse.md)及[整表移植](../exit/endpoint.md)即得 (2)。两张层取在 $H$ 内时只用充分方向，两层间仍留正比例空隙。

## 两个局部响应

给定 $\mathcal F_{ij}$ 再把 $X_i,Y_j$ 分别固定为 $x,y$。取原格单点自旋的条件协方差矩阵，写
$$
   R_{ij}(x,y)=\beta^2\sum_{c\sim a_i,\ d\sim b_j}
      s'(x)^{\mathsf T}
       \operatorname{Cov}(s_c,s_d\mid\mathcal F_{ij},X_i=x,Y_j=y)
                       s'(y).
$$
已读点在和中贡献为零。因两点不相邻，对这两个角的邻边作用微分得到
$$
               R_{ij}=\partial_x\partial_y\log r_{ij}.              \tag{3}
$$
角导数合法性与[邻点估计 (4)](walk.md#关键的邻点估计)一样，只改变有限个局部因子。由真实读到的 $Y_j$ 定义
$$
       T_{ij}(x)=\int\frac{r_{ij}(x,y)}{p_{ij}(x)}
                       \left(\int_y^{Y_j} R_{ij}(x,z)\,dz\right)
                                            \frac{dy}{2\pi}.
$$
内积分为普通弧上积分，(3) 保证与弧的选取无关。对周期函数定义
$$
  \|f\|_{-1}^2=\sum_{k\ne0}\frac{|\widehat f(k)|^2}{k^2},\qquad
  \|h\|_{-1,-1}^2=\sum_{k,l\ne0}
                          \frac{|\widehat h(k,l)|^2}{k^2 l^2}.
$$
置
$$
          V=\sum_i\left\|\sum_j T_{ij}\right\|_{-1}^2,
            \qquad W=\sum_{i,j}\|R_{ij}\|_{-1,-1}^2 .
$$

**结论。** 存在 $c,C,\delta_0>0$ 使对任一这样的原格两表有
$$
  \boxed{\begin{aligned}
     c\,\mathbb E[1\wedge V]&\le d(X,Y\mid U)
                              \le C\sqrt{\mathbb E[1\wedge V]},\\
        \mathbb E[1\wedge V]&\le \Pr(W>\delta)+C\delta,
                                   \qquad 0<\delta\le\delta_0 .
       \end{aligned}}                                               \tag{4}
$$
所以 (2) 可等价改成 $V$ 在概率中趋零。$W$ 在概率中趋零则充分，不要求期望小。也可将 $W$ 放大为全部 $O(L^4)$ 对邻域条件协方差的 Hilbert–Schmidt 范数平方，按两枚给定角均匀积分再相加。$V$ 含有同一行内的抵消，未将 $W$ 的趋零断言为必要条件。

## 有号的逐行等式

由 (3) 及预测密度比，
$$
   T_{ij}(x)=\partial_x\log r_{ij}(x,Y_j)-\partial_x\log p_{ij}(x)
             =\partial_x\log\frac{p_{i,j+1}(x)}{p_{ij}(x)} .
$$
相加得到 $\sum_jT_{ij}=\partial_x\log(p_{i,n+1}/p_{i1})$。因此
$$
   \left\|\sum_j T_{ij}\right\|_{-1}^2
       \asymp \|p_{i,n+1}-p_{i1}\|_2^2
       \asymp D(p_{i,n+1}\Vert p_{i1}).                              \tag{5}
$$
第一项是两密度对数比的 Haar 方差。上界由对数在已知紧正区间上 Lipschitz。反向将对数比换成其均值并取指数，平方误差只增常数倍，所得常数乘子由两密度积分同为一而与一相差至多误差的平方根乘常数。第二个比较由 $x\log x-x+1\asymp(x-1)^2$。在给定 $U,Y$ 后逐个揭露 $X_i$，与只用 $U$ 生成整张 $X$ 作比较。似然比增量 $p_{i,n+1}(X_i)/p_{i1}(X_i)$ 一致有界且远离零。用[有界跳跃的两次停时](letter.md#跳跃的截断)和 (5) 得 (4) 第一行。

同理
$$
                     \|R_{ij}\|_{-1,-1}^2\asymp \|K_{ij}\|_2^2 .       \tag{6}
$$
由 (3)，左侧为 $\log r$ 在删去两个单变量项和常数项后剩余的平方范数，暂略下标。此投影杀掉 $\log p+\log q$，故左侧至多为 $C\|r-pq\|_2^2$。反向用单变量项与常数项之和近似 $\log r$，取指数所得为有界且远离零的乘积函数。将其归一及换成 $p,q$ 的乘积时，二范数误差只增常数倍，因为取边缘为二范数压缩。

## 两个单向揭露过程

给出全部 $X$，从左到右揭露 $Y$，用事件域 $\mathcal F_{m+1,j}$。作为 $L^2$ 值随机变量，
$$
         p_{i,j+1}-p_{ij}=\frac{K_{ij}(\cdot,Y_j)}{q_{ij}(Y_j)} .
$$
这里实际 $Y_j$ 的条件密度为 $q_{m+1,j}$，故右边条件均值 $b_{ij}$ 及去均值后的鞅差 $M_{ij}$ 满足
$$
 \begin{aligned}
     \|b_{ij}\|_2&\le C\|K_{ij}\|_2\,\|q_{m+1,j}-q_{ij}\|_2,\\
     \mathbb E[\|M_{ij}\|_2^2\mid\mathcal F_{m+1,j}]
                      &\le C\|K_{ij}\|_2^2 .
 \end{aligned}
$$
第一式用 $\int K_{ij}(x,y)\,dy=0$。给出全部 $Y$ 之后揭露 $X$，得到交换角色的估计。令
$$
 d_1^2=\sum_i\max_j\|p_{i,n+1}-p_{ij}\|_2^2,\qquad
 d_2^2=\sum_j\max_i\|q_{m+1,j}-q_{ij}\|_2^2 .
$$
相应的两组反向鞅差和的同类范数记为 $n_1,n_2$，即 $n_1^2=\sum_i\max_j\|\sum_{l\ge j}M_{il}\|_2^2$，$n_2$ 类似。用 Cauchy 及 (6) 逐路径得到
$$
            d_1\le n_1+C\sqrt W d_2,\qquad
            d_2\le n_2+C\sqrt W d_1.
$$
在 $W\le\delta_0$ 上可吸收末项，$d_1^2\le C(n_1^2+n_2^2)$。

对第一组，在读到某一列以前，若纳入该列的全部 $\|R_{ij}\|_{-1,-1}^2$ 后累计会超过 $\delta$，就从该列起不再计入。这是合法的一参停法，因为全部 $X$ 已给。停止后的正向鞅由等距及 (6) 得终点平方和期望至多 $C\delta$。在 $W\le\delta$ 上，反向差至多为停止后正向鞅最大范数的两倍，由 Doob 二阶不等式有
$$
                  \mathbb E[\mathbf1_{W\le\delta} n_1^2]\le C\delta .
$$
第二组在给出全部 $Y$ 后按行同样停止。由 (5) 中 $V\le C d_1^2$ 得 (4) 第二行。全程只在一次已给完整一张表后用通常的一参鞅。未证明临界 XY 中 (2) 或 $W$ 的所需估计。
