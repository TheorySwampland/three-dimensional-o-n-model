# 任意稀疏门槛上的一次正幂

**条件推导，待复核。** [负分数模矩](fractional.md)的解析延拓还可换成只沿一个子列的指数小量。这里不要求控制两个相邻门槛之间的读数，也不要求各份联合测试使用相同的子列。与[对数准解析](quasi.md)使用的全列界互补。

## 判据

设 $H\ge0$，$H\Omega=0$，$X(t)=e^{itH}X e^{-itH}$ 在开区间 $I$ 上属于同一冯诺依曼代数 $M$。对有界自伴算子 $Y$，置 $w=Y\Omega$。为简便令 $\|X\|,\|Y\|\le1$。若存在趋向无穷的数列 $l_j$，及一个 $c>0$，使
$$
   \sup_{\substack{m\in M,\ \|m\|\le1\\
                    \|m^*\Omega\|\le e^{-l_j}}}
      |\langle w,m\Omega\rangle|\le e^{-c l_j},                     \tag{1}
$$
则 $F(t)=\omega([X(t),Y])$ 在 $I$ 中任一非空开子段上为零蕴涵它在整个 $I$ 上为零。

可用下述更具体的投影条件代替 (1)，仍只需一个趋于无穷的子列，
$$
     \sup_{q=q^*=q^2\in M,\ \omega(q)\le e^{-l_j}}
                           \|qY\Omega\|\le e^{-c l_j}.               \tag{2}
$$
确实用[单位球的截断](quasi.md#结论)即可。$Y$ 可取角区真实有界自伴读数列在物理循环空间的压缩，在该应用中由[标量到算子](fractional.md#从标量到整个联合读数)同样得到整段交换。

## 单一门槛给出的频带

$n=\lceil l_j\rceil$，可将 $c$ 缩小而以 $n$ 代替 $l_j$。固定紧子段 $J\subset I$，取支在 $I$ 中同一紧段、在 $J$ 的邻域为一的实截断 $\chi_n$，满足 $0\le\chi_n\le1$ 与
$$
              |\widehat\chi_n(\xi)|\le C(C n/|\xi|)^n .
$$
这里 Fourier 核为 $e^{-it\xi}$。取法见[两个相反的能谱](fractional.md#两个相反的能谱)。有充分大的固定 $K$ 和固定 $b>0$，使所有充分大的这些 $n$ 同时满足
$$
                 |\widehat{\chi_n F}(\xi)|\le e^{-b n}
                                \qquad(|\xi|\ge K n).                \tag{3}
$$
事实上令
$$
         m_n(\xi)=C_1^{-1}\int \chi_n(t)e^{-it\xi} X(t)\,dt ,
$$
取 $C_1$ 足够大使它为收缩。对 $\xi\ge K n$，正能量给
$\|m_n(\xi)^*\Omega\|,\|m_n(-\xi)\Omega\|\le e^{-n}$。
于是 $\langle w,m_n(\xi)\Omega\rangle$ 用 (1)，另一侧直接估计。对 $X^*$ 的对应两项取复共轭即可得到 (3)。

注意在 (1) 的上确界内，$m^*\Omega$ 可以远小于门槛。因而对 (3) 的任意高频只须用同一个 $l_j$。反过来，以下证明甚至只用 (3) 在 $K n\le|\xi|\le K' n$ 上成立，$K'$ 是根据 $K,b$、初始零区间和所选紧段选定的充分大常数。

## 短频段的外推

设 $F$ 在开段 $(a,d)$ 为零而 $d$ 为 $I$ 内的右端点。取 $J$ 含 $d$ 于其内部。固定小正数 $\epsilon$，再取充分小的 $\rho>0$，使
$$
      [d-3\rho,d+\rho]\subset J,\qquad d-3\rho>a,\qquad
     \epsilon\log(6e)< b/4,\qquad
                   8eK\rho<\epsilon .
$$
令 $A\rho$ 足够大，例如大于 $e^{b+2}$。取概率核
$$
           p_n(t)=c_n A\left(\frac{\sin(A t)}{A t}\right)^{2n}.
$$
$c_n\le C\sqrt n$，只须在 $|A t|<1/\sqrt n$ 上给积分下界。该核的 Fourier 支撑在 $[-2An,2An]$，模不超过一。核在 $|t|>\rho$ 的质量小于 $e^{-b n}$，由 $(A |t|)^{-2n}$ 积分即得。且对每个固定的正距离，距离以外的质量均趋零，因为 $|\sin x/x|$ 在离零有正距处有严格小于一的上界，平方又可积。故
$$
                 p_n*(\chi_n F)\longrightarrow F
$$
在 $[d-2\rho,d+\rho]$ 上一致。该卷积在 $[d-2\rho,d-\rho]$ 上模至多 $2e^{-b n}$。

在 Fourier 逆积分中只留 $|\xi|\le Kn$ 的部分，记为 $f_n$。按 (3)，只需取 $K'\ge2A$，误差为 $O_A(n e^{-b n})$。于是
$$
 \sup_{d-2\rho\le x\le d-\rho}|f_n(x)|\le e^{-b n/2},\qquad
 \sup_{x\in\mathbb R}|f_n^{(k)}(x)|\le C(K n)^{k+1}\qquad(k\ge0).
$$
第二式只用 $\|\chi_n F\|_1\le C$。

取 $N=\lfloor\epsilon n\rfloor$，在 $[d-2\rho,d-\rho]$ 上以含端点的 $N+1$ 个等距节点作 Lagrange 插值。对 $x\in[d,d+\rho]$，全部系数的绝对值和至多为
$$
         (3N)^N\sum_{j=0}^N\frac1{j!(N-j)!}\le(6e)^N .
$$
插值多项式遂一致趋零。对实部、虚部分别用插值余项，误差至多
$$
       C K n\,\frac{(3K n\rho)^{N+1}}{(N+1)!}
             \le C K n (3eK\rho/\epsilon)^{N+1}\longrightarrow0 .
$$
故 $F$ 在 $[d,d+\rho]$ 上也为零，与 $d$ 为最大零开段的内部右端点矛盾。左端完全同理。只用一个紧段比较时，可先把它略扩大以规定 $J$，再在原紧段内取统一的 $\rho$，故所说的有限 $K'$ 也足够。

## 若交换确有缺损

反过来，假如 $Y=Y^*$ 给出在初始小开段上为零、在 $I$ 中另一处非零的标量读数，则
$$
     \lim_{l\to\infty}\frac1l
       \log\sup_{\substack{q=q^*=q^2\in M\\\omega(q)\le e^{-l}}}
                                  \|qY\Omega\|=0 .                   \tag{4}
$$
而且对上述任一固定的 $K$ 及任意 $b>0$，在某个固定有限倍率的频带上，(3) 必在所有充分大整数 $n$ 失败。故不对易时一份测试就必须同时见到任意大门槛下的真空稀有事件，不能只在某些孤立能段偶尔异常。这里未排除 (4)。
