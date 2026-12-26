# 匹配布朗路径与桥上的外幂

**条件推导，待复核。** 给[局部加权原函数](form.md)另一种单场充分条件。路径直接用信号 $X$ 的真实布朗观察。每个时刻都在匹配的后验上取方差。只需**给定两端后的外幂平均**，可先消去桥上的符号振荡。另一条确定性路径见[高斯热流](../isolation/transport.md)。本文未在临界 XY 上证明所需的桥估计。

## 真实观测及其微分

取 $\mathbb R^n$ 值信号 $X$，$\sup_i\mathbb E e^{c X_i^2}\le C$，$B$ 为独立的标准布朗运动。设
$$
       Y_s=sX+B_s,\quad
       h_s(x)=\mathbb E e^{x\cdot X-s|X|^2/2},\quad
       m_s(x)=\nabla\log h_s(x),\quad C_s(x)=\nabla^2\log h_s(x).
$$
$\mu_s$ 为 $Y_s$ 的律。$m_s,C_s$ 分别是给定 $Y_s=x$ 后 $X$ 的均值及协方差。给定 $Y_1=y$ 后，$Y_s$ 为均值 $sy$、方差 $s(1-s)$ 的高斯向量，而且在任一时间段给定两端后，中间路径就是往返两端的普通布朗桥。这些结论由先给定 $X$ 再用高斯条件分布得到。自然过滤下
$$
                      dY_s=m_s(Y_s)ds+dW_s
$$
有标准创新布朗运动 $W$。事实上给定全部过去和只给定当前有相同后验，故减去漂移的过程是连续鞅，二次变差为单位矩阵乘时间。

记 $J_{s,t}$ 为从 $s$ 到 $t$ 保持创新不变、对起点微分的矩阵，沿实际样本解
$$
              \partial_t J_{s,t}=C_t(Y_t)J_{s,t},\qquad J_{s,s}=I.
$$
定义 $l$ 形式上的矩阵
$$
      K_l(s,x,y)=
        \mathbb E\left[\left(\bigwedge\nolimits^l J_{s,1}\right)^*
                                       \bigm|Y_s=x,\ Y_1=y\right].
$$
星号为转置。下文先在有界 $X$ 使用这些导数。一般信号可采用末节的截断版本。

## 一个桥判据

固定 $1<q<p<\infty$，$1\le j\le4$，$l=j,j+1$。取 $r>1$ 使 $1/r<1/q-1/p$。假设有
$$
     \boxed{\quad
       \int_0^1\frac{s^{l-1}}{\sqrt{1-s}}\,
                \left\|\,\|K_l(s,Y_s,Y_1)\|_{\rm op}\,\right\|_r ds
                    \le C_0 n^A .
       \quad}                                                       \tag{1}
$$
则对 $\mu_1$ 上任一光滑多项式增长 $j$ 形式 $\omega$，任给 $\tau>0$，可取同类 $j-1$ 形式 $\eta$ 使
$$
 \begin{split}
       \|\eta\|_{L^q(\mu_1)}
             &\le C_1 C_0 n^{A+1/2}\|\omega\|_{L^p(\mu_1)}+\tau,\\
       \|\omega-d\eta\|_{L^q(\mu_1)}
             &\le C_1 C_0 n^{A+1/2}\|d\omega\|_{L^p(\mu_1)}+\tau .
 \end{split}                                                       \tag{2}
