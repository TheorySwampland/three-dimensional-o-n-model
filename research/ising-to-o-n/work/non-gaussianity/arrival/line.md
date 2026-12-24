# 先沿一行反射，再沿面对角分开所有镜像

**研究推导，待复核。** 取[同面局部读数](../positive/highpass.md#同面读数)，三维最近邻球面，固定有限 $N\ge2$，周期磁化率端点 $\beta_*$ 的平移不变态 $\mu$。将一行及它在空带另一侧的镜像同时放进面对角转移中，一行的每个位置和它自身的镜像也相隔一个空带。这样，一行中没有重复位置的所有单项式给定过去的预测可以一起估计。重复位置通过一维的指数上界处理。

## 逐行的条件估计

取偶数 $D$，$i=(u,v)\in\mathcal I=\{1,\ldots,n\}^2$，中心 $x_i=(0,Du,Dv)$。给定半径 $C_0D$ 的局部实读数 $F_i$，模至多一，可以逐点不同。取固定整数 $k\ge1$ 和正整数 $l\le d\le n$，置
$$
     H_i=\sum_j\omega_i(j)\,\tau_{D(j_1e_2+j_2e_3)}F_i,\qquad
     \sum_j|\omega_i(j)|\le C_0,\qquad
     \sum_j\omega_i(j)j^\alpha=0\quad (|\alpha|<k),
$$
其中 $j\in\mathbb Z^2$，$|j|_\infty\le C_0 l$，$\tau$ 为平移。设 $d\ge C_1 l$，$C_1$ 依赖 $C_0$ 足够大。取 $m=\lfloor d/8\rfloor$，第 $u$ 行给定的过去为
$$
     \mathcal P_u=\sigma(s_x:x_2\le D(u-m)).
$$
若 $J$ 是该行第二指标 $v$ 同余模 $d$ 的任意位置子集，则
$$
      \boxed{\quad
           \left\|\mathbb E_\mu\left[\prod_{i\in J} H_i
                             \ \middle|\ \mathcal P_u\right]\right\|_2
                \le \left[C_k(l/d)^k\right]^{|J|}.
           \quad}                                                   \tag{1}
$$
确实按[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)，左边平方是这批读数及关于 $x_2=D(u-m)$ 镜像的乘积期望。在 $x_2+x_3$ 方向，两批中心除以 $D$ 后的投影为
$$
                      u+v,\qquad u-2m+v .
$$
原位置互异，所以全部 $2|J|$ 个投影的最小间距至少 $d/8$。镜像只使平移的一个分量变号，消矩条件仍成立。按[沿一个方向同时消矩](../positive/highpass.md#对分离的插入同时消矩)，在每一处都可留下两段长度至少 $c D d$ 的空带，在正转移的夹心内对位移作 Taylor 展开，取小于 $k$ 的项，余下算子范数至多 $C_k(l/d)^k$。不同位置各用自己的空带，乘积的算子范数直接相乘。故得 (1)，并没有让单个算子的常数随 $|J|$ 增长。

## 一个共同例外集

以下 $C,c$ 可依赖 $k,C_0$。对每行每个同余类 $I_{u,a}=\{(u,v)\in\mathcal I:v\equiv a\bmod d\}$，置
$$
          Z_{u,a}=\sum_{J\subset I_{u,a}}
             \left|\mathbb E_\mu\left[\prod_{i\in J} H_i
                                      \ \middle|\ \mathcal P_u\right]\right|.
$$
包括空集。由 (1)，$\mathbb E Z_{u,a}\le \exp(C (n/d)(l/d)^k)$。给定 $r\ge1$，取
$$
         \mathcal G=\bigcap_{u,a}\{Z_{u,a}
                           \le \exp(r+C(n/d)(l/d)^k)\}.
$$
于是 $\mu(\mathcal G^c)\le nd e^{-r}$。对任意确定实数 $|w_i|\le1$ 和 $0<b\le1$ 都有
$$
 \boxed{\quad
    \mu\left(\mathcal G,\ \left|\sum_{\mathcal I} w_i H_i\right|
                    \ge n^2 b\right)
      \le 2d^2\exp\left(
       C(n/d)r+C(n/d)^2(l/d)^k-c(n/d)^2 b^2\right).
       \quad}                                                       \tag{2}
$$
该界中的集合 $\mathcal G$ 与 $w,b$ 无关。允许先给一份独立样本再据此指定 $w,b$。

为证 (2)，取 $0\le t\le c_0$，则逐点 $e^{t w_i H_i}\le e^{C t^2}(1+t w_i H_i)$，括号非负。将同一 $I_{u,a}$ 的括号全部展开，每个位置出现至多一次。因而
$$
      \mathbb E_\mu\left[\exp\left(t\sum_{I_{u,a}}w_i H_i\right)
                            \ \middle|\ \mathcal P_u\right]
                   \le e^{C(n/d)t^2} Z_{u,a}.
$$
对 $u$ 也取一个同余类。在这一串行上将 $\mathbf1_{\mathcal G}$ 放大为只取本串各行相应条件的指示乘积。每个指示在本行的 $\mathcal P_u$ 可测，前面各行的读数支撑也在这个过去中。故从最后一行开始逐次积分，至多付
$$
       \exp\left(C(n/d)r+C(n/d)^2\left((l/d)^k+t^2\right)\right).
$$
若总和达到 $n^2 b$，必有一份同余类之和达到 $(n/d)^2 b$。取 $t$ 为 $b$ 的足够小固定倍数，用指数 Markov，加上反号及全部 $d^2$ 种选择即得 (2)。

还可沿这串行取没有预先给出的系数，每行只要求该行开头在 $\mathcal P_u$ 可测、逐项模至多一。若让系数依赖本行尚未读到的其它点，则上述展开不能使用。
