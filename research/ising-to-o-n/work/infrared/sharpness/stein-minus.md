# 两端角分布的负号方向不等式

固定 $d=N-1\ge2$，取 $x\in[-1,1]$，写 $a=1+x,\ b=1-x$。在本页用
$$
      d\mu(x)=p(x)\,dx=\mathrm{const}\cdot(ab)^{d/2-1}K(a)\,dx .
$$
假设 $K(a)=\sum_{j\ge0} k_j a^j$ 为整函数，$k_0>0$，$k_j\ge0$，非零系数从零阶起无间断，$(j+1)k_{j+1}/k_j$ 在有定义的范围内不增。假设 $K$ 非常数。由[任意两端图的角核](../../longitudinal-zero/terminal.md)，有限铁磁球面图相连两端的实际内积律满足这些条件，$K(a)$ 即其有效权在 $a-1$ 的值。

记
$$
   g=\mathbb E_\mu x,\qquad H=K'/K,\qquad
   \tau(x)=\frac1{p(x)}\int_x^1 (t-g)p(t)\,dt .
$$
$H$ 的自变量为 $a$。$\tau$ 是一维 Stein 核，在开区间为正，满足
$\mathbb E_\mu[(x-g)f]=\mathbb E_\mu[\tau f']$，由分部积分即得。

**结论。** 对每个实 $C^1$ 函数 $Y$，
$$
  \boxed{\quad
      \mathbb E_\mu b\left[\frac{d\tau}{H}(Y')^2+(g-x)Y^2\right]
                   \ge\frac1N(\mathbb E_\mu bY)^2 .
      \quad}                                                         \tag{1}
$$
配对的另一方向见[正号方向](stein-plus.md)。两式用于[多条二边路径](parallel-edge.md)的有符号四阶矩阵。

## 点态充分条件

先证下式可推出 (1)：
$$
             \frac{d\tau}b-\frac dN \tau H-a+2g\ge0.                  \tag{2}
$$
确实，置 $\theta=d/N$，将左边积分内的导数项配方为
$$
 \frac{d b\tau}{H}(Y')^2
 =\frac{d b\tau}{H}(Y'-H Y/N)^2+
                  2\theta b\tau Y Y'-\frac{d b\tau H}{N^2}Y^2 .
$$
对混合项分部积分，所得为 $\theta\mathbb E_\mu[(b(x-g)+\tau)Y^2]$。加回原势项，去掉平方后剩下
$$
                 \frac1N\mathbb E_\mu b
       \left[g-x+d\tau/b-(d/N)\tau H\right]Y^2 .
$$
括号由 (2) 至少为 $1-g=\mathbb E_\mu b$，用 Cauchy 不等式即证 (1)。

## 一个系数夹逼

只需证明 $K$ 为非恒定多项式时的 (2)。对整函数可先截断，再利用密度和均值的收敛在开区间逐点取极限。以下定义
$$
                 D(a)=\tau(x)K(a)/(ab).
$$
它是多项式，且各阶系数满足
$$
                 \frac{k_j}{d+j}\le D_j\le\frac{2k_j}{d+2j}.         \tag{3}
$$
以下给出证明。令 $m_j$ 为不带 $K$ 的归一化先验下 $a^j$ 的均值，则
$m_{j+1}/m_j=(2j+d)/(j+d)$。取离散概率 $p_j=k_j m_j/Z$，其中 $Z=\sum k_j m_j$。加单幂后的均值 $g_j=j/(d+j)$，故 $g=\sum p_jg_j$。记 $F_j=\sum_{i\le j}(g-g_i)p_i\ge0$。

从 $(\tau p)'=(g-x)p$ 得一阶方程
$$
          a b D'+d(1-a)D=(1+g-a)K .
$$
取
$$
             D_j=\frac{k_j}{d+j}+\frac{Z F_j}{(2j+d)m_j}             \tag{4}
$$
给出有限系数列。直接按次数比较，左边的 $j$ 次系数为
$(2j+d)D_j-(j+d-1)D_{j-1}=(1+g)k_j-k_{j-1}$，负下标视为零。该多项式给出的 $(ab)^{d/2}D$ 在两端为零，故满足原来的积分定义。由 $F_j\ge0$ 得 (3) 左边。

为证另一侧，取 $L$ 的概率为 $p_j$，$L_*$ 的概率为 $(1-g_j)p_j/(1-g)$。$L-1$ 随机小于等于 $L_*$。事实上在共同支撑上，两者的概率比正比于
$$
      \frac{p_{j+1}}{(1-g_j)p_j}
         =\frac{2j+d}{d(j+1)}
                         \frac{(j+1)k_{j+1}}{k_j}.
$$
两个因子都不增，且 $L-1$ 左侧可以多一个负一原子。两概率的差至多从正向负变一次，便得所述随机序。因此
$\sum_{i<j}(1-g_i)p_i\le(1-g)\sum_{i\le j}p_i$。这就是 $F_j\le(1-g_j)p_j$，由 (4) 即得 (3) 右边。

## 一个二项平均

将 (2) 左边乘以 $K^2/b$，用 $D$ 的一阶方程消去 $g$，恰得
$$
             S=(dD+2aD'-K)K-\theta aD K'.
$$
固定总次数 $k=i+j$。由 (3)，第 $k$ 次系数从下被下式控制：
$$
 \sum_{i+j=k} k_i k_j f(i),\qquad
 f(i)=\min\left\{\frac{i-\theta j}{d+i},\
                          1-\frac{2\theta j}{d+2i}\right\}.
$$
这是因为该项在 $D_i$ 上线性，故只需取两个端值的较小者。作为 $0\le i\le k$ 的函数，两个候选式均凹，故最小值也凹。

若 $\sum k_i k_j>0$，用这些权归一化后，$f$ 的期望不小于在 $\operatorname{Bin}(k,1/2)$ 下的期望。确实权对称，与二项概率的比正比于
$(i!k_i)(j!k_j)$，由假设关于 $|i-k/2|$ 不增。而 $[f(i)+f(k-i)]/2$ 也是这个距离的不增函数，故比较由同向单调性给出。

最后证明
$$
            \mathbb E f(I)\ge0,\qquad I\sim\operatorname{Bin}(k,1/2).
                                                                        \tag{5}
$$
$k=0,1$ 时直接为零。只取第一个候选式，记 $J=k-I$，其期望为
$$
      \mathbb E\left[\frac{J}{d+I+1}-\frac{\theta J}{d+I}\right]
          =\mathbb E\frac{I J}{N(d+I)(d+I+1)}
          \ge\frac{k(k-1)}{4N(d+k)(d+k+1)} .
$$
第一步将含 $I$ 的分子移位一格。第二个候选式更小只可能在 $\theta J>d+2I$，此时必有 $k>d$ 且 $I<k/3$。损失恰为
$$
          \frac{d(\theta J-d-2I)_+}{(d+I)(d+2I)}\le k/d .
$$
而 $\mathbb P(I<k/3)\le e^{-k/18}$，可用
$\mathbb E e^{s(k/2-I)}=\cosh(s/2)^k\le e^{ks^2/8}$ 取 $s=2/3$。当 $k\ge180$，有
$$
     e^{-k/18}<\frac1{30k}\le
                 \frac{(k-1)d}{4N(d+k)(d+k+1)}\qquad(2\le d<k) .
$$
第一式在 $180$ 处由 $e>5/2$ 即得，其后用 $k e^{-k/18}$ 递减。于是平均损失被前面的正项控制。

其余有限范围的 (5) 可以只用整数核对。以下 Python 标准库计算把平均乘上 $2^k N$ 和公分母，比较的是两个整数候选式的最小值。

```python
from math import comb, lcm
for k in range(2,180):
    M = lcm(*range(1,3*k+1))
    w = [comb(k,m) for m in range(k+1)]
    for d in range(2,k+1):
        S = 0
        for m in range(k+1):
            n = k-m
            L = ((d+1)*m-d*n)*(M//(d+m))
            R = (d+1)*M-2*d*n*(M//(d+2*m))
            S += w[m]*min(L,R)
        assert S > 0
```

这就逐项证明了 $S$ 的非负性，因而得到 (2) 和 (1)。
