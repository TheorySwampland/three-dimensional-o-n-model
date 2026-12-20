# 全分量球面模型的非负动量占据数

取三维偶周期立方格 $\Lambda$，边长 $l\ge4$，点数 $V=l^3$。单位球面自旋的分量数为任意整数 $N\ge2$。记 $L$ 为非负格 Laplace 算子，$\lambda_q=\sum_{a=1}^3(2-2\cos q_a)$ 为其本征值。下面给出一个非负整数模型，参数为 $T>6\beta>0$。在 $l,T$ **任意共同趋于无穷**时，零动量的占据密度收敛到体磁化长度的平方。特别地，假如有重入，则非零动量部分与零动量部分的一个归一化协方差在某个固定逆温区间的积分必趋于正无穷。

问题背景见 [Peled–Spinka，§2.2](https://arxiv.org/pdf/1708.00058#page=6) 对点积随逆温度单调性的讨论。这里仅问磁化的正集是否为一个区间。下述占据数由局部球面积分的全纯系数直接定义，没有借用量子玻色体系的跳跃单调性。例如 [Miyao，定理 6.5 及例 8](https://arxiv.org/pdf/1507.05355#page=32) 的相应单调性要求各点排斥系数 $U_x=0$ 以及正定的单粒子能量矩阵，不能直接用于这里的固定总数限制和局部球面权。

## 两套自旋与全纯函数

取每点 $N$ 维复变量 $z_x$，令 $d\omega$ 为实单位球面的均匀概率。定义
$$
 \Psi_T(z)=\prod_{x\in\Lambda}\int e^{\sqrt T\,u\cdot z_x}\,d\omega(u),
 \qquad A=I-\frac{\beta}{2T} L,\quad a_q=1-\frac{\beta}{2T}\lambda_q .
$$
点积在指数中为双线性。按酉 Fourier 基 $z_x=V^{-1/2}\sum_q e^{iqx}w_q$ 展开
$$
 \Psi_T(z)=\sum_{\mathbf k} d_T(\mathbf k)
                    \prod_{q,b}(w_q^b)^{k_{qb}},
 \qquad n_q=\sum_{b=1}^N k_{qb},\qquad \mathbf k!=\prod_{q,b} k_{qb}! .
$$
用以下非负权归一化为概率，
$$
                     |d_T(\mathbf k)|^2\,\mathbf k!\prod_q a_q^{n_q}.
                                                                    \tag{1}
$$
系数 $d_T$ 与 $\beta$ 无关。各 $n_q$ 是非负整数。没有假设不同动量独立，也不要求 $n_q=n_{-q}$。

取每个 $w_q^b$ 是方差 $\mathbb E|w_q^b|^2=a_q$ 的独立圆对称复高斯。由整函数的角向 Parseval 等式再对半径积分，(1) 的权重和恰为 $\mathbb E|\Psi_T(z)|^2$。高斯积分给它的另一种表示
$$
 \mathcal Z_T=\int \exp\left\{T\sum_{x,y} A_{xy}u_x\cdot v_y\right\}
                          d\omega^\Lambda(u)d\omega^\Lambda(v).       \tag{2}
$$
这里 $u,v$ 都是实球面自旋，关键在于
$\mathbb E e^{c w +d\bar w}=e^{a c d}$。固定 $l,T$ 后两式对任意有界的正 $a_q$ 都成立，右侧以 $A$ 的谱表示读取，允许暂时单独改变一个 $a_q$ 而不保留实对称。此时右侧指数可以是复数，微分仍合法。左侧的一切阶矩有限，因为全部 $a_q$ 可以同时增大。表示 (2) 避开把 $N/2$ 当作整数个复颜色的要求。

回到给定 $\beta$。把奇子格上的 $u_x,v_x$ 对换，所得两层分别记为 $\sigma_x,\tau_x$。边指数恰为
$$
 (T-3\beta)\sum_x\sigma_x\cdot\tau_x+
 \frac{\beta}{2}\sum_{x\sim y}
          (\sigma_x\cdot\sigma_y+\tau_x\cdot\tau_y).                   \tag{3}
$$
无向边计一次。这一步用到偶周期。记 (2) 的期望为 $\langle\cdot\rangle$，(1) 的期望为 $\mathbb E$，$\bar u,\bar v$ 为各自整格平均。因 $a_0=1$，对 $a_0$ 微分给
$$
 \mathbb E\frac{(n_0)_{\underline j}}{(TV)^j}
           =\langle(\bar u\cdot\bar v)^j\rangle
                      \qquad(j=0,1,2,\ldots).                         \tag{4}
$$
左边是下降阶乘。特别地令 $U_{l,T}(\beta)=\mathbb E n_0/(TV)$，总有 $0<U_{l,T}\le1$。严格性由全纯展开中零模式的二次系数非零得到。

## 任意联合极限

若 $\beta$ 也随列趋于任意固定 $\beta_0>0$，则在 $T,l\to\infty$ 时有
$$
        \boxed{\quad n_0/(TV)\longrightarrow m_*(\beta_0)^2
                \quad\text{于每个有限阶 }L^p .\quad}                  \tag{5}
$$

先看 (3)。给定两层中除 $\tau_x$ 以外的自旋，$\tau_x$ 的条件律相对于 $(T-3\beta)\sigma_x$ 场的单点球面律有一致上下界，因为 $\beta$ 有界。因此
$\langle|\sigma_x-\tau_x|^2\rangle=O(1/T)$，由单轴积分可见。任一局部极限两层相等，并为 $\beta_0$ 零场 Gibbs 态。确实，给定一个固定窗外两层，先把竖边归一化成逐点独立的双自旋先验。每对的先验趋于相同方向的对角均匀律，其余权在固定窗上连续有界，窗外邻点在极限也两层相同，两份半强度便相加。极限平移不变且内部正交不变，故由[体磁化长度分类](../continuity/sphere.md)唯一。

再说明全盒均值与局部均值的比较。对 (3) 中的两层分别写格梯度平方，竖边是两层共同的单点先验，不改变空间镜面反射。只给第一层作高斯支配，对每个固定内坐标 $b$ 和空间零和实权 $f$ 得
$$
 \left\langle\Big|\sum_x f_x \sigma_x^b\Big|^2\right\rangle
          \le \frac2\beta\langle f,L^{-1} f\rangle .
$$
这与[周期盒高斯支配](../continuity/endpoint.md#周期盒的穿越)相同。具体地，把 $(\sigma,\tau)$ 视为单个 $2N$ 维格点变量，先验为归一化竖边权，横向键为它们的普通欧氏内积乘 $\beta/2$。反射时单点先验相同，跨镜边指数逐坐标幂展开保持正性，作位移时只取前 $N$ 个坐标。因 $f$ 零和无需反演零频。取边长 $r$ 的小盒平均减全盒平均，$l\ge 2r$，右侧至多 $C_\beta/r$。按 Fourier 和在 $0<|q|\le1/r$ 用 $|q|^{-2}$，其余用 $r^2$ 乘小盒权的平方和即得。

于是 $\bar\sigma$ 在均方下可换为同层小盒平均，误差平方至多 $C/r$。再由竖边集中，$\bar u,\bar v$ 均可作同一替换。先保持 $r$ 固定取局部极限，再令 $r\to\infty$。由遍历分解，每个分量上的小盒平均自旋长度均趋于 $m_*(\beta_0)$。故 $\bar u\cdot\bar v\to m_*(\beta_0)^2$ 依概率及各阶矩成立。由 (4) 和普通幂与下降阶乘的转换，(5) 成立。特别 $U_{l,T}$ 在正温紧区间上一致趋于 $m_*^2$，否则可选择违反一致收敛的温度收敛子列并用磁化连续性。


## 固定总数和参数无关的能量

可同时令占据模型是有限的、温度只作用在一个固定统计量上。取任意正偶数 $K$，令 $T=K/V$，现在把 $A$ 改为 $\exp(-\beta L/(2T))$，并在 (1) 中只保留 $\sum n_q=K$ 的项。得到
$$
 \mathbb P_{\beta,l,K}(\mathbf k)
 \ \propto\ \mathbf1_{\{\sum n_q=K\}}
  |d_1(\mathbf k)|^2\,\mathbf k!\,e^{-\beta H},
 \qquad H=\frac{V}{2K}\sum_q\lambda_q n_q .                            \tag{6}
$$
这里 $d_T(\mathbf k)=T^{K/2}d_1(\mathbf k)$，公共因子已经消去。能量 $0\le H\le6V$。每项权的计算只需有限次的实球面矩和离散 Fourier 变换。

令 $D=\sum_{xy}A_{xy}u_x\cdot v_y$。在 (2) 把 $A$ 乘公共变量再取 $K$ 次系数，得到 (6) 的权重和恰为
$$
                     \int D^K\,d\omega^\Lambda(u)d\omega^\Lambda(v)/K! .
$$
虽然 $D$ 可为负，此处的幂次总是偶数。固定 $l$ 先令 $K\to\infty$，有
$$
 \frac{n_0}{K}\longrightarrow
       \left|V^{-1}\sum_x s_x\right|^2
      \quad\text{依分布及所有矩},                                      \tag{7}
$$
右侧按原来的单层周期盒、逆温度 $\beta$ 取样。还可同时读出
$$
 H\ \longrightarrow
      \frac12\sum_{x\sim y}|s_x-s_y|^2
      \quad\text{依分布及所有矩}.                                     \tag{8}
$$

给出联合证明。取固定非负整数 $j$ 和固定实数 $w$，求
$\mathbb E[(n_0)_{\underline j} e^{-wH}]/(K)_{\underline j}$。
将 $A$ 中的 $\beta$ 换成 $\beta+w$ 得 $A_w,D_w$，再对零模本征值微分 $j$ 次，结果为
$$
 \frac{\int (V\bar u\cdot\bar v)^j D_w^{K-j}\,d\omega^\Lambda(u)d\omega^\Lambda(v)}
      {\int D^K\,d\omega^\Lambda(u)d\omega^\Lambda(v)} .
$$
写 $D_*= \sum_x u_x\cdot v_x$。固定 $l$，按 $|D_*|^K$ 增权归一后，$u$ 仍为独立均匀，且 $v$ 集中于 $u$ 和 $-u$ 两种全局选择。因为给定 $u$ 时，所有 $u_x\cdot v_x$ 的条件律均为相同的单轴独立律，和的绝对值最大为 $V$，只在全部同号且绝对值为一时取得。将 $v$ 共同反号可只算 $D_*\ge0$。在 $D_*\ge V/2$ 上一致有
$$
 \left(\frac{D_w}{D_*}\right)^K
 =\exp\left\{-\frac{(\beta+w)V}{2D_*}
                \sum_{xy} L_{xy}u_x\cdot v_y+O_{l,\beta,w}(K^{-1})\right\}.
$$
$0\le D_*<V/2$ 部分的原始积分相对于 $\int |D_*|^K$ 指数小，因为 $D_w-D_*=O_{l,\beta,w}(1/K)$，而 $D_*\ge3V/4$ 具有固定正概率。因此极限给出单层 Gibbs 下的
$$
 \mathbb E_{\beta,l}\left[
  \left|V^{-1}\sum_x s_x\right|^{2j}
       \exp\left(-\tfrac w2\sum_{x\sim y}|s_x-s_y|^2\right)\right].
$$
两变量在共同紧区间内，故得到 (7)–(8) 的联合收敛。这个证明的极限次序与 (5) 不同。


## 重入的协方差判据

写 $U=\mathbb E_{\beta,l,K}n_0/K>0$。由 (6) 直接有
$$
       -\partial_\beta\log U
       =\frac{\operatorname{Cov}_{\beta,l,K}(n_0,H)}
                    {\mathbb E_{\beta,l,K} n_0}.                    \tag{9}
$$
若 $0<a<b$ 且 $m_*(a)>0=m_*(b)$，则
$$
 \boxed{\qquad
  \lim_{l\to\infty}\lim_{K\to\infty}
   \int_a^b
       \frac{\operatorname{Cov}_{\beta,l,K}(n_0,H)}
                    {\mathbb E_{\beta,l,K} n_0}\,d\beta=+\infty .
 \qquad}                                                              \tag{10}
$$
先积分得到 $\log U(a)-\log U(b)$，再用 (7) 及单层全盒平均的极限，后者同 (5) 的小盒比较。未交换温度微分和热力学极限。因此只要能把该积分从上方压住，甚至只在依次取极限的某些子列上压住，就能排除重入。相同结论在 (1) 的任意共同极限下也成立，只需把 $H$ 换成 $\sum_q\lambda_q n_q/(2T-\beta\lambda_q)$。

固定总数模型中的协方差还可以写成
$$
 \operatorname{Cov}(n_0,H)=
 -\frac{V}{2K}\sum_{q\ne0}\lambda_q
              \sum_{p\ne0}\operatorname{Cov}(n_p,n_q).
$$
例如每个非零动量的内和非负就足够。所有 $n_q$ 的和固定只说明每行包括零模在内的和为零，并不自动给出这一项。此处尚未证明 (10) 左侧有界。


## 宏观零模事件的精确代价

回到 (1)，取 $0<r<1$。记单层体压强为 $p_\beta(h)$，外场沿固定单位轴。设
$$
 I_\beta(r)=\sup_{h\ge0}\{hr-p_\beta(h)+p_\beta(0)\}.
$$
在 $l,T$ 任意共同趋于无穷时，
$$
 \boxed{\qquad
  -\frac1V\log\Pr_{\beta,l,T}\{n_0\ge TVr^2\}
        \longrightarrow I_\beta(r).
 \qquad}                                                             \tag{11}
$$
因而 $I_\beta(r)=0$ 当且仅当 $r\le m_*(\beta)$。以下证明不依赖 $p_\beta(h)$ 在正轴上的解析性。

先看单层自旋平均的长度 $R_l$。在 $h>0$，由[正场平移不变态唯一性](../continuity/face.md)，$p_\beta(h)$ 对 $h$ 可微。导数严格递增。事实上在任一固定有界场区间内，周期盒中沿场方向的总和方差至少为常数乘 $V$。给定一个奇偶子格，另一子格各点条件独立，且单点条件密度相对于球面概率有共同正下界。此一致强凸性传到极限。导数在零点的右极限为 $m=m_*(\beta)$，无穷处趋一，后者直接由单点条件律。于是每个 $m<r<1$ 都有唯一 $h_\beta(r)>0$ 使 $p_\beta'(h_\beta(r))=r$，同时 $I_\beta'(r)=h_\beta(r)$。在 $r\le m$ 处可取最优场 $h_\beta(r)=0$。

对 $m<r<1$，有
$$
       \lim_{l\to\infty}V^{-1}\log\Pr(R_l\ge r)=-I_\beta(r).
$$
上界取单位球面的有限方向网和指数矩，再缩小网距。下界在 $r'>r$ 处加 $h_\beta(r')$ 的场，该方向平均在倾斜后集中到 $r'$，由压强可微及两侧指数矩可见。还原权重后令 $r'\downarrow r$ 即得。对 $r\le m$，同样的下界趋到零。对 $r=1$ 可约定 $I_\beta(1)=+\infty$，这是因为 $p_\beta(h)\le3\beta+\log\int e^{h u^1}d\omega(u)$，最后一项减 $h$ 趋于负无穷。

比较 (3) 与先按原周期 Gibbs 律选 $\sigma$、再按独立竖边核选 $\tau$ 的联合参考。两个未归一权之比的对数绝对值至多 $C_\beta\sum_x|\sigma_x-\tau_x|$，其中先移除与自旋无关的常数。竖边核下 $\mathbb E e^{C_\beta|\sigma_x-\tau_x|}=1+O_\beta(T^{-1/2})$，所以 $\sigma$ 在 (3) 中的边缘相对原周期律的对数密度比一致为 $O_\beta(V/\sqrt T)$。此外任意固定 $\epsilon>0$ 下，
$$
 \lim_{l,T\to\infty}\frac1V\log
 \Pr\left(\sum_x|\sigma_x-\tau_x|\ge\epsilon V\right)=-\infty .
$$
先用任意固定的大实参数作指数矩估计，送 $l,T$ 到无穷再放大参数即可。因此 $|\bar u\cdot\bar v|$ 与 $|\bar\sigma|^2$ 在上述指数尺度等价。


### 从下降阶乘返回尾概率

固定 $s>0$，取偶整数 $j/V\to s$，记 $F_j(n)=(n)_{\underline j}/(TV)^j$。由 (4) 和上面的比较，
$$
 \frac1V\log \mathbb E F_j(n_0)
 \longrightarrow
 B_\beta(s)=\max_{0<r<1}\{2s\log r-I_\beta(r)\}.                       \tag{12}
$$
确实右侧的下界可只读任意一次尾事件。上界在 $[0,1]$ 分有限小区间，以各自左端的尾概率乘右端的幂，再令网距趋零。$j$ 偶数保证 (4) 右侧可以取绝对值。唯一最大点 $r_s\in(m,1)$ 由 $r_s h_\beta(r_s)=2s$ 决定，所以 $B_\beta'(s)=2\log r_s$。

按 $F_j(n_0)$ 倾斜 (1) 后，$n_0/(TV)$ 依概率趋于 $r_s^2$。给出直接论证。若 $x>r_s^2$，取正偶整数 $d/V\to\delta>0$，则在 $n\ge TVx$ 处
$$
 F_{j+d}(n)\ge F_j(n)\big[x-(j+d)/(TV)\big]^d.
$$
倾斜后该尾概率的对数除以 $V$，上极限不超过 $B_\beta(s+\delta)-B_\beta(s)-\delta\log x$，小 $\delta$ 时严格负。若 $0<x<r_s^2$，在 $n\le TVx$ 处用 $F_j(n)\le x^d F_{j-d}(n)$，取 $\delta<s$，得另一侧。

现在固定 $r>m$，置 $s=r h_\beta(r)/2$。在 $n\ge TVr^2$ 上，$F_j(n)\ge[r^2-j/(TV)]^j$，用 (12) 得 (11) 所需的概率上界。下界则先取 $r'>r$，用 $s'=r'h_\beta(r')/2$ 的阶乘倾斜，保留 $r^2\le n/(TV)\le (r')^2+\epsilon$。以 $[(r')^2+\epsilon]^j$ 控制该事件上的倾斜因子，令 $\epsilon\downarrow0$ 再令 $r'\downarrow r$。对 $r\le m$ 同样先从 $r'>m$ 得下界，证毕。


