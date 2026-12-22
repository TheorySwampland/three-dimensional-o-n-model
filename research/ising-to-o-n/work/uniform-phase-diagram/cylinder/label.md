# 长柱闭环的标号质量是 Fleming–Viot 扩散

固定三维最近邻铁磁的有序点，$3\le N<\infty$。用[逐层删环](deletion.md)的零场柱、归一化 $p_C(t)$ 和 $\xi=N c_0/d_0$。偶周期截面积 $A=L^2$，先送两端至无穷，在格层 $\lfloor At\rfloor$ 取读数。沿使原层均值过程收敛的任一偶宽子列，$b$ 为[球面布朗运动](rotor.md)的系数，$\theta=N/2$。以下为研究证明，待复核。

## 定理

每条闭环 $C$ 独立取一个在 $[0,1]$ 均匀的标号 $U_C$，整条环共用同一标号。令 $\lambda$ 为该区间的均匀概率。则
$$
              \boxed{\qquad
                  \sum_C p_C(t)\,\delta_{U_C}
                    \quad\Longrightarrow\quad \xi\lambda+\mathcal X_t .
                       \qquad}                                       \tag{1}
$$
$\mathcal X$ 是平稳的中性 Fleming–Viot 概率测度过程，亲本无关突变，基测度 $\theta\lambda$。确切地，对任意有限 Borel 分割，记各份的 $\lambda$ 质量为 $w_\alpha$，$\mathcal X$ 的相应质量向量 $y$ 为平稳 Wright–Fisher 扩散，边缘 $\operatorname{Dirichlet}(\theta w_\alpha)$，生成元为
$$
          \mathcal L_w=4b\left[
          \sum_{\alpha,\gamma}y_\alpha(\delta_{\alpha\gamma}-y_\gamma)
                      \partial_{\alpha\gamma}
                  +\theta\sum_\alpha(w_\alpha-y_\alpha)\partial_\alpha
                             \right].                                \tag{2}
