# 每个形状读数选一个实方向的相位

**研究推导，待复核。** 在三维自由 XY 的 $\beta_\chi$ 取 [W](../normalization.md)。沿用[形状测量](resolution.md)、[真实角能量联合律](../atlas/spectrum.md)与[实边漏失](approximation.md)。记 $j$ 为楔模共轭在正半径重数空间留下的共轭，
$$
        \Im_j v=\frac{v-jv}{2i},\qquad
        \delta(t)=1-\|u(t)\|^2,\qquad
        \rho=e^{-\pi\lambda}\eta .
$$
$\rho(1)$ 指外楔交贴边律的总质量。允许 $\eta(1)<1$。

## 整个频档的等式

固定 $K<\infty$。对每个 $T$ 任选实形状测量 $F_1,\ldots,F_m$，只要求
$$
              \sum_l F_l^2=1,\qquad
              \left\|\sum_l\Gamma(F_l)\right\|\le K T.             \tag{1}
$$
函数与结果数都可以随 $T$ 变。对每个结果选**一个**实相位 $\theta_l$，在整个 $T\le t\le2T$ 共用。则有一致的极限
$$
   \boxed{\quad
     \inf_{\theta_1,\ldots,\theta_m}
      \frac1T\int_T^{2T}
       \left(\delta(t)+2\sum_l
          \|\Im_j(e^{i\theta_l} F_l u(t))\|^2\right)dt
                      \longrightarrow 1-\rho(1).
       \quad}                                                       \tag{2}