## 固定磁化长度后的能量差

记每点近邻能量读数为 $e(\beta,h)=\partial_\beta p_\beta(h)$，按原指数的正号计。以
$$
 H_\beta=\sum_q\frac{\lambda_q n_q}{2T-\beta\lambda_q},
 \qquad E_r=\{n_0\ge TVr^2\}
$$
表示 (1) 中的统计量及事件。则
$$
 \boxed{\quad
 \lim_{l,T\to\infty}
 \frac{\mathbb E[H_\beta\mid E_r]-\mathbb E H_\beta}{V}
      = e(\beta,0)-e(\beta,h_\beta(r)).
 \quad}                                                              \tag{13}
$$
特别地，若 $m_*(a)>0=m_*(b)$，则**每个** $0<r<m_*(a)$ 均满足
$$
 \int_a^b [e(\beta,0)-e(\beta,h_\beta(r))]\,d\beta
      = I_b(r)>0 .                                                     \tag{14}
$$
这只要求在热力学极限检验每点能量差，容许不随体积线性增长的误差。其逆否方向给一个充分条件。对每段 $[a,b]$ 且 $m_*(a)>0$，只需找一个 $0<r<m_*(a)$ 使 (14) 的积分不正，就能推出 $m_*(b)>0$。

证明时由[正场唯一性](../continuity/face.md)及[零场分类](../continuity/sphere.md)，上述 $e$ 在 $\beta>0,h\ge0$ 上连续。零场各方向的能量相同，所以 $h\downarrow0$ 没有歧义。固定 $r<1$，最优场在正温紧区间一致有界，随 $\beta$ 连续。用两个参数处各自的最优场夹差商可得
$$
           \partial_\beta I_\beta(r)
                 =e(\beta,0)-e(\beta,h_\beta(r)).