$$
给定若干上述阶数即可接[四次交叠](assemble.md#两份局部势)。已知固定方向的后验方差界不保证 (1)。

## 回到同一观测

定义两种平均拉回。在 $l$ 形式上，
$$
    T_s\beta(x)=\mathbb E[K_l(s,Y_s,Y_1)\beta(Y_1)\mid Y_s=x],
       \qquad
    R_s\alpha(y)=s^l\mathbb E[\alpha(Y_s)\mid Y_1=y] .
$$
第一式先在时刻 $s$ 以 $x$ 为初值，按创新 $W$ 的同一份样本将终点形式拉回，随后平均。第二式是沿 $y\mapsto sy+\sqrt{s(1-s)}Z$ 拉回，$Z$ 为独立标准高斯。二者与外微分交换。

用 $\mathcal L_v$ 表示 Lie 导数，$\Delta_{\rm flat}=\sum_i\partial_i^2$ 对各系数作用。则
$$
   \partial_s T_s=-(\mathcal L_{m_s}+\Delta_{\rm flat}/2)T_s,\qquad
   \partial_s R_s=R_s(\mathcal L_{x/s}-\Delta_{\rm flat}/2).
$$
前式直接在一步 $s$ 至 $s+h$ 取独立高斯增量、漂移 $hm_s$ 和起点导数 $I+hC_s$，用链式法则及复合平均。对有界 $X$，漂移的各固定正阶导数在整个空间有界，有限时间内可对流反复作初值微分，余项在紧集一致。也可直接沿随机微分方程对形式各系数和 $J$ 作 Itô 乘积。后式先对高斯卷积微分，平均位置项给 $y\cdot\nabla$，方差项给 $(1/2-s)\Delta_{\rm flat}$，$s^l$ 的微分给 $l/s$。将 $y$ 换成条件变量 $x/s$ 在卷积中多出 $(1-s)\Delta_{\rm flat}$，故化为所列形式。

令 $d_{\mu_s}^*$ 为 $\mu_s$ 下形式外微分的伴随。因为 $\mu_s$ 的对数导数为 $m_s(x)-x/s$，逐坐标用 $d\iota_v+\iota_v d=\mathcal L_v$ 得
$$
    \frac d{ds}(R_s T_s)
        = R_s (d d_{\mu_s}^*+d_{\mu_s}^* d)T_s .
$$
对正次数，$R_sT_s$ 从零到恒等，零端由 $R_s$ 的 $s^l$ 及有界 $X$ 的 $J$ 一致界即可。故置
$$
        H_l\beta=\int_0^1 R_s d_{\mu_s}^* T_s\beta\,ds,
             \qquad
         \omega=dH_j\omega+H_{j+1}d\omega .                        \tag{3}
$$

关键是 $H_l$ 中不必估计 $T_s\beta$ 的导数。按给定 $Y_1=y$ 的高斯变量 $x=Y_s$ 分部积分，
$$
      (R_s d_{\mu_s}^*\alpha)(y)
        =s^{l-1}\mathbb E\left[
            \iota_{(y-Y_s)/(1-s)-m_s(Y_s)}\alpha(Y_s)
                    \mid Y_1=y\right].                              \tag{4}
$$
事实上伴随含 $-\partial_i$ 及 $(x/s-m_s)_i$，前项分部积分给 $-(x-sy)_i/(s(1-s))$，相加即得 (4)。收缩向量在联合真实样本上等于
$$
           X-m_s(Y_s)+(B_1-B_s)/(1-s),
$$
固定高阶范数至多 $C_u\sqrt n(1-s)^{-1/2}$。选 $u$ 使 $1/q=1/p+1/r+1/u$。由条件 Jensen 和 Hölder，
$$
    \|T_s\beta\|_{L^{(1/p+1/r)^{-1}}(\mu_s)}
             \le \left\|\,\|K_l(s,Y_s,Y_1)\|_{\rm op}\,\right\|_r
                                                   \|\beta\|_{L^p(\mu_1)} .
$$
以此和 (4) 积分得 (2)，取 $\eta=H_j\omega$。积分和外微分可在分布意义交换。先乘大球截断再局部磨光，即在 $\eta,d\eta$ 的图范数中换为紧支光滑形式。因而不要求单个样本的初值导数具有多项式的 $r$ 阶矩界，只用给定两端后的矩阵平均。

## 只需固定端点下的核及一般信号

甚至 (1) 中的算子范数可换成 $T_s$ 从 $L^p(\mu_1)$ 到 $L^{(1/p+1/r)^{-1}}(\mu_s)$ 的范数，因为 (4) 只用这个上界。每个给定的 $T_s$ 都是在已知真实信号投影之后，沿一段普通布朗桥解一个小外幂的线性方程。若不利用方向消去，充分条件为
$$
      \left\|\exp\left(\int_0^1
           \sum_{i=1}^l\lambda_i(C_s(Y_s))\,ds\right)\right\|_r
                          \le C_0 n^A ,
$$
其中特征值从大到小排列。沿路径对一个 $l$ 维体积的对数求导即可，再条件平均。注意该条件涉及同一份真实过滤下的一串后验，和[确定性反向输运](../isolation/transport.md#正向运动与后验)的逐时边缘相同，跨时刻的联合分布不同。

在一次外幂上若测试只是常向量，已精确有
$$
        \mathbb E[J_{s,1}\mid Y_s=x]=I+(1-s)C_s(x).
$$
因为给定当前的终点均值为 $x+(1-s)m_s(x)$，对初值微分即可。它不足以控制任意方向依赖终点的测试。

对不一定有界的信号，以下一种充分解释不需要先假设原后验漂移在全空间有界。先对每个固定 $n$ 以 $|X|\le B$ 条件化，$B\to\infty$，在这些信号上要求 (1) 或上述算子版有**统一**的多项式上界。也可以用任意有共同单坐标次高斯界、依分布逼近 $X$ 的有界信号。则 (2) 传给原来的 $\mu_1$。事实上加噪后的密度在每个紧集上一致趋于严格正的密度，固定多项式增长测试的 $p$ 阶矩收敛。对所得原函数和余项在每个紧集取 $L^q$ 弱极限，分布外微分关系保持。下半连续性再送球半径至无穷保留 (2) 的常数，最后仍用图范数逼近即可。这里没有从原信号各坐标的尾界单独推出桥矩。
