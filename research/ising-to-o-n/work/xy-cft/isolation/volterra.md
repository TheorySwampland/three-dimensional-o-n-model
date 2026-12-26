# 直接积分观测的创新同伦

**条件引理，研究推导待复核。** 用[尺度递增观测](ambient.md)的真实路径作[创新旋转](innovation.md)。这里每个时刻读入的空间窗都在改变。只证明高斯平均后的外微分恒等式，应用于极点积分时无需在无限维空间选择光滑原函数。

## 直接积分

取可分实 Hilbert 空间 $\mathcal V$，$\mathcal H=L^2([0,T],\mathcal V)$，允许另外在与信号正交的方向补零。记 $U\in\mathcal H$ 为随机真信号，$Z$ 为独立等距高斯，$Y=U+Z$，$\mu$ 为报告律。假设 $EU=0$，样本关于时间分段连续，且
$$
           E\exp\{L\sup_t |U_t|^2\}<\infty\qquad(L<\infty).
$$
在参数 $H\ge2$ 的应用中，另要求 $T$ 及各固定阶的 $\sup_t |U_t|$ 矩只付 $H$ 的固定幂，不要求平方指数的常数也具有多项式上界。对[环境空间的核](ambient.md#一枚窗及其精度导数)，先在单位时段恒定读入 $B_H X$，再依次读 $D_{H e^{1-t}}X$，$T=1+\log H$。上述假设由局部任意强度的磁窗平方指数及光滑窗导数得出。具体可先用两张有界度量的中心图和有限光滑分割，每个缩放位置窗属于固定支撑有界族，固定 $H$ 后以正窗的[平方指数](raw.md#靠近非高斯场的固定强度平方指数)上盖。把 $\sup_t$ 用逐段一次 Sobolev 界控制，位置和时间积分用 Jensen，光滑系数及区域体积均只付 $H$ 固定幂。任意固定阶矩则直接用 Wick。

记 $\mathcal F_t$ 为 $Y$ 至 $t$ 的历史，$m_t=E[U_t\mid\mathcal F_t]$。在报告的 Cameron–Martin 空间 $\mathcal H$ 上定义
$$
      K(Y)(t,s)=\mathbf1_{\{s<t\}}\operatorname{Cov}(U_t,U_s\mid\mathcal F_t),
         \qquad J(Y)=(I-K(Y))^{-1}.                                \tag{1}
$$
各矩阵作用从 $s$ 槽到 $t$ 槽。核的 Hilbert–Schmidt 范数有任意固定阶多项式矩，按条件 Jensen 即得。下文还会验证逆算子确实存在。

固定 $p>q>1$，$j=4$。存在固定有限 $P$，只依赖这两个指数，使若
$$
                      E_\mu\|J\|_{\rm op}^{P}\le C H^A ,             \tag{2}
$$
则对任意有界光滑柱 $j$ 形式 $\omega$，导数有界，有 $(j-1)$ 次和 $j$ 次报告形式 $\eta,\xi$ 满足
$$
 \begin{aligned}
       \|\eta\|_{q,\mu}&\le C H^{C'}\|\omega\|_{p,\mu},\qquad
       \|\xi\|_{q,\mu}\le C H^{C'}\|d\omega\|_{p,\mu},\\
          \overline\omega(x)&=d\overline\eta(x)+\overline\xi(x)
                                      \qquad(x\in\mathcal H),       \tag{3}
 \end{aligned}
$$
其中 $\overline f(x)=E_Z f(x+Z)$。指数与柱维数无关。定义域中如需其它独立标准高斯，可把它放在时间区间中未读信号的正交部分。

## 在每条噪声路径上作逆

用 $\pi$ 表 $U$ 的先验。在标准高斯输入 $z$ 上取 $z_t(U)=z(\mathbf1_{[0,t]} U)$ 的联合可测版本，按 $\pi$ 几乎处处为连续时间过程。记 $\|U\|_*=\sup_t |U_t|$。对几乎每个 $z$，一切有限 $L$ 均有
$$
      \int e^{L\|U\|_*^2+L\sup_t|z_t(U)|}\,d\pi(U)<\infty .
$$
这是因为给定 $U$ 后的第二项只是时长至多 $T\|U\|_*^2$ 的一维布朗最大值。对两份独立噪声的一切正交转动可用同一满测集。对于任何 $v\in\mathcal H$，给 $z+v$ 输入时，在 $\pi$ 上用下列权归一即为历史的后验，
$$
          \exp\left(z_t(U)+
             \int_0^t (\langle v_s,U_s\rangle-|U_s|^2/2)\,ds\right).
$$
这是高斯换元，先在可数正交投影上作即可。分母由 Jensen 及中心化至少为 $e^{-E\|U\|_{\mathcal H}^2/2}$，$z_t(EU)=0$ 可按有理时刻再由连续性实现。分子在每个有界 $v$ 球上可任意次微分。另有
$$
              |m_t(z+v)|\le C(z,T)(1+\|v\|_{\mathcal H|[0,t]}).
$$
确实用 Young 把位移配对按 $\|U\|_*^2+\frac{T}{4}\|v\|^2$ 上盖，则后验下 $\|U\|_*>u$ 的概率至多为一与 $C(z,T)\exp(T\|v\|^2/4-u^2)$ 的较小者。

因此 $R(y)=y-m(y)$ 的逆可按 $\mathcal G(z)=z+v$，$v_t=m_t(z+v)$ 解出。线性增长和 Gronwall 先给 $\|v\|_{\mathcal H}$ 的先验界。在这固定球上导数是有界的因果核 (1)，故在足够短的时间段逐段作收缩映射得到唯一解。任意一个有界因果核的第 $k$ 次乘积在算子范数中至多为 $(CT)^k/k!$，由时间单纯形积分和 Schur 即得。这给出 (1) 中的逆以及
$$
                  DR=I-K,\qquad D\mathcal G(z)=J(\mathcal G(z)).
$$
对固定有限多个输入方向及一组正交转动参数，隐函数定理给光滑依赖。这里可在每个方向上用实际线性配对规定噪声的平移版本，所有容许的平移同属上述满测集。对有限参数同时使用只需要其可分子空间。匹配的 $Y$ 与标准高斯等价，故这些公式也适用于实际输入。

在真实报告律下 $R(Y)$ 为标准等距高斯。事实上对 $\mathcal V$ 中有限个正交方向，沿时间累积 $Y-m(Y)$，按预测的塔式公式为连续鞅，二次变差是时间乘单位矩阵。由布朗表征及可数投影即得。因此标准高斯经 $\mathcal G$ 输出为 $\mu$。

## 旋转的外微分

另取一份独立标准噪声 $Z'$，令
$$
     Z_\theta=\cos\theta R(Y)+\sin\theta Z',\qquad
       f_\theta(Y)=\mathcal G(Z_\theta),\qquad 0\le\theta\le\pi/2 .
$$
每个 $\theta$ 下 $f_\theta(Y)$ 有律 $\mu$，且
$$
      D f_\theta=J(f_\theta)\cos\theta (I-K(Y)),\qquad
                        \dot f_\theta=J(f_\theta)\dot Z_\theta .
$$
第二式是有限坐标上的等式。确实对 $m_t$ 的直接微分用 $\dot Z_{\theta,t}(U)$ 乘后验中心化的 $U_t$，即 $K(f_\theta)\dot Z_\theta$。在给定 $Z_\theta$ 后，$\dot Z_\theta$ 是独立等距高斯，故可用高斯等距公式在二阶交换积分，这也是 (1) 的随机 Hilbert–Schmidt 核作用。求解相同的线性因果方程即得第二式，右侧按恒等项加 $J K\dot Z_\theta$ 理解。

对任意有限柱 $k$ 形式 $w$ 定义
$$
     (\mathcal K_k w)_Y=
        -\int_0^{\pi/2} E_{Z'}
            \left[w_{f_\theta(Y)}
                     (\dot f_\theta,D f_\theta\cdot,\ldots,
                                             D f_\theta\cdot)\right]d\theta .
$$
把 $D f_\theta$ 各槽中的 $I-K(Y)$ 用算子范数提出。其余部分给定 $Z_\theta$ 后，是用独立高斯收缩 $J(f_\theta)^* w$ 的一槽。对每个固定阶，所得张量的矩至多付一个固定常数乘 $\|J(f_\theta)\|^k_{\rm op}|w(f_\theta)|$，先看二阶，再用高斯矩即可。对最初提出的 $1+\|K(Y)\|$ 只在最后用 Hölder，不要求它在上述条件下独立。因此 (2) 中取 $P> 2(j+1)/(1/q-1/p)$ 即可同时用于 $k=j,j+1$，得到 (3) 的两项范数估计，其中 $\eta=\mathcal K_j\omega,\ \xi=\mathcal K_{j+1}d\omega$。

最后固定 $\mathcal H$ 中一枚有界的有限维仿射长方体，在 $Y=x+Z$ 上对它与 $\theta$ 区间的直积作 Stokes。两端分别是恒等映射和与输入无关的映射。上述路径光滑性允许先在逐样本的有限输出坐标上作公式。对每个有界 $x$ 集，$x+Z$ 的律对 $\mu$ 有一致的各固定有限阶密度矩，因 $\mu$ 对标准高斯有固定正下界。故在固定 $H$ 上前述未积分张量的 $q$ 阶界允许对所有体积和边界积分作 Fubini。平均后，$\eta,\xi$ 的高斯卷积关于所有有限方向都光滑，这是把平移转入高斯密度再求导。让长方体收缩即得 (3)。这里的固定正下界即使随 $H$ 很快趋零，也只用于取等式，不进入多项式范数界。