$$
相位全取零也有同一极限。如果某一列上左边趋零，就有全阶磁共形。确实由[内外谱序](../atlas/causal.md#三种半径)，内部贴边指数窗的损失不超过外部的 $1-\rho(1)$。由[整锥的识别 (2)](../atlas/cone.md#结论)，前者为零迫使内部整锥的一次模偏移集中于零且没有复退化，给[磁共形](../modular/cone.md#结论)。

(2) 只要求在 Hilbert 范数中逼近。对每个结果及每个频率，$\|\Im_j v\|$ 正是到全部实向量的距离，最佳实向量可以随 $t,l$ 任意变。要求跨频率固定的是每个结果的相位。漏失也只须整档均值趋零。尚未从 W 得到这些小量。与[两个频率权的逼近](approximation.md)相比，此处既不用 $C$ 图范数，也不要求 $t^{-1/2}$ 的误差速率，但频率的量词及形状分辨率有要求。

## 变动的形状测试与固定极限律

对任意实形状光滑乘子 $F$，$\|F\|\le1,\ \|\Gamma(F)\|\le K' T$。定义全纯函数
$$
             L_{T,F}(z)=\langle j u(Tz),F u(Tz)\rangle
                                             \qquad(\Im z>0).
$$
内积对第二槽线性，$j$ 反线性，故这是双线性配对，模至多一。令 $\rho(F)=\int F(\sigma)\,d\rho(\sigma,\lambda)$。对每个上半平面紧集 $D$，
$$
          \sup_F\sup_{z\in D}|L_{T,F}(z)-\rho(F)|\longrightarrow0 .  \tag{3}
$$
具体在 $z=ia,\ a>0$ 时，按[实形状的对数导数 (8)](resolution.md#每个实形状测试的对数导数)从 $aT$ 积到无穷。对固定的 $T,F$，无穷远值为 $\rho(F)$，由[贴边联合律 (3)](../atlas/spectrum.md#结论)给出。差的绝对值至多
$$
       C\int_{aT}^{\infty}
           \frac{1+c(y)+\sqrt{K'T c(y)}}{y^2}\,dy,
             \qquad c(y)=C[u(iy)].
$$
第一、二项趋零，第三项用 Cauchy 至多为常数乘 $(K'/a)^{1/2}(\int_{aT}^\infty c(y)y^{-2}dy)^{1/2}$。因此一致性不依赖形状多项式的次数或光滑测试的个数。对任意 $T\to\infty$ 及相应 $F$ 表，$L_{T,F}-\rho(F)$ 构成有界全纯族，在整条正虚轴上趋零。正规族与唯一性定理给 (3)。

现在对 (1) 中的复组合 $F=\sum_l z_l F_l^2,\ |z_l|\le1$，其实虚两部的梯度平方均至多 $4 K T$，见[平方分割的界 (7)](resolution.md#乘子的一阶界)。故 (3) 对这类 $F$ 一致成立。将 $\int_1^2 L_{T,F}(x)\,dx$ 的路径升到 $\Im z=\epsilon$，两端竖段的总代价至多 $2\epsilon$。可先从高度 $\epsilon'>0$ 升起，再用[范数边值](../atlas/causal.md#有方向的嵌入)及有界收敛令 $\epsilon'\downarrow0$。固定 $\epsilon$ 应用 (3)，最后使它趋零。取每个 $z_l$ 为适当相位即得
$$
        \sum_l\left|
       \frac1T\int_T^{2T}\langle j F_lu(t),F_lu(t)\rangle\,dt
                             -\rho(F_l^2)\right|\longrightarrow0 .    \tag{4}
$$
要点是没有把未知质量的实边范数送入开半平面的极限；被移动的是双线性配对。

对任意复向量 $v$，$2\|\Im_j v\|^2=\|v\|^2-\Re\langle jv,v\rangle$。所以 (2) 左侧恰为一减去 (4) 中各积分的模之和。$\rho(F_l^2)\ge0$ 且总和为 $\rho(1)$，故 (4) 给 (2)。取全部相位零同样成立。

## 若外标准部分占满

若另有 $\eta(1)=1$，则即便各读数和相位均随 $t\in[T,2T]$ 可测地变化，仍有
$$
       \frac1T\int_T^{2T}\sum_l
           \left|\langle j F_l(t)u(t),F_l(t)u(t)\rangle
                       -\rho(F_l(t)^2)\right|\,dt\longrightarrow0    \tag{5}
$$
并且 (2) 仍成立，允许在积分内逐个 $t$ 优化相位。此处每张表仍满足 (1)。[实边总和公式](sumrule.md)左侧有限已足以给这一附加条件。

事实上对任意 $\epsilon>0$，先在 $t+i\epsilon T$ 用 (3)，在每点分别对符号取上确界。为换回实边，由 Cauchy 和 $\sum F_l^2=1$，总差至多是 $2\|u(t)-u(t+i\epsilon T)\|$。记 $h(x)=u(Tx)$ 的实边，则 $h_\epsilon(x)=u(T(x+i\epsilon))$ 是 Poisson 平均。对 $I=[1,2]$，
取实光滑紧支函数 $w$，在 $I$ 上为一，支在 $(0,\infty)$，$0\le w\le1$。对 $|s|\le\epsilon/2$ 定义
$$
         Q(s)=\int w(x)
          \langle h_{\epsilon/2-s}(x),h_{\epsilon/2+s}(x)\rangle\,dx .
$$
在开段由全纯性两槽合起来是 $i\partial_x$，故 $|Q'(s)|\le\|w'\|_1$，闭段两端由有界边值收敛。于是
$$
       \int_I\|h-h_\epsilon\|^2
           \le 2\int w(x)(1-\|h_{\epsilon/2}(x)\|^2)dx
                                   +\epsilon\|w'\|_1 .
$$
可取 $w$ 支在 $(0,\infty)$。固定 $\epsilon$ 先令 $T\to\infty$，再令 $\epsilon\downarrow0$。所用开带平方范数极限由[联合律](../atlas/spectrum.md#结论)给出，在 $x>0$ 时随 $\epsilon$ 趋零收敛到 $\int e^{\pi\lambda}\,d\rho=\eta(1)=1$。支配收敛即得 (5)。这一步不需偏移有一阶矩。

## 互离原子附近可读更细的权重

一般光滑统计量的可用格宽为 $T^{-1/2}$，见[分辨率](resolution.md#一份具体读法)。在若干固定互离的横区附近，读数中的质量分数可用格宽 $T^{-1}$。

具体取互离紧区间 $I_1,\ldots,I_n$，选光滑紧支 $0\le\chi_i\le1$，在 $I_i$ 上为一，支撑两两互离。置
$$
         m_i=\Phi_{\chi_i},\qquad d=1-\sum_i m_i .
$$
由非负函数 $1-\sum_i\chi_i$ 的二阶导数上界，有 $\sum_i |\chi_i'|^2\le C(1-\sum_i\chi_i)$，对着导数反向走一步并用 Taylor 上界即可。于是[形状梯度公式](../modular/shape.md#结论)给 $\Gamma(d)+\sum_i\Gamma(m_i)\le C' d$。

令 $a,b$ 为光滑实函数，$a^2+b^2=1$，$a=1$ 于 $[0,1]$，$a=0$ 于 $[2,\infty)$。用[单位格平方分割](resolution.md#一份具体读法) $h_k$，取以下一份测量，
$$
              b(Td),\qquad
                 a(Td)\prod_{i=1}^n h_{k_i}(T m_i).
$$
若 $d\le1/T$，它同时以 $1/T$ 的精度读取各 $m_i$。若 $d\ge2/T$，只报一个结果。乘积法则及平方和消去所有交叉项，故总梯度至多 $C T^2 d\mathbf1_{\{d\le2/T\}}\le2CT$。所以 (2)–(5) 对这份测量均适用，各自保留相应前提。这里允许任意接近这些区域的能量形状，不要求 Hilbert 空间在有限原子事件上有正谱权。
