# 任意面荷下的物理流几乎都有近似对偶势

研究推导，待复核。沿用[平滑流的真实配分](fill.md#配分下界)中 $Z_{d,l}$ 的自由盒，四分量，活动强度 $\gamma\ge\kappa>0$ 在固定正紧段。$d$ 为边界净出量，$l\ge|d|$ 为边界额外活动幂。任意固定 $A,C_*>0$，取
$$
 t=\log r,\quad R=r t^A,\quad \epsilon=10^{-6},\quad
                     s=r^{1-2\epsilon},\qquad m=\lfloor r^{1-4\epsilon}\rfloor .
$$
$\Lambda$ 为中心在零的格点立方体，半边长在 $[2R,3R]$，连续胞并 $\Omega$，$V=|\Lambda|$，$\sum d=0$，$\sum l\le C_* R^2$。只在活动块上记两个方向的普通次数，总数记 $N$，净箭数 $I=n^+-n^-$。视 $I$ 为 $\mathbb R^3$ 上的向量测度 $I_0$，每条正向格边线段均匀带上其带号的坐标向量。固定非负光滑对称、积分一的核 $\rho$ 支于单位球，$\rho_s(x)=s^{-3}\rho(x/s)$。记
$$
                         J=\rho_s*I_0 .
$$
在 $Q_R$ 内它无散，因 $\operatorname{div}I_0=\sum_x d_x\delta_x$。

## 概率结论

取常数 $B>0$，只要求对 $N\le B V$ 且满足下文的边界层上界 (7) 的样本作结论。除去总概率至多 $\exp(-r^{3-\epsilon})$ 的样本，有 $Q_R$ 上的 Lipschitz 函数 $u$，$v=\nabla u$，$|v|\le100t$，使
$$
                    \int_{Q_R} G(J,v)\le r^{3-\epsilon/2}.           \tag{1}
$$
$G$ 见[斜率读数](slope.md#两份误差的使用)。还有下述加强版。存在一个格点长方体分割，各块边长在 $[m,2m]$，在每块 $C$ 的连续胞并上记常数
$$
          k_C=|C|^{-1}\sum_{e\text{ 两端在 }C} I_e\,e_{i(e)} .
$$
其中 $i(e)$ 为正向坐标编号，$k$ 在 $\Omega$ 外补零。可同时要求
$$
   \int_{Q_R}\int_{\mathbb R^3}
             \rho_s(x-y)G(k(y),v(x))\,dy\,dx\le r^{3-\epsilon/2}.   \tag{2}
$$
令 $\mathcal U$ 为碰到连续 $Q_{r+2}$ 的全部块。两端均在格点 $Q_r$ 的活动总箭数记 $N_r$。存在**不依赖于 $B,C_*,A$** 的 $C_0$ 使
$$
          N_r\le C_0 \int_{\cup\mathcal U}(1+|k|)
                                    + r^{3-\epsilon/2}.            \tag{3}
$$
所需起始 $r$ 可以依赖 $B,C_*,A$。下文误差的常数亦允许有此依赖，除非特别指出。

## 带有分块资料的对数权上界

选上述分割，使所有跨块箭数至多 $C B V/m$。只需各坐标将步长 $m$ 的网格平移，选好后把两端不足 $m$ 的短段并入相邻段。可用选择数至多 $m^3$。给定分割、每条跨块边的两个次数、每个 $k_C$ 及 $\mathcal U$ 内**各块内部**箭数的合计 $N_{\mathcal U}$。资料数至多
$$
                    \exp(C V\log r/m).
$$
这是每个整数至多 $B V$，记录位置数 $O(V/m)$。

取此资料下的权和 $W$，不归一化。先删被动跨块作用，并提出跨块箭的边因子，上界花对数 $C V/m$。各块受到的额外幂不小于其净出量的绝对值，净出量绝对值和合计至多 $C(V/m+R^2)$。在每块取 $w_C=v(k_C)$，即 $\sigma(k_C)$ 的极大点偏移，满足 $|w_C|\le C\log r$，由[斜率界 (2)](slope.md#增长与读数)。将全部内部箭按此参数偏移，每块对数变化恰为 $|C|w_C\cdot k_C$。再应用[自由盒比较 (2)](tile.md#切开一个周期)，场源取 $1/m$，荷阶乘对数按 $C\log r$ 乘总荷支付。用同页 (1) 的周期压强**上侧**，得到
$$
                   \log W\le-\int_\Omega\sigma(k)+\mathcal E ,
      \qquad\mathcal E=C(V/m+R^2)\log r .                           \tag{4}
$$
压强上侧对大偏移只损对数。

也可先将 $\mathcal U$ 内各块内部的活动系数加倍，左侧增加 $N_{\mathcal U}\log 2$。加倍仍满足活动不弱于被动。不改 $w_C$，加倍图的周期每点对数配分由去掉约束上界为 $C(1+e^{|w_C|_\infty})\le C'(1+|k_C|)$，常数只依赖参数范围。原 $p(w_C)\ge0$，故合并两式得
$$
 \log W\le-\int_\Omega\sigma(k)+\mathcal E
              -\left[N_{\mathcal U}\log 2-
                        C'\int_{\cup\mathcal U}(1+|k|)\right]_+.     \tag{5}
$$

## 只在内区改流

以下对每份资料任选一张满足要求的具体样本。取
$$
 M=100t,\qquad \sigma_M(q)=\sup_{|w|\le M}(w\cdot q-p(w)).
$$
则 $\sigma_M$ 为 $M$-Lipschitz 凸函数，至少为 $|q|-C$。又 $p$ 为偶凸函数，故 $\sigma_M$ 在零处取最小值 $-p(0)$。令 $D=Q_{3R/2}$，在 $L^1(\Omega;\mathbb R^3)$ 上定义
$$
   \Psi(X)=\inf_K \int_\Omega \sigma_M(X+K),
$$
其中 $K$ 在 $D$ 外为零且延零到全空间后无散。此处要求**全空间无散**。$\Psi$ 有限、凸且 $M$-Lipschitz。由 Hahn–Banach 在 $J$ 处取次梯度 $v\in L^\infty$，$|v|\le M$。$\Psi$ 对加上任意这样的 $K$ 不变，故 $v$ 与所有这些 $K$ 正交。在 $D$ 上用光滑紧支反对称矩阵的散度测试，有 $\operatorname{curl}v=0$。故在 $Q_R$ 上 $v=\nabla u$，可先在内区光滑化，取原点为零的原函数，再取一致收敛子列。并且
$$
        \Psi(J)=\int_\Omega [v\cdot J-p(v)].                         \tag{6}
$$
确实支撑不等式对一切 $X$ 给 $\int\sigma_M(X)-\int v\cdot X\ge\Psi(J)-\int v\cdot J$。左侧下确界是 $-\int p(v)$，由有限维双共轭及逐点在不断增大的有限有理网中取极值即得。反向将 $X=J+K$ 代入逐点 Fenchel 不等式，用正交再取下确界。

## 将同一近极小流送回物理配分

取满足 $\int_\Omega\sigma_M(J+K)\le\Psi(J)+1$ 的 $K$，延零后置
$$
              J_*=\rho_s*(J+K)
$$
在全空间，这里 $J=\rho_s*I_0$ 仍取全空间版。由 $\Psi(J)\le\int\sigma_M(J)$ 可知 $\|J\|_1+\|K\|_1\le C V t$。因 $V=O(r^3 t^{3A})$，得到
$$
  \|J\|_\infty+\|J_*\|_\infty\le r^{8\epsilon},\qquad
                   \|\nabla J_*\|_\infty\le r^{-1+10\epsilon}.
$$
由[最优偏移界](slope.md#增长与读数)，在这些流大小上 $\sigma_M=\sigma$。

这里要控制的边界误差取决于**靠近外边界的普通箭数**。规定附加要求
$$
 N_{\partial}=\sum_{e:\ \operatorname{dist}(e,\partial\Omega)\le 4s}
                              (n_e^++n_e^-)\le r^{3-3\epsilon/2}.    \tag{7}
$$
本页 (1)–(3) 均在 (7) 下使用。后文在厚层中先选壳实现它。由 Jensen、$\sigma_M(q)-\sigma_M(0)\ge0$、$J$ 溢出 $\Omega$ 的总量至多 $N_\partial$，有
$$
              \int_\Omega \sigma(J_*)\le\Psi(J)+1+ M N_\partial.
$$
再看[配分下界的配对 (1)](fill.md#配分下界)。把 $f$ 以同样的最近点规则延至全空间。$K$ 光滑后仍无散且支于 $\Omega$ 内。对 $J$ 的再次光滑化，在全空间有
$$
   \int_{\mathbb R^3} J_*\cdot\nabla f
                       =-\sum_x d_x(\rho_s*\rho_s*f)(x).
$$
限制回 $\Omega$，右侧与 $-\sum d_x f(x)$ 的误差至多 $C(s\sum |d|+N_\partial)$。这就核对了配对条件。代入[真实配分下界 (2)](fill.md#配分下界)，得
$$
        \log Z_{d,l}\ge -\Psi(J)
              -C t(s R^2+N_\partial)-C V r^{-1/40}.                \tag{8}
$$

## 两种亏量

合并 (5)、(8)，除去所占概率小于 $e^{-2r^{3-\epsilon}}$ 的资料，各剩余样本满足
$$
   \int_\Omega \sigma(k)-\Psi(J)
      +\left[N_{\mathcal U}\log 2-
                    C'\int_{\cup\mathcal U}(1+|k|)\right]_+
                           \le 3r^{3-\epsilon}.                     \tag{9}
$$
实际上对同一资料中每一件合格样本都能用 (8)。资料数的对数远小于 $r^{3-\epsilon}$。有
$$
             \|J-\rho_s*k\|_1\le C V(m/s+1/m).
$$
因跨块部分数目有界，其余每条箭的线段与所在块的均匀测度光滑后 $L^1$ 差为 $O(m/s)$。所以
$$
 \begin{aligned}
    \int_\Omega\sigma(J)&\le \int_\Omega\sigma(k)+C M V(m/s+1/m),\\
   \int_\Omega\int\rho_s(x-y)G(k(y),v(x))\,dy\,dx
         &\le \int_\Omega\sigma(k)-\Psi(J)+C M V(m/s+1/m).
 \end{aligned}
$$
第一行用 $\sigma_M$ 及 Jensen，第二行用 (6)；两行都可将 $\sigma(k)-\sigma(0)$ 在盒外补零。第一行减 (6) 就控制了 $\int_\Omega G(J,v)$，特别 $\int\sigma(k)-\Psi(J)\ge-C M V(m/s+1/m)$。结合 (9) 即得 (1)、(2)。又 $N_r\le N_{\mathcal U}+C B V/m$，由 (9) 方括号得 (3)。