$$
这已经证明 (14)。

说明从 (11) 传导数所需的控制。以 $\mathcal Z_{T,E}$ 记 (1) 在事件 $E$ 上的未归一和，$E$ 取全空间或 $E_r$。写 $\Phi_N(t)=\int e^{t u^1}\,d\omega(u)$。上面的竖边核比较给
$$
 \frac1V\log\mathcal Z_T-\log\Phi_N(T)\to p_\beta(0)-3\beta,
$$
因为 $\log\Phi_N(T-3\beta)-\log\Phi_N(T)\to-3\beta$。对 $E_r$ 的相同量极限再减去 $I_\beta(r)$。

对 $M=\sum n_q$，在 (2) 将全部 $a_q$ 乘以 $\exp(1)$，因 $\|A\|\le1$，得
$\sum_{\mathbf k}\text{权重}(\mathbf k)e^M\le\exp(\exp(1)TV)$。
两个 $\mathcal Z_{T,E}$ 均随 $\beta$ 不增，因此在任意固定的正温紧区间上可以用右端点的极限公式作下界。由 Jensen，$\mathbb E[M\mid E]\le C TV$ 一致成立。故
$$
 \frac1V\partial_\beta^2\log\mathcal Z_{T,E}
   =\frac1V\operatorname{Var}(H_\beta\mid E)
     -\frac1V\mathbb E\left[\left.
        \sum_q\frac{\lambda_q^2 n_q}{(2T-\beta\lambda_q)^2}\right| E\right]
   \ge -C/T .
