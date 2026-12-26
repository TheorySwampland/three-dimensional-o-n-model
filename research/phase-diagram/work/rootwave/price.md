# 仅在半径表上付相对熵的两温度比较

研究推导，待复核。三维最近邻单位球面，$N\ge2$。在偶边长 $L$ 的周期立方体上记体积 $V=L^3$，零场律 $\mu_t$，任意一套[分组投影长度表](refresh.md#一次更新)的边缘为 $\lambda_{a,t}$。取 $0<b\le\beta\le\theta\le B$，$\delta=\theta-\beta$，$\omega=e^{-12B}$。记 $p(t)$ 为零场绝对体压强，$m_t=m_*(t)$，$P_t(h)$ 为真实齐次场体增压，定义
$$
                   I_\theta(x)=\sup_{h\ge0}\{h x-P_\theta(h)\}.
$$
$\mathsf D$ 表示概率相对熵。

## 结论

有 $c=c(b,B,N)>0$ 使
$$
 \boxed{\begin{aligned}
     I_\theta\big((\theta/\beta)^{\omega/2}m_\beta\big)
        &\le \liminf_L V^{-1}\mathsf D(\lambda_{a,\beta}\Vert
                                                        \lambda_{a,\theta})\\
        &\le \limsup_L V^{-1}\mathsf D(\lambda_{a,\beta}\Vert
                                                        \lambda_{a,\theta})\\
        &\le p(\theta)-p(\beta)-\delta p'(\beta)-c\delta^2 .
 \end{aligned}}                                                     \tag{1}
$$
如仅采用二次幂上的零场全盒极限，则全部沿该列读取。对 $N=2$，记录是常量，第一行立即给 $m_\theta\ge(\theta/\beta)^{\omega/2}m_\beta$。一般 $N$ 时，(1) 在磁化的测试点上仍有严格乘数，右侧只需付全部半径表的相对熵。余下的量可以为正，故未排除重入。

## 更新角度并保留记录

从 $\mu_\beta$ 出发，只保留半径后再按 $\theta$ 取全部方向，得试验律 $\nu_L$。它与 $\mu_\theta$ 在给定这些半径后的条件律完全相同，故
$$
       \mathsf D(\nu_L\Vert\mu_\theta)=
                         \mathsf D(\lambda_{a,\beta}\Vert\lambda_{a,\theta}).
$$
令 $\bar s=V^{-1}\sum_i s_i$。去掉对角后按[逐表增益 (1)](refresh.md#一次更新)有
$$
             \nu_L|\bar s|^2-V^{-1}\ge
                      (\theta/\beta)^\omega(\mu_\beta|\bar s|^2-V^{-1}).
$$
右端极限为 $(\theta/\beta)^\omega m_\beta^2$，由[全盒平均](../../../ising-to-o-n/work/phase-diagram/loop.md)得到。不要求 $\nu_L$ 中均值的模集中，也不对它的取向作后选。

## 二次读数的精确对偶

对任意 $\gamma>0$，
$$
     \lim_L V^{-1}\log\mu_\theta e^{\gamma V|\bar s|^2}
               =\sup_{h\ge0}\left[P_\theta(h)-\frac{h^2}{4\gamma}\right].
$$
确实用 $N$ 维实高斯积分，乘积外常数的对数是 $O(\log V)$，有限盒场压强在实紧集上一致收敛，按 $P_{\theta,L}(h)\le h$ 把大场尾截掉即可。熵变分因此给出左侧记录熵密度的下极限至少为
$$
    \sup_{\gamma>0}\left\{\gamma x^2-
                 \sup_{h\ge0}\left[P_\theta(h)-\frac{h^2}{4\gamma}\right]\right\},
              \qquad x=(\theta/\beta)^{\omega/2}m_\beta .
$$
此式正好是 $I_\theta(x)$。一方面直接取 $h=2\gamma x$，即得整个式子至多 $I_\theta(x)$。反向，$P_\theta$ 关于 $h^2$ 凹，来自有限盒 Lee–Yang 乘积。若 $m_\theta<x<1$，取 $P_\theta'(h)=x$，这由正场解析性、凸性、原点右导数和无穷场极限一得到。取 $\gamma=h/(2x)$，由平方变量的凹性，内层上确界就在该 $h$ 取到。$0\le x\le m_\theta$ 时 $I_\theta(x)=0$，取 $\gamma\downarrow0$ 即可，$x=1$ 或更大则从下逼近一。这里 $I_\theta(1)=\infty$，因为单点球面无顶点原子，逐边取模得到 $P_\theta(h)\le C+\log\int e^{hX}d\sigma$。因此 (1) 也保证开头的 $x$ 严格小于一。

## 条件熵的统一扣除

由链式法则，真实全图的相对熵减去记录熵正好是
$$
      \int_\beta^\theta (\theta-t)\,
        \mathbb E_{\lambda_{a,\beta}}
                   \operatorname{Var}_{a,t,r}(U)\,dt ,
$$
其中 $U=\sum_{i\sim j}s_i\cdot s_j$ 每边只计一次，方差用固定半径下的 $t$ 方向律。各组独立，同组内任意两条方向边的协方差非负。只保留每边的一组对角项。给定其它方向后，这两端的联合密度相对独立均匀方向有一致正下界，因接触两端的边项总强有界。两点单位方向的内积在独立先验下方差至少 $1/2$，故给定半径的方向方差至少为 $c_1>0$。其前的半径平方因子 $(r_i^\alpha r_j^\alpha)^2$ 取 $\lambda_{a,\beta}$ 平均后也一致离零，因为真实两点条件球面密度同样有正下界。这样得到方差期望至少为 $c_2 V$。按 $t$ 积分即得扣除项。

最后全图相对熵除以体积趋于 $p(\theta)-p(\beta)-\delta p'(\beta)$，用[平移不变态的键能一致性](../../input/README.md)及真实周期极限得到，故 (1) 成立。
