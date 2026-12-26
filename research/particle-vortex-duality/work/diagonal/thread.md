# 贯穿磁通的指数压低与两个阈值

**研究推导，待复核。** 在[单位电荷的周期读数](winding.md)中，令
$$
     D_{N,n}(t)=-\log\frac{\mathbb P_t(K=u)}{\mathbb P_t(K=0)},
           \qquad u=(1,0,0).
$$
$N$ 固定，$\epsilon=d5^{-N}$，$g=e\sqrt\epsilon$，$n$ 为细格步边长。$t$ 是在[冻结中心](period.md)上增加的物理质量平方，裸质量平方为 $m_{\rm b}^2=d_{*,N}+(t-4\kappa)\epsilon^2$。用[重标记号](crossover.md#相邻的中心)，为区别于周期向量，把该处的层增量 $K$ 记为 $j$，$\lambda=5^{-j}$。置
$$
      t_{N,{\rm H}}=4\kappa(1-\lambda^2)+\Delta_{N,j}.
$$
环面取一列共同容许的全部充分大倍数，使参考的第 $N+j$ 层在这些边长上满足有限体积估计。后面在同一边长类比较所有 $t$。

## 结论

存在 $c>0$ 和可依赖层的 $C_N$，对每个 $t\le t_{N,{\rm H}}$，在上述充分大环面上有
$$
  \boxed{\qquad
     \mathbb P_t(K\ne0)\ \le\ \mathbb E_t |K|^2
                    \ \le\ C_N n^5 e^{-c\lambda n\epsilon}.
  \qquad}                                                          \tag{1}
$$
物理长度为 $n\epsilon$。可令 $c=m_{\rm ref}/(2d)$，$m_{\rm ref}>0$ 是所选参考有限体积局部估计以最粗步计的速率。因而
$$
              \liminf_n\frac{D_{N,n}(t)}{n\epsilon}\ge c\lambda .
$$
这仅给正的下指数率，不要求单位贯穿的代价除以长度有极限。

固定层定义
$$
  \begin{aligned}
      t_{{\rm line},N}
          &=\sup\{t:\liminf_n D_{N,n}(t)/n>0\},\\
      t_{{\rm spread},N}
          &=\inf\{t:\limsup_n n D_{N,n}(t)<\infty\}.
  \end{aligned}
$$
对固定 GG 参数及充分细层，
$$
  \boxed{\quad
      t_{N,{\rm H}}\le t_{{\rm line},N}\le t_{{\rm spread},N}
        \le 4\kappa+C_{\kappa,d,e}\,\frac{e^2}{\epsilon}g^{1/120}.
       \quad}                                                       \tag{2}
$$
两个阈值在**裸质量平方**中均为
$-2(8\kappa+1)G_* g^2+O(g^{2+1/120})$。它们与[局部二点正响应的阈值](../gauge/rate.md#结论)落在同一已证区间。尚未在给定层证明三个阈值相等，亦未把右端改进到有限重整化质量。

## 两个相距半圈的截面

先在参考模型的有限体积中心增大一个**固定**的正质量平方 $v$，严格在[稳定区间](stability.md#结论)内。格距 $\lambda\epsilon$，最细 $g$ 相同。该族有[两个局部有界读数的有限环面指数估计](local.md#结论)。令 $X_p=F_p/g$，$F=db+2\pi m$。对于相距至少 $n/2$ 格步的两枚平行面（以环面最大范数计），有
$$
            |\mathbb E X_p X_q|\le C_N n
                               \exp[-m_{\rm ref} n/(2\cdot5^{N+j})].
$$
为此取 $X_p,X_q$ 在 $[-A\sqrt n,A\sqrt n]$ 的奇截断。均值因反号对称为零，有界读数估计付 $A^2 n$。尾部用[单面次高斯界](../gauge/source.md#极限和全阶界)及 Cauchy–Schwarz，取 $A$ 足够大即可。这里没有把热力学极限中的反射谱隙当成有限环面估计。

现在选两个法向 $i$ 的平行截面，法向坐标相差 $n/2$。闭性在逐配置意义给
$$
      K_i^2=\left(\frac g{2\pi}\right)^2
                 \sum_{p\in\text{第一截面}}
                 \sum_{q\in\text{第二截面}} X_p X_q .
$$
任意两面都有所需分离，合计 $n^4$ 项，即得参考律的 (1)。对所有非零周期的概率同时求和也被这个二阶矩控制，因而参考律的零周期概率趋一。

## 传给冻结层及比较阈值

按[真实模长势的重标](crossover.md#相邻的中心)，原第 $N$ 层的冻结 $t=t_{N,{\rm H}}$ 正是参考第 $N+j$ 层的冻结中心。参考所用有限体积中心按[固定层极限](period.md#结论)趋于该中心，故再加固定正 $v$ 后，在本层全部充分大环面上它的裸质量严格更大。由[各周期相对配分的单调性](winding.md#有限格结论)，
$$
          \mathbb E_t|K|^2\le\sum_k |k|^2 z_k(t)
              \le \frac{\mathbb E_{\rm ref}|K|^2}
                            {\mathbb P_{\rm ref}(K=0)}
                  \quad(t\le t_{N,{\rm H}}).
$$
这给 (1)，也允许原层中心有随体积趋零的物理质量误差。特别该比较只需在参考端掌握那一个固定 $v$ 的局部有限体积常数。

$D_{N,n}(t)$ 非负且随 $t$ 不增。两条定义分别是向下和向上封闭的条件，彼此不相交，故 (2) 的前两步成立。由[高质量的周期界](twist.md#结论)，$m_{\rm b}^2\ge-2a_*g^2+2g^{2+1/120}$ 即在第二种范围内。以[中心反项的余项](counterterm.md#共同质量反项的线性发散系数)代入，$d_{*,N}=-2a_*g^2+O((N+1)g^4)$，得 (2) 末项。$t_{N,{\rm H}}$ 有有限的[校准极限](calibration.md)，便有两条裸质量首阶。

若某个固定 $t$ 只知 $\limsup_n n D_{N,n}(t)<\infty$，也已由[幂界 (2)](winding.md#有限格结论)得固定 $k$ 的 $z_k\to1$，以及三个方向的 $\mathbb E K_i^2\asymp_{N,t} n$ 和 $\mathbb P(K=0)\asymp_{N,t} n^{-3/2}$。确实分子、分母各由两份参数正比于 $1/n$ 的离散高斯和夹住。这一通量尺度不等价于先固定局部窗取热力学极限的读数。特别 (1) 与[小周期扇区的局部唯一性](winding.md#小周期扇区的局部律)相容。