$$
补上 $C\beta^2/(2T)$ 后是凸函数，逐点极限可微，故一阶导数收敛。两式相减给 (13)。这还说明任意重入都迫使宏观高零模事件与较大的非零模能量同现，且在某个开温区内有严格的每点增量。


## 只需控制小正场的能量损失

实际上可在**同一场强**下得到发散判据。记
$$
 M_\beta(h)=\partial_h p_\beta(h),\qquad
 U_\beta(h)=\frac{p_\beta(h)-p_\beta(0)}h .
$$
[正场的纵横方差比较](../os/vector/trade.md#正场方向没有磁化跳跃)给 $p_\beta(h)$ 关于 $h^2$ 凹。具体地，有限周期图的同轴协方差绝对值由横向核支配，求和并用 Ward 行和即为 $hM_\beta'(h)\le M_\beta(h)$ 的有限图形式，凹性可直接传到极限。于是
$$
                 \tfrac12 M_\beta(h)\le U_\beta(h)\le M_\beta(h).
$$
令 $w:(0,1]\to(0,\infty)$ 连续不减，$\int_0^1 du/w(u)=\infty$，且对 $0<u\le1/2$ 有 $w(2u)\le C_w w(u)$。若 $m_*(a)>0=m_*(b)$，则
$$
 \boxed{\qquad
 \lim_{h\downarrow0}\int_a^b
   \frac{[e(\beta,0)-e(\beta,h)]_+}{h\,w(M_\beta(h))}\,d\beta=+\infty .
 \qquad}                                                              \tag{15}
$$
确实对 $\int_{U_\beta(h)}^1 du/w(u)$ 关于 $\beta$ 求导，导数等于
$[e(\beta,0)-e(\beta,h)]/(h w(U_\beta(h)))$。取正部后至多为 (15) 的被积函数乘 $C_w$。而原函数在 $a$ 的值保持有界，在 $b$ 趋正无穷。证毕。

可取 $w(u)=u(1+\log(1/u))$。因此不必证明任一温度的完整两键正关联，甚至允许加场**降低**能量读数。只要该损失不超过
$$
 C(\beta)\,h M_\beta(h)\,[1+\log(1/M_\beta(h))]
$$
且 $C$ 在正温轴局部可积，就排除重入。也只需沿一列小场使 (15) 积分有界。若 $b$ 是某个有序开区间的有限右端点，则对其中任意 $a<b$ 都有 (15)。在 $w(u)=u$ 时，任一闭子区间上若 $m_*$ 有正下界，保留差的符号并用 $U_\beta(h)$ 代替 $M_\beta(h)$，对应积分则精确趋于两端磁化的对数差。这些条件尚未在所有 $N\ge3$ 得证。


## 条件零模以外的全频谱

(13) 还可加强成频谱的集中结论。设 $m_*(\beta)<r<1$，令 $\rho_{\beta,h}$ 为正场平移不变态在**未中心化**点积二点上的 Bochner 谱测度，取 $h=h_\beta(r)$。在 (1) 中条件于 $E_r$，则
$$
 \boxed{\qquad
       \frac1{TV}\sum_q n_q\delta_q
                  \ \longrightarrow\ \rho_{\beta,h}
         \qquad\text{弱收敛，依概率成立} .
 \qquad}                                                              \tag{16}
$$
每个实连续测试偏离任意固定正量的概率都按 $V$ 指数小。特别地，新频谱的零点原子恰为 $r^2$，由正场态的平移遍历性即得。由 (11) 且 $I_\beta$ 在 $r>m_*(\beta)$ 严格递增，条件下 $n_0/(TV)$ 也以该速度集中在 $r^2$。所以去掉零模后仍有到相应去原子谱的弱收敛。

**证明。** 固定实三角多项式 $f$，令 $f_{\rm e}(q)=(f(q)+f(-q))/2$，相应实对称有限程卷积核为 $B$。计算占据测试在指数参数 $tV$ 下的条件矩母函数，相当于把各谱参数 $a_q$ 改成 $a_q\exp(t f(q)/T)$。记此时 (1) 在 $E_r$ 上的未归一和为 $Z_E(t)$。在 (2) 的双自旋指数中，所加项为
$$
       t\sum_{xy} B_{xy}u_x\cdot v_y
        +\mathrm i\,\text{实数}+O_{\beta,f,t}(V/T),
$$
因为谱参数的一阶展开在算子范数下有一致余项。奇部分只贡献虚数。单独取该和的绝对值来估计，不把有虚数的双自旋权当概率。

置 $s=rh/2>0$，取 $j$ 偶且 $j/V\to s$。按 (4) 的未归一版本对改后零模求导，在 $E_r$ 上用 $F_j(n_0)\ge[r^2-j/(TV)]^j$。得到
$$
 \begin{aligned}
 [r^2-j/(TV)]^j Z_E(t)
 \le {}& \mathcal Z_T\exp\{tj f(0)/T+O_{\beta,f,t}(V/T)\}\\
 &\cdot
 \left\langle |\bar u\cdot\bar v|^j
           \exp\left(t\sum_{xy}B_{xy}u_x\cdot v_y\right)\right\rangle .
 \end{aligned}
$$
括号仍为原双自旋期望。记 $R=|\bar\sigma|$。对 $z\ge0$，
$$
                  2s\log(z/r)\le h(z-r)
$$
来自对数的切线。在双层均值差很小时可取 $z=\sqrt{|\bar u\cdot\bar v|}$，与 $R$ 的差一致很小。更确切地，取 $h_j=2j/(Vr)$ 作同一切线，可把 $j\log(|\bar u\cdot\bar v|/r^2)$ 直接换成上界 $V h_j(z-r)$。在 $\sum_x|\sigma_x-\tau_x|\le\epsilon V$ 时，$|z-R|\le C\sqrt\epsilon$，且卷积项换到同一个 $\sigma$ 上的误差至多 $C_f\epsilon V$。其补事件由 (11) 证明中竖边估计可略，因其余指数均为 $O(V)$ 的上界。


记 $P(t,h)$ 为单层在原 $\beta$、齐次场 $h$ 外加指数 $t\sum B_{xy}s_x\cdot s_y$ 后的每点压强，双和按矩阵乘积计。用球面有限方向网替代 $VhR$，所有方向的压强相同。由单层边缘比较，缩小网距并令 $\epsilon\downarrow0$，得到
$$
 \limsup_{l,T\to\infty} V^{-1}\log\frac{Z_E(t)}{\mathcal Z_T}
              \le P(t,h)-p_\beta(0)-hr .
$$
$t=0$ 时由 (11) 恰为等号，故
$$
 \limsup_{l,T\to\infty} V^{-1}\log\frac{Z_E(t)}{Z_E(0)}
              \le P(t,h)-P(0,h) .                                    \tag{17}
$$
右侧在零点可微，导数为 $\rho_{\beta,h}(f_{\rm e})=\rho_{\beta,h}(f)$。事实上 $t$ 趋零时修改后压强的支撑斜率可由相应平移不变 Gibbs 态的有限窗能量读取，所有聚点都是同一个未修改的正场态。亦可在周期图上以两侧割线夹住导数再取极限。不需要 $B$ 的非负性或修改模型的唯一性。对 (17) 取两种符号的小 $t$ 并用指数 Markov 界，便得三角多项式读数的指数集中。取 $f=1$ 可同时控制总质量，故可一致逼近任意实连续测试，完成 (16)。

同理在不加条件时，直接在 (2) 取绝对值并用 $h=0$ 的竖边比较，省掉阶乘及切线步骤，给出到零场周期态点积谱的指数集中。此时零场所有平移不变态的点积读数仍相同。这个无条件结论只针对连续测试，不能把单个零点指示函数代入。


## 重入要求非零频谱反向移动

记 $\rho_{\beta,0}$ 为零场周期态点积谱。对 $h>0$ 置
$$
 D_{\beta,h}(z)=\rho_{\beta,h}(\lambda_q>z)
                       -\rho_{\beta,0}(\lambda_q>z),\qquad 0\le z\le12 .
$$
恒有
$$
 D_{\beta,h}(0)=m_*(\beta)^2-M_\beta(h)^2<0,\qquad
 \int_0^{12}D_{\beta,h}(z)\,dz=2[e(\beta,0)-e(\beta,h)] .
$$
第一式用遍历平均，第二式只用 $\lambda_q=6-2\sum_j\cos q_j$ 和总谱质量一。因而若 $m_*(a)>0=m_*(b)$，则每个 $0<r<m_*(a)$ 上都必须有非空开温区，在其中取 $h=h_\beta(r)>0$ 时，对每个温度至少有一个正的频率阈值使尾质量**增加**，虽然剔除零模后的总质量严格减少。事实上按 (14)，某个开温区上积分严格正，若最优场为零则积分为零。按 (16)，这也是在同温度的非负整数模型中条件化单个事件前后的谱比较。阈值可选在两份 $\lambda_q$ 推前测度的连续点，因为尾函数右连续且原子至多可数。

更强地，(15) 强迫
$$
 \lim_{h\downarrow0}\int_a^b\int_0^{12}
       \frac{[D_{\beta,h}(z)]_+}{h\,w(M_\beta(h))}\,dz\,d\beta
          =+\infty .
$$
这些结论没有得到控制反向移动所需的符号。特别是仅有各温度的谱非负性、总质量和红外上界还不能作为该符号使用。


## 零模占据压强的尖点

有一个同时适用于正负参数的版本。对模型 (1)，
$$
 \Lambda_\beta(t)=\lim_{l,T\to\infty}\frac1V
                    \log\mathbb E\exp(t n_0/T)
   =\begin{cases}
        0,& t\le0,\\[2mm]
        \displaystyle\max_{0\le z\le1}
             \{p_\beta(2tz)-p_\beta(0)-tz^2\},&t>0 .
    \end{cases}                                                       \tag{18}
$$
特别 $\Lambda'_\beta(0+)=m_*(\beta)^2$，$\Lambda'_\beta(0-)=0$。

确实，只要把 (2) 中的零模本征值改成 $e^{t/T}$，就得到双层律下的附加指数 $V(t+O_t(1/T))\bar u\cdot\bar v$。同 (11) 的竖边估计，在极限中可以改成单层周期律下的 $VtR_l^2$。当 $t>0$ 时用
$tR_l^2=\max_{0\le z\le1}(2tzR_l-tz^2)$，把 $R_l$ 再写成各单位方向投影的最大。取紧参数集的有限网，按最大项上下夹住压强，得到第二行。当 $t<0$，上界为零。为取下界，将周期盒切成两个全等半盒，删掉两个分界面上的边只花 $O_\beta(l^2)$ 的对数代价。两半盒的平均自旋独立同律，分布中心对称。将单位球分成有限个直径不超过 $\epsilon$ 的可测小块，设块数为 $B$。第一份平均和第二份平均的反号落在同一块的概率至少为 $1/B$，故全平均长度不超过 $\epsilon$ 的概率在原模型中至少为 $e^{-O_\beta(l^2)}/B$。令 $\epsilon$ 趋零给出下界。

右导数按 $p_\beta(h)=p_\beta(0)+m_*(\beta)h+o(h)$ 直接计算。这把有序温区是否有重入也写成一族一维凸函数在固定位置的尖点是否会消失。仅有各个 $\Lambda_\beta$ 的凸性仍不足以证明尖点随 $\beta$ 保留。


还可精确读出正参数侧的零压区。记
$$
 \chi_\beta^{\rm fld}=\lim_{h\downarrow0}\frac{M_\beta(h)}h\in(0,\infty].
$$
此极限由压强关于场强平方的凹性存在，定义上不与任何有限盒极限交换。有
$$
 \boxed{\quad
   t>0:\qquad \Lambda_\beta(t)=0
       \ \Longleftrightarrow\ 2t\chi_\beta^{\rm fld}\le1 .
 \quad}                                                              \tag{19}
$$
确实，$[p_\beta(h)-p_\beta(0)]/h^2$ 不增，零端极限为 $\chi_\beta^{\rm fld}/2$。在 (18) 取 $h=2tz$，逐个 $z>0$ 比较即得。因此，若场磁化率发散但磁化为零，则 (18) 在每个正参数严格为正，原点仍可微。

例如[有序集边界](../continuity/boundary.md)上的零场周期极限点积不可和，这时 $\chi_\beta^{\rm fld}=\infty$。事实上有限正齐次场中 Ward 等式给 $M_{\beta,l}(h)/h$ 为横向二点行和，每项非负。先保留任意固定有限组点，送 $l\to\infty$ 再送 $h\downarrow0$，由该处零场平移态唯一性得到相应零场横向二点的部分和作为下界。放大有限组即证。特别地，零压区在有序相及其边界都已缩为非正轴，单靠正压无法区分这两种情形。
