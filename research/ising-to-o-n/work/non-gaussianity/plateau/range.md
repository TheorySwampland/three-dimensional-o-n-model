# 全部真空圈的实际范围与格点时间

**研究推导，待复核。** 沿用[单点公式](site.md)记号。$p_i$ 保留零步圈，但下文 $\sum_{\gamma\ne0}$ 只对非零步圈求和。令 $I_i^\gamma=\mathbf1_{\{T_i^\gamma>0\}}$，这等于圈实际访问 $i$ 的指示。下文在有限图上证明，再送偶周期图至三维最近邻[周期端点](../../continuity/endpoint.md#定理) $\beta_*$，固定 $N\ge3$，无需 W。

## 带一枚圈标号的点读数

对每个格点取有界可测实函数 $\phi_i(p,t)$，第一输入是按大小降序的圈时间表，第二输入是其中一枚指定时间，$|\phi_i|\le1$。令

$$
   c_i=(\theta+1)\int\sum_b p_b\,\phi_i(p,p_b)\,d\nu_\theta(p),
   \qquad
   U_i^\gamma= I_i^\gamma\phi_i(p_i,T_i^\gamma)-c_i T_i^\gamma .
$$

则对任意有限支撑实窗 $f$，

$$
 \boxed{\qquad
       \mathbb E\sum_{\gamma\ne0}
            \left|\sum_i f_i U_i^\gamma\right|^2
                   \le C_N\sum_i f_i^2 .
       \qquad}                                                      \tag{1}
$$

可以把左侧按任意读过整张图后选出的圈子集求和，或取其中最坏一枚圈的平方。特别取 $\phi_i=1$，$c_i=\theta+1$。若只看单枚时间，即 $\phi_i(p,t)=\psi_i(t)$，则

$$
             c_i=(\theta+1)\int_0^1
                        \psi_i(t)\theta(1-t)^{\theta-1}\,dt .
$$

故按 $m_R=R^3 b_R$ 计时，用 $f_i=m_R^{-1}v(i/R)$、固定有界紧支窗 $v$，只要 $R^3 b_R^2\to\infty$，整份圈表在同一编号下的时间读数可用实际访问指示除以 $\theta+1$ 替代，平方和误差均值为 $O_v(1/(R^3 b_R^2))$。时间在格点上的任意有界标记也按同一精度可换成上述 Beta 平均乘访问指示。零步圈自身的定标时间平方和至多 $\sum f_i^2$，不影响实际时间表的这一结论。该论证没有把一份圈表中所有圈的误差先相加再取平方。

## 两个点之间只有一枚共同访问时

取 $i\ne j$，按[两个拆点](site.md#两个拆点共同给出的分拆)给定外部资料。$2k$ 条交线的配对产生分拆 $\pi$，给定 $\pi$，两端独立按参数 $((|B|)_{B\in\pi},\theta)$ 分配时间，剩余部分各按 $\nu_\theta$ 细分。两端都访问的每一枚圈恰对应一个块 $B$，两端的对应时间分别是这同一块在两端分得的时间。该对应不受插回自返线影响。

$k=0$ 时没有共同圈。$k=1$ 时只有一枚共同圈，按[抽样分拆](site.md#一个抽样分拆)的逆向描述，单端给出 $p\sim\nu_\theta$ 再按质量抽出一枚 $t$。有 $\mathbb E t=1/(\theta+1)$，所以 $\phi_i(p,t)-c_i t$ 均值为零，两端独立给乘积的条件均值为零。$k\ge2$ 时只用共同圈数至多为 $k$ 及 $|U_i^\gamma|\le\theta+2$，得到

$$
           \left|\mathbb E\sum_{\gamma\ne0} U_i^\gamma U_j^\gamma\right|
                     \le C_N\mathbb E[k\,\mathbf1_{\{k\ge2\}}].
$$

交线数不超过点 $i$ 上边副本总数。此数在周期盒上有一致各阶矩，确实给全部相邻边的强度乘 $e^s$ 计算指数矩，配分比至多 $\exp(6\beta_*(e^s-1))$，$s>0$。另一方面[交线公式 (6)](site.md#从交线读出球谐)给 $\mathbb P(k\ge2)\le C_N H_4(i,j)$。故任意 $0<\epsilon<1/4$ 都有

$$
       \left|\mathbb E\sum_{\gamma\ne0} U_i^\gamma U_j^\gamma\right|
                    \le C_{N,\epsilon} H_4(i,j)^{1-\epsilon}.
$$

对角项按非零步访问总数直接有界。先取热力学极限，$H_4\le H_1^4$ 及红外界使此上界可和，即得 (1)。也可以对固定 $f$ 直接在周期盒取上极限，因只有有限对位置。

## 纯访问指示的精确核

$\phi_i=\phi_j=1$ 时还可将上面的非对角估计写成等式。条件于 $k$，共同圈数的均值为 $\sum_{a=0}^{k-1}\theta/(\theta+a)$，由顺次抽样即得。共同圈在任一端的时间和均值为 $k/(\theta+k)$，而两端时间乘积相加后均值为 $k/[(\theta+1)(\theta+k)]$，因为 $\mathbb E\sum_{B\in\pi}|B|^2=k+k(k-1)/(\theta+1)$。所以

$$
         \mathbb E\sum_{\gamma\ne0} U_i^\gamma U_j^\gamma
             =\mathbb E\left[\sum_{a=0}^{k-1}\frac{\theta}{\theta+a}
                             -(\theta+1)\frac{k}{\theta+k}\right] .
$$

方括号在 $k=0,1$ 等于零，从 $k$ 到 $k+1$ 的增量为 $\theta k/[(\theta+k)(\theta+k+1)]$。这里的常数 $\theta+1$ 来自一次抽样。在同一张图中要求两枚不同圈同时访问一点时，局部的时间分配已可能改变。

