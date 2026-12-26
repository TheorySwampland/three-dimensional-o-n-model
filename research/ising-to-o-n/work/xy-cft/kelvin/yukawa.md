# 同一份格点层差给出的 Yukawa 叠加

**研究推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。用点积二点 $G(x)$ 和[轴向正转移插值](radial.md) $g(t)$。取一根格轴为时间，定义
$$
 T_n=\sum_{v\in\mathbb Z^2}
          [G(n,v)-G(n+1,v)],\qquad n\ge0 .
$$
这是[单磁腿与平面增量](../axis/current.md)中的绝对收敛读数。以下先由它固定一份非负有限测度，然后在**全部格点**比较二点函数，不要预先选择收敛子列。

## 层差与轴向乘子

存在唯一的有限正测度 $\sigma$ 在 $[0,1]$ 上使
$$
       T_n=\int\lambda^n d\sigma(\lambda),\qquad \sigma\{1\}=0 .
                                                                    \tag{1}
$$
事实上[严格上幂](../../large-charge/magneticpower.md)与[分离差分](../../ward/flux/chart.md#用于高阶位移)给出某个 $\eta>0$ 下
$$
       |G(n,v)-G(n+1,v)|\lesssim (1+n+|v|)^{-2-\eta}.
$$
故 $T_n\to0$。先在边长 $L$ 的平面方片上取以面积平方根归一的磁和。由正转移，相隔 $n$ 和 $n+1$ 时两个配对的差就是谱测度乘 $1-\lambda$ 后的第 $n$ 矩，$\lambda$ 为一步转移的谱变量。以上绝对收敛使各矩在 $L\to\infty$ 时趋于 $T_n$，零阶也收敛。紧性、矩唯一性及 $T_n\to0$ 即得 (1)。

记
$$
     F(s)=\int_{[0,1]}
                  \frac{1+\lambda}{(1-\lambda)^2+\lambda s}
                              \,d\sigma(\lambda),\qquad s>0,
     \qquad \ell(p)=2\sum_{i=1}^3(1-\cos p_i).
$$
按 $\widehat G(p)=\sum_x G(x)e^{-ip\cdot x}$ 的约定，对任意 $q\ne0\bmod 2\pi$，
$$
             \boxed{\qquad \widehat G(q,0,0)=F(2-2\cos q).\qquad}    \tag{2}
$$
确实 $2G(x)-G(x+e_1)-G(x-e_1)$ 绝对可和，由同一分离差分为 $O((1+|x|)^{-3-\eta})$。这也给出 $\widehat G$ 在离开零点后的连续版本，选任一非零频率坐标即可。沿时间将该二阶差分对横向求和得 $2T_0,T_n-T_{n-1}$，$n\ge1$，负向同样。代入 (1)，在每个 $\lambda<1$ 对角频率求和得
$$
       2-2(1-\lambda)\sum_{n\ge1}\lambda^{n-1}\cos(nq)
                 =\frac{(1+\lambda)(2-2\cos q)}
                         {(1-\lambda)^2+\lambda(2-2\cos q)}.
$$
消去公共乘子得 (2)。

## 空间表示

只取 $\lambda\ge e^{-1}$ 的部分，以 $a=-\log\lambda$ 为变量定义一份有限正测度
$$
      d\mu(a)=\frac{a}{2\pi(1-e^{-a})}\,d\sigma(e^{-a}),
                 \qquad 0<a\le1 ,
$$
右侧的测度记号指推前。对任意 $\epsilon>0$，
$$
       \boxed{\qquad
             G(x)=\frac1{|x|}\int e^{-a|x|}\,d\mu(a)
                           + O_\epsilon(|x|^{-3+\epsilon}) .
              \qquad}                                               \tag{3}
$$
$|x|$ 为欧氏模长。任意固定 $l$ 阶格差分在余项上再降 $l$ 次幂。对 $g(t)$ 与实变量导数也有对应结论。

为证 (3)，先用[横向动量宽度 (1)](aperture.md)的格差分估计，在 $T_n$ 中把 $G(n,v)$ 换成 $g(\sqrt{n^2+|v|^2})$，总误差 $O_\epsilon(n^{-2+\epsilon})$。再将横向格点和换为积分。对
$$
   w(v)=g\big(\sqrt{n^2+|v|^2}\big)
                   -g\big(\sqrt{(n+1)^2+|v|^2}\big)
$$
有 $|\nabla_v^2 w|\lesssim (n+|v|)^{-4-\eta}$，因为
$|g^{(j)}(t)|\lesssim_j t^{-1-\eta-j}$ 由 Laplace 表示及严格上幂给出。各单位格胞以中心展开，横向总误差为 $O(n^{-2-\eta})$。用极坐标，取共同圆盘后送半径趋于无穷，上端的差趋零，得到
$$
           T_n=2\pi\int_n^{n+1} t g(t)\,dt
                                   +O_\epsilon(n^{-2+\epsilon}).
$$
另一方面，按 $\mu$ 的定义，$A(t)=\int e^{-at}\,d\mu(a)$ 满足
$2\pi\int_n^{n+1} A(t)dt=T_n+O(e^{-n})$。故
$B(t)=tg(t)-A(t)$ 在每个单位区间的平均值为 $O_\epsilon(n^{-2+\epsilon})$。由 $|B^{(j)}(t)|\lesssim_j t^{-j}$，先取二阶导数上界，得到各半整数点及中间实点都满足同一估计。再在尺度 $t^{1-\alpha}$ 的区间内作固定高阶插值可得
$$
             |B^{(l)}(t)|\lesssim_{\epsilon,l}t^{-2+\epsilon-l}.
$$
具体地，先对函数值取误差指数 $\epsilon/2$，再取 $\alpha l<\epsilon/2$、$m>l$ 且 $m\alpha>2$。按相对区间坐标作 $m-1$ 次 Taylor 展开，其余项为 $O(t^{-m\alpha})$。在固定 $m$ 个节点控制多项式系数，再除回 $l$ 阶尺度即得。最后除以 $t$，用同一格差分估计，得到 (3) 和其全部固定阶版本。

例如对任意固定 $k\ge0$，有
$$
     (-1)^k\frac{d^k}{dt^k}[tg(t)]
                =\int a^k e^{-at}\,d\mu(a)
                             +O_{\epsilon,k}(t^{-2-k+\epsilon}).
$$
这不要求该正项在每个尺度都压过误差。层差给出的谱允许很宽的质量间隔，尚未由此证明二点的正规变化。
