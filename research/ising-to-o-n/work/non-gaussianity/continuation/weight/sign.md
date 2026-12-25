# 任意可积纪录上的异色大簇真交与共同振幅读数

**研究推导，待复核。** 取[零场、偶周期磁化率阈值、W 及可积二荷纪录](../report/README.md#模型与假设)，$3\le N<\infty$ 固定。沿[全部磁色及张量的共同极限](../report/recover.md#所用的联合极限)，$G$ 为磁核，$K$ 为二荷核，$1<\rho<3/2$。以下允许
$$
             K_0=K-2\alpha^2 G^2\ne0 .
$$
也不要求普通磁核为牛顿核。本页在这个范围给出[两色真交 (4)](../../reconnect/sign.md#正量的真交)的加强及[厚点集](../../thickness/point.md#三种取点)的多色版本。还将分开真正同点交量、点分裂交量及逃向小磁簇的二阶质量。

## 真交与点分裂

取固定非负光滑紧支窗 $v$，在所用开盒 $B$ 的闭包邻域等于一。给定所有轴的绝对值，逐轴独立取 [FK 开边和簇符号](../report/clusters.md)，第 $a$ 轴的簇按下式 $\mu_i^a$ 总质量递减编号，平局不用符号，空项补零。写 $C_i^a$ 为该簇，$u_x^a=\sqrt2|s_x^a|$。在有限图上读
$$
 \begin{aligned}
 \mu_i^a&=\frac{1}{R^3\sqrt{g_R}}\sum_{x\in C_i^a}
                  v(x/R)u_x^a\,\delta_{x/R},\\
 L_{ij}^{ab}&=\frac{1}{R^3 b_R}\sum_{x\in C_i^a\cap C_j^b}
              v(x/R)^2u_x^a u_x^b\,\delta_{x/R},\qquad a<b.
 \end{aligned}
$$
以下先送偶周期体积，再送 $R$。取所有这些正测度各固定编号的共同弱极限，仍用原记号。可同时保留全部簇符号及各轴磁场 $X_a$、无迹张量 $D_T$。令 $D_{ab}$ 的矩阵是 $(a,b),(b,a)$ 两处为一，其余为零，故其格点版本正是两份符号乘上 $L_{ij}^{ab}$ 求和，在 $B$ 内测试。

固定 $a<b$，书写中省略两轴，记 $\mu_i=\mu_i^a,\nu_j=\mu_j^b$。令 $\phi_{\epsilon,x}$ 为非负光滑紧支近似单位。对实光滑 $h$ 紧支于 $B$，令
$$
     M_{ij}(h)=\lim_{\epsilon\downarrow0}
       \alpha\int h(x)\mu_i(\phi_{\epsilon,x})\nu_j(\phi_{\epsilon,x})\,dx .
$$
此极限在 $L^2(\mathbb P;\ell^2_{ij})$ 中成立，各 $M_{ij}$ 也是正测度。最重要的比较是
$$
 \boxed{\begin{aligned}
   \mathbb E\sum_{ij} M_{ij}(h)^2
       &= \mathbb E\sum_{ij} L_{ij}(h)M_{ij}(h)
           =\alpha^2 (h,h)_{G^2},\\
   \mathbb E\sum_{ij} L_{ij}(h)^2
       &=\alpha^2 (h,h)_{G^2}+\mathbb E\sum_{ij}(L_{ij}(h)-M_{ij}(h))^2\\
       &\le \tfrac12(h,h)_K .
 \end{aligned}}                                                       \tag{1}
$$
这里 $(h,h)_J=\iint h(x)J(x-y)h(y)\,dx\,dy$。全图的真交二阶质量趋于 $\tfrac12(h,h)_K$。因此对非负非零 $h$，**至少一半**的这份质量由两侧均为非零磁簇的固定编号极限承载，用到 $K\le4\alpha^2 G^2$。特别可取固定 $\delta>0$，使两份磁质量及同点交量 $L_{ij}(h)$ 都大于 $\delta$ 的格点簇对存在概率有正下界。

证明时，条件符号正交给出有限图的总平方和均值等于物理二阶矩。其全部固定阶矩由条件 Jensen 和原场高阶矩界控制。这也给出了逐编号紧性和固定阶矩收敛。取极限后符号仍独立公平，与无符号测度及对角张量资料独立。[小质量尾 (1)](../report/clusters.md#小质量部分的统一幂界)给出
$$
              X_a(f)=\sum_i\sigma_i\mu_i(f),\qquad
              X_b(g)=\sum_j\tau_j\nu_j(g)
$$
于盒内全部固定光滑测试下均方成立。故两磁场平滑后相乘再积分，其符号系数就是定义 $M$ 时的近似式。乘积极限 $Q_{ab}(h)=\alpha\int h X_a X_b$ 在二阶范数下存在，因为两轴独立高斯且 $G^2$ 局部可积。符号正交得所述 $\ell^2$ 收敛。可数稠密测试取共同几乎处处子列，再以包住小盒的光滑正窗控制总质量，即得各正测度。若 $\mu_i$ 或 $\nu_j$ 的总质量为零，$M_{ij}$ 恒为零。

对任一固定编号，$D_{ab}(h)$ 在给定无符号资料后乘 $\sigma_i\tau_j$ 的条件均值为 $L_{ij}(h)$。这里无符号资料只包含上面保留的正测度与对角张量，恒等式从有限图以有界连续测试及一致可积性传递。故 $\mathbb E D_{ab}(h)Q_{ab}(h)=\mathbb E\sum L_{ij}(h)M_{ij}(h)$，再由[独立余项](../../frequency/residual.md#等式)得 (1)。严格说，若要把 $L_{ij}$ 只计在两份磁质量都非零的事件上，(1) 的两行同样成立，平方差项也取这个限制即可。上述存在概率由某对有限编号在极限中有正概率同时三项为正，再取开集下极限得到。这里没有断言余下至多一半的质量必消失。

实际上，令 $\mathcal A$ 为全部对角张量场生成的资料，则对实光滑紧支的 $h,k$ 有
$$
   \mathbb E\left[\sum_{ij}(L_{ij}(h)-M_{ij}(h))M_{ij}(k)
                              \mid \mathcal A\right]=0 .             \tag{1a}
$$
前面的符号投影把左边写成 $\mathbb E[E_{ab}(h) Q_{ab}(k)\mid\mathcal A]$，其中 $E_{ab}=D_{ab}-Q_{ab}$。在剩余张量律上作第 $a$ 轴反射，$E_{ab}$ 变号，全部对角剩余不变。剩余张量与磁场独立，故给定磁场及对角剩余，$E_{ab}$ 条件均值仍为零，得到 (1a)。这也允许按 $\mathcal A$ 选择有限个测试的有界随机线性组合。

## 一份共同的对角张量判别全部颜色

可以选一枚固定实对角无迹矩阵 $T=\operatorname{diag}(t_1,\ldots,t_N)$，使
$$
               0,\quad t_a,\quad t_a+t_b\ (a<b)
$$
全都互异。只须在迹零平面中避开有限个真超平面，因为各相应指示向量之差都不是常向量。下面构造只用 $D_T$ 的 Borel 集 $E_c$。几乎必然同时有
$$
 \boxed{\begin{array}{c|c}
   \text{测度在 }B\text{ 内的限制}&\text{集中集合}\\ \hline
   dx&E_0\\
   \mu_i^a&E_{t_a}\\
   M_{ij}^{ab}&E_{t_a+t_b}\\
   L_{ij}^{ab}\ \text{在两份磁质量都正时}&E_{t_a+t_b}.
 \end{array}}                                                        \tag{2}
$$
各集合互不相交，非零 $c$ 的集合有 Hausdorff 维数严格小于三。上表指各测度给相应集合的补集零质量，允许拓扑支撑重合。特别是真交测度虽在格上逐点取自两块，却在极限中与两块的磁质量都互相奇异。

### 不规则磁核的壳选择

记 $g_j=G(2^{-j})$，选 $\rho<\theta<3/2$，令
$$
       \mathcal J=\{j\ge1:g_l\le 2^{\theta(l-j)}g_j\text{ 对每个 }l\ge j\}.
$$
由 $g_j\lesssim 2^{\rho j}$，尾上 $g_j2^{-\theta j}$ 总达到最大值，故 $\mathcal J$ 无界。对每个 $n\in\mathcal J$，有 $m_n=|\mathcal J\cap[1,n]|\ge(1-\rho/\theta)n-O(1)$。确实从 $j=1$ 开始，合格则走一步，遇不合格时跳到最早满足 $g_l>2^{\theta(l-j)}g_j$ 的位置，不会越过 $n$，因为 $n$ 后的折算值不超过 $n$ 处。跳跃总长度至多 $\theta^{-1}\log_2(g_n/g_1)$，用到 $g_j$ 不减。

取非负光滑概率母窗，支在 $1/2<|y|<1$。其在中心 $x$、半径 $2^{-j}$ 的缩放写作 $\eta_{j,x}$。在 $j\in\mathcal J$ 上置
$$
       c_j=\int\eta_{j,x}(y)G(y-x)\,dy\asymp g_j,\qquad
       W_{n,x}=\sum_{j\le n,\ j\in\mathcal J} \eta_{j,x}/c_j .
$$
令 $n_d\in\mathcal J$ 递增且 $n_d\ge d^2$，定义
$$
       E_c=\left\{x:\ \lim_{d\to\infty}
           \frac{D_T(W_{n_d,x})}{\alpha m_{n_d}}=c\right\}.
$$
可用平滑测试平移的连续版本。对合格 $j$，
$$
        \int_{|u|\le 4\cdot2^{-j}}G(u)^2du\lesssim 2^{-3j}g_j^2
$$
由向内包络及 $2\theta<3$。又 $g_i/g_j\le 2^{i-j}$ 对 $i\le j$，因 $rG(r)$ 不增。因此两壳 $i<j$ 间以 $G^2$ 作核、各用权 $\eta/c$ 的积分至多 $C2^{i-j}$，相邻时用局部积分界，其余时用距离。单壳自身为 $O(1)$。这给 $D_T(W_{n,x})$ 方差 $O(m_n)$，立即得 (2) 首行。

### 带正磁腿的取点

令 $P$ 是轴集合 $\{a\}$ 或 $\{a,b\}$，每一轴取外窗 $v$，其势 $p=G*v$ 在盒上光滑且有正下界。对应的随机正测度分别取
$$
  \sum_i \mu_i^a(1)\mu_i^a(dx),\qquad
  \sum_{ij}\mu_i^a(1)\mu_j^b(1)L_{ij}^{ab}(dx)
$$
其中 $\mu_i^a(1)$ 是总质量，正好对应磁窗 $v$。在第二式把 $L$ 换成 $M$ 也可。对上述任一测度 $\Pi_P$、非负光滑紧支于 $B$ 的 $h$，以及至多二次的对角张量多项式 $F$，有
$$
 \mathbb E\int h(x) F\,\Pi_P(dx)
  =\alpha^{|P|-1}\int h(x)
       \mathbb E\left[F\prod_{a\in P} X_a(x)X_a(v)\right]dx .          \tag{3}
$$
右边的点槽按高斯配对积分，$F$ 中用 $D_T=\alpha\sum_a t_a{:X_a^2:}/2+E_T$。确实按符号投影两边的外腿即得磁点或 $D_{ab}$ 与外腿的期望，$X_a(v)$ 的表示由总质量给出。$D_{ab}$ 中的余项在第 $a$ 轴反射下变号，给定全部对角余项时条件均值为零，又与磁场独立，故可去掉。式 (3) 也适用于 $F$ 的平滑测试随 $x$ 平移，先固定各半径用有限和逼近，再以各测试的导数矩界取极限。

令 $w_j=\eta_{j,x}/c_j$。以 (3) 的零阶密度为分母，每个轴的一次缩并贡献 $\alpha t_a(1+O(2^{-j}))$，因为 $\int G(x-y)w_j(y)p(y)dy=p(x)+O(2^{-j})$。两壳 $i<j$ 的二次缩并中，真空项是 $O(2^{i-j})$。两轴各用一次时乘上各自一次项。同一轴用两次时有两个次序，略去系数 $\alpha^2t_a^2$ 后，先从 $x$ 到细壳 $j$ 再到粗壳 $i$ 的项为
$$
 \frac{\iint G(x-z)w_j(z)G(z-y)w_i(y)p(y)\,dz\,dy}{p(x)}
                    =1+O(2^{i-j}+2^{-i}) .
$$
两壳相邻时只需一致有界。分离时以 $G(x-y)$ 替 $G(z-y)$，误差由 $|\nabla G|\lesssim 2^i g_i$ 控制，后者由正 Yukawa 混合对指数留一半及合格 $i$ 的内尺度比较得到。反次序的项至多 $C g_i/g_j$。相邻与同壳情形可用 $\sup_y (G*\eta_{i,x})(y)\lesssim g_i$ 及相同的单壳估计。故
$$
 \mathbb E\int h(x)\left|
     \frac{D_T(W_{n,x})}{\alpha m_n}-\sum_{a\in P}t_a
                 \right|^2\Pi_P(dx)\lesssim_h m_n^{-1}.
$$
沿 $n_d$ 可和。对可数个内盒的覆盖窗求交，即得 (2) 余下各行。

### 上维数

核 $\sqrt{W_{n,x}}G\sqrt{W_{n,x}}$ 的 Hilbert–Schmidt 范数平方至多 $C m_n$，算子范数至多 $C$。事实上各壳支撑互不交，壳间块的 Hilbert–Schmidt 范数至多 $C2^{-|i-j|/2}$，用上面的两壳估计，再用行列和界。故[按永久式求和的指数估计](../../thickness/point.md#振幅场在对数多个尺度上的指数界)原样给
$\mathbb E\exp(sD_T(W_{n,x}))\le\exp(C s^2m_n)$ 对 $|s|$ 充分小成立。这里仅用算子及平方和两个界，且任意实对角无迹矩阵都是有限个平面差的线性组合。

对每个固定紧盒，$n=n_d$，每一固定 $c\ne0$ 的阈值 $|\alpha c|m_n/2$ 在任意固定点被超过的概率至多 $2e^{-c' n}$。由[同一空间覆盖](../../thickness/point.md#空间覆盖)，各阶 $p>3$ 的梯度上确界矩至多 $C_p2^{(p+3)n}$，因为单壳一、二阶导数乘相应的壳半径幂后仍有相同包络及一致矩界。取 $p>6$，几乎必然最终梯度小于 $2^{3n/2}$。用网距 $2^{-2n}$ 的胞，超过阈值的中心对应胞的 $s$ 维直径和期望至多 $C 2^{2(3-s)n}e^{-c'n}$。取 $s<3$ 充分接近三得到可和性，得所述维数结论。

## 缺口

(1) 把至多 $\tfrac12(h,h)_{K_0}$ 的二阶余量分成两种来源。一种是磁质量都正的簇对上真实交量与点分裂交量之差，另一种是未被这些簇对承载的真交二阶质量。即使只保留第一种，(2) 对两份交量给出同一集中集合，尚未证明二者相等。也没有排除给定这些正测度后取独立簇符号，混合起来恰好生成磁高斯场的可能。