$$
忽略零质量份。时间速度为[常用归一化式 (40)](https://arxiv.org/pdf/1607.02896#page=29)的 $8b$ 倍。下面用多项式直接识别，不依赖一个另行给出的测度过程极限定理。

(1) 对每组有限时刻成立，包括时刻随 $L$ 收敛的情形。还对每个有限分割在局部 $L^p(dt)$ 中依分布成立，$1\le p<\infty$。极限有弱连续版本。这里不主张阶梯过程在一致拓扑下紧。任一固定时刻，原子质量降序排列为 $\mathrm{PD}(0,\theta)$，占用的总量为一，剩余的 $\xi\lambda$ 来自微观环。不同时间的原子标号记录同一条环。

## 一　按相同环的关系展开

固定分割，记左边第 $\alpha$ 份为 $Y^L_\alpha$。计算 $\mathbb E\prod_{i=1}^s Y^L_{\alpha_i}(s_i)$，允许相同时刻。将指标按所用的环相同分成块。只保留每块颜色 $\alpha_i$ 恒定的分拆 $\mathcal P$。在块 $B$ 中指定一个代表 $i_B$，例如最小指标，用 $s_{i_B}$ 选环。其余出现给该环的额外长度。于是极限矩由下式求和得到，
$$
        \sum_{\mathcal P}
          \left(\prod_{B\in\mathcal P} w_{\alpha_{i_B}}\right)
             \lim_L\eta_{|\mathcal P|}
                   \prod_{B\in\mathcal P}
                         \prod_{i\in B\setminus\{i_B\}}x_B(s_i).      \tag{3}
$$
这里 $\eta$ 是[式 (1)](deletion.md#标记与读数)的按副本权选取不同环。按[联合矩 (3)](simplex.md#二公式)，任一被置零的坐标只可能来自单元素块，给因子 $\xi w_{\alpha_i}$。任意多个这样的单元素块都可出现，恰等于先从乘积中取若干个确定项 $\xi w_{\alpha_i}$。故只须识别其余的项，也就是 (3) 中只取各块全部入选的 $\mathcal M_{|\mathcal P|}$。

## 二　把颜色分细

先对 (2) 按多项式矩阵指数及 Dirichlet 单时刻矩定义多时刻矩。对任意 $K$，暂将基概率分成 $K$ 个等份，再把它们合成所需的颜色，第 $\alpha$ 色包含 $K_\alpha$ 份，$K_\alpha/K\to w_\alpha$。公式 (2) 作用在合并后的多项式上恰为这些合并参数的同一算子，单时刻矩也一致。故合并的矩收敛到所需的矩。

另一方面，把颜色质量展开为小份之和，按用到同一小份分块。对有 $k$ 块的分拆，设其中第 $\alpha$ 色有 $k_\alpha$ 块。指定互异小份有
$$
               \prod_\alpha K_\alpha^{\underline{k_\alpha}}
                   \sim K^k\prod_\alpha w_\alpha^{k_\alpha}
$$
种，上标表示下降阶乘。各指定小份的联合算子正是[辅助算子 (1)](simplex.md#一辅助算子)的 $x$ 部分，每份参数 $\epsilon=\theta/K$，只要将总参数 $D/2$ 保持在 $\theta$，余下部分参数取 $\theta-k\epsilon$。单时刻边缘也由这些参数给出。

将这 $k$ 个坐标的多时刻乘积矩乘以 $K^k$ 后取极限，得到[式 (2)](simplex.md#一辅助算子)的 $\mathcal M_k$，额外长度为各块除代表外的乘积。确实在只用 $x$ 时，可以把余下部分的参数当作独立变量 $\theta'$，即把 $D/2$ 改为 $\theta'+\sum_i\epsilon_i$。同一解析性及理想论证给出除以 $\prod_i\epsilon_i$ 后的矩仍在 $(0,\theta)$ 连续。因此 $\theta'=\theta-k\epsilon$ 或 $\theta'=\theta$ 有相同极限。合并组合数即得 (3) 中待识别的部分。

## 三　概率律与时间收敛

各层总量有一致的任意阶矩，且趋于 $1+\xi$。每组有限时刻的极限被所求各矩唯一决定。由 (3) 减去确定项后，单时刻正是 Dirichlet 分布，故同组各时刻均在概率单纯形中。所有多时刻矩恰由 (2) 递推，故在此实现上有相应的 Markov 性，先对多项式再由逼近及单调类即得。单时刻 Dirichlet 律在单纯形上满支撑，矩阵指数在多项式上的正性与一致范数收缩也随之成立。四阶增量矩为 $O(|t-s|^2)$，因为把 $(y_\alpha-y_\alpha(s))^4$ 视为从给定初值出发的测试，零阶与一阶时间系数均为零，余项在四次多项式空间一致。故可取连续版本。

测度层面，先在任意有限时刻按总量紧性取聚点。对连续测试用简单函数一致逼近，得到联合测度律的唯一性。减去 $\xi\lambda$ 后对所有非负连续测试仍非负，可先用分割逼近再取可数稠密集。因标号独立均匀，极限均值为 $\lambda$，任意固定 Borel 分割的评价都可在一次均值中用连续函数逼近，故上面的有限分割律适用。取可数稠密时间和可数细化的二进分割，分割质量有共同连续版本。连续函数的分段常数逼近误差由总质量一控制，所以各时刻测度有共同的弱连续延拓。单时刻原子叙述也可直接用[单层分拆](deletion.md#二每层的剩余平方)，给前若干大项独立标号后，尾部条件方差由尾部最大项乘总量控制。

最后在任一紧时间段，有限分割的层读数对 $|t-s|\le\delta$ 的 $p$ 阶增量矩上确界，在先送 $L$ 再送 $\delta\downarrow0$ 时趋零。否则取违反的时刻对子列趋于同一时刻，与允许移动时刻的联合极限及一致矩界矛盾。将过程换为固定细网左端点的阶梯值，积分误差由该上界控制，固定网格用有限维收敛，再令网宽趋零即可。

## 四　跨层同一闭环

由 (2) 对一次函数的作用，或由[单指定坐标](simplex.md#一辅助算子)直接计算，
$$
          \boxed{\quad
             \lim_L\mathbb E\sum_C p_C(t)p_C(s)
                   =\frac1{\theta+1}\exp(-4b\theta|t-s|).
                    \quad}                                           \tag{4}
$$
例如给每条环独立涂成概率 $w$ 的红色。两层红质量的协方差扣去 $w^2$ 乘两层总量的协方差，就等于 $w(1-w)$ 乘上式左边取极限前的值。总量的协方差趋零，极限红质量的方差为 $w(1-w)/(\theta+1)$，其中心化条件均值按所示指数衰减。这给出一个无色图上的 $b$ 的读数。此式把有序点长柱上环的持续时间与球面扩散联系起来，尚未比较不同温度的 $d_0$。
