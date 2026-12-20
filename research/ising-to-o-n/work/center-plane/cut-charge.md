# 单端放荷后只看远带与切面上的反向重叠

取三维最近邻单位球面铁磁模型，固定 $N\ge5,\ \beta>0$，自由柱的横截面为 $[-L,L]^2$，记 $S=(2L+1)^2$、$D=S/L$。长度一律数键。记 $P(j)$ 为长度 $j$ 的对数配分。以下用[单端四图式](one-end.md)和[移动切口](../longitudinal-zero/symmetric.md#移动切口)，把零场中心的一个充分条件改写成只涉及**一边有负荷**的读数。推导待复核。

## 所需读数

置
$$
 k=\lfloor L/8\rfloor,\qquad d=\lfloor L/4\rfloor,\qquad
 \mathcal J=\{6k,7k,11k,12k\}.
$$
对每个 $j\in\mathcal J$，取端距为 $j$ 的柱。左右原端在 $0,j$，可各向外加 $aL,bL$ 层，$a,b\in\{0,1\}$。在原柱中取层带
$$
     I=\{\lceil L/8\rceil,\ldots,\lfloor 3L/16\rfloor\},
                     \qquad I'=j-I .
$$
令 $z=s^1+\mathrm i s^2$。选择 $\log \xi$ 在 $\log L^{-8}+[4W,5W]$ 上均匀，$W=10^{-6}L\log L$，各图用同一个 $\xi$。记 $F_{ab}$ 为在指数上加
$$
                 \frac{\xi}{2}\sum_{x\in 0}\bar z_x+\sum_{x\in I}z_x           \tag{1}
$$
后的对数配分。集合下标表示相应全部截面点。各角积分给出正配分，先按其幂级数看作非负项的和。定义以下两个非负量，均可依赖 $j,L,\xi$。

* 在同延伸的两张图上，$R_a$ 是 $F_{aa}$ 再加 $\sum_{x\in I'}z_x$ 后的增量。
* 在四张图上，以第 $d$ 层为切面，记 $C_{ab}$ 为 (1) 下切面记录律与反向律的负对数 Hellinger 亲和度。记录包括切面各点的平面外自旋，以及左边传来的各点整数荷。反向只反转全部整数荷。精确定义见下一节。

**结论。** 对所有充分大的 $L$，
$$
 \boxed{\quad
 0\le P(L)+P(3L)-2P(2L)
  \le C D+C\sum_{j\in\mathcal J}
          \mathbb E_\xi\left[\sum_a R_a+\sum_{a,b} C_{ab}\right].
 \quad}                                                                   \tag{2}
$$
所以只要右边求和为 $o(L\log L)$，由[半步采样](../ising-ii/prism/sampling.md#临界常数)即得普通立方盒固定原点的平移不变极限，特别在 $\beta_{\rm ord}$ 得到 $\pi$。这里的 $C$ 可依赖模型。只用四个长度以及延伸零或 $L$，不必控制任意延伸。还没有证明这两个量所需的上界。

## 切面记录与实向量

写 $T$ 为[柱转移](../ising-ii/center.md)除以它的首值 $\lambda$，自由端向量是 $b_*$。令
$$
               u_a=T^{d+aL}b_*,\qquad \ell=j-2d .
$$
从左端同样走到第 $d$ 层，但在途乘入 (1) 的指数因子，得到复向量 $g_a$。$u_a,g_a$ 均不依赖 $j$。将切面每点写成 $(r_x e^{\mathrm i\theta_x},w_x)$，其中 $w_x$ 是平面外坐标，$r_x^2=1-|w_x|^2$。参考概率分解为 $d\sigma(w)$ 乘各点的均匀角。对角变量作 Fourier 展开，$m\in\mathbb Z^S$ 为频率表。则
$$
 \widehat g_a(m,w)\ge0,\qquad
 \widehat u_a(m,w)=\widehat u_a(-m,w)\ge0 .
$$
确实给定所有平面外坐标，边的角因子及 (1) 中的每个源都有非负系数。平面外作用的指数是正实数。$T^\ell$ 在这些坐标下的核非负，对输入和输出整数荷同时反向不变。它由两面均取 Fourier 系数得到，核上用于输入的符号与用于输出的相反。固定有限图时源与边的指数级数绝对可和，所有等式也可逐项积分。

定义概率 $\nu_{ab}$ 在 $d\sigma(w)$ 乘计数测度下的密度为
$$
 \nu_{ab}(m,w)=
 \frac{\widehat g_a(m,w)\,\widehat{T^\ell u_b}(m,w)}
      {\langle u_b,T^\ell g_a\rangle},\qquad
 e^{-C_{ab}}=\sum_m\int\sqrt{\nu_{ab}(m,w)\nu_{ab}(-m,w)}\,d\sigma(w).
                                                                            \tag{3}
$$
分母是 $e^{F_{ab}}\lambda^{-j-(a+b)L}$。因右边无源，(3) 只读 $\sum_x m_x=0$。这不保证 $m$ 与 $-m$ 同律，单把 $g_a$ 投影到总荷零也不保证所得向量为实。

另定义实向量 $h_a$，取
$$
             \widehat h_a(m,w)
                 =\sqrt{\widehat g_a(m,w)\widehat g_a(-m,w)} .
$$
它是非零平方可积向量，零频系数严格正，且也不依赖 $j$。于是
$$
 \begin{aligned}
 \log\langle h_a,T^\ell u_b\rangle
       &=F_{ab}-(j+(a+b)L)\log\lambda-C_{ab},\\
 \langle h_a,T^\ell h_a\rangle
       &\le \langle\bar g_a,T^\ell g_a\rangle .
 \end{aligned}                                                            \tag{4}
$$
第二行是在非负 Fourier 核下用一次 Cauchy。几何平均的两个因子分别用 $(\widehat g_a(-m),\widehat g_a(n))$ 和 $(\widehat g_a(m),\widehat g_a(-n))$，两者的积分由同时反向相等。内积第一槽共轭，故右边是两端放**同种**源的配分。这样避免了将带荷双线性式直接当成正内积。

## 两边有负荷的项只作上界

在 $I,I'$ 各有正荷源一的背景下，用[同号负荷的比较](charge.md#全图的二阶符号)把两端同时加负荷的对数增量放大到两份单端增量之和。未放负荷时两带均不可见。因两端延伸相同，第二个单端增量等于第一个。由 (4) 得
$$
 \log\langle h_a,T^\ell h_a\rangle
 \le 2(F_{aa}+R_a)-P(j+2aL)-(j+2aL)\log\lambda .
$$
对这里用到的任意一对向量写
$$
 p_f(t)=\log\langle f,T^t f\rangle,\qquad
 M_t(f,g)=p_f(t)+p_g(t)-2\log\langle f,T^t g\rangle .
$$
只取正整数 $t$。相关内积由非负 Fourier 核及零频项严格为正。自伴半正定性给 $M_t\ge0$。特别地
$$
      M_\ell(h_a,u_a)\le 2R_a+2C_{aa}.                               \tag{5}
$$

对于 $\mathcal D F=F_{00}+F_{11}-F_{01}-F_{10}$，有
$$
                     \mathbb E_\xi|\mathcal D F|\le C D .            \tag{6}
$$
这是[只有一端有负荷 (1)](one-end.md#对数端场矩形)移到 $I$。说明几何常数。每个 $j$ 均与 $L$ 同阶，$I$ 到两端距离至少 $L/9$，带宽至少 $L/17$。在 $I$ 中间一半留出[转动](../infrared/null.md#单侧转动)和[净流截面](current.md)，固定次数分带仍有宽度 $\asymp L$，并可留出 $O(\log L)$ 的缓冲。角平移从端点的零到 $I$ 上的 $6W+1$，每步差至多 $60W/L$，故双曲余弦至多 $L$。于是[端场锁定](lock.md)中的总压强和源次数界仍为 $O(SL^2)$，截断用 $L^{-8},L^{24},e^{-10W}$。按[端场矩形](one-end.md#对数端场矩形)，混合导数的平均上界 $CS/W^2$ 乘以两边长 $O(\log L),O(W)$ 即为 $O(D)$。移去两个端面上剩下的实轴误差为 $O(S L^{-8})$。这个计算只用 $I$ 上的正荷，不需给 $I'$ 加源。

令 $M_{ab}=M_\ell(h_a,u_b)$。由 (4) 相消，
$$
       M_{01}+M_{10}
       = M_{00}+M_{11}+2\mathcal D F-2\mathcal D C .
$$
故 (5)、(6) 给出
$$
       \mathbb E_\xi\sum_{a,b} M_{ab}
          \le C D+\mathbb E_\xi\left(4\sum_a R_a+2\sum_{a,b} C_{ab}\right).
                                                                         \tag{7}
$$
此处没有对各图的 $\xi$ 独立抽样。

## 两个起始长度

对 $j=6k,11k$ 各作一次以下计算。用同一个 $h_0$ 连接 $u_1$ 和 $u_0$。[移动切口 (3)](../longitudinal-zero/symmetric.md#移动切口)只用 Cauchy 和内积为正，故对 $h_0$ 适用。先在 $\ell$ 比较 $h_0,u_1$，再在 $\ell+k$ 比较 $u_0,h_0$，得到
$$
 \begin{aligned}
 p_{u_0}(\ell+k)-p_{u_0}(\ell+2k)
       -p_{u_1}(\ell-k)+p_{u_1}(\ell)
    \le M_\ell(h_0,u_1)+M_{\ell+k}(u_0,h_0).
 \end{aligned}
$$
$\ell-k>0$。左端是前一段 $[j+k,j+2k]$ 和后一段 $[j-k+2L,j+2L]$ 上各 $k$ 个
$d_i=\log\lambda+P(i)-P(i+1)$ 的和之差。$d_i$ 不增，所以左端至少为 $k(d_{j+2k-1}-d_{j-k+2L})$。当 $L$ 充分大，两个 $j$ 所给的指标区间相交，联合覆盖 $[L,3L-1]$。因此两个左端之和至少是 $k(d_L-d_{3L-1})$，又
$$
                P(L)+P(3L)-2P(2L)\le L(d_L-d_{3L-1}) .
$$
取期望，按 (7) 同时控制两次计算所用的四个长度，因 $L/k$ 有界，即得 (2)。

## 单一事件的版本

在 (1) 及其远带 $I'$ 上也放同样正源的图中，给每条平面边按两个方向展开成箭，给源出现次数单独标号。固定全部平面外坐标，每处对进入和离开的半边作均匀配对，外腿也参与。各条开放迹连接一个正源与一个负源。记
$$
            B_{ab}=-\log\Pr(\text{每条开放迹都避开第 }d\text{ 层}).
$$
这里用整个图的正展开作概率，包含平面外变量。则
$$
  F_{ab}^{\,I\cup I'}-F_{ab}+C_{ab}\le B_{ab}.                        \tag{8}
$$
故 (2) 中右端方括号可换为 $\sum_{a,b} B_{ab}$。这个充分条件只用普通的同一份角流，不需在两张图间交换配对。

确实，避开事件迫使远带正源次数全为零，故其概率等于 $e^{F_{ab}-F_{ab}^{\,I\cup I'}}$ 乘 (1) 中同一事件的概率。在后一个图上，(3) 的 $m$ 正是把第 $d$ 层层内作用平分后，切面左边所含边和源在各切面点的净角指数，符号用 (3) 的 Fourier 约定。可以将层内两份边另作标号来实现这个平分。限于避开事件后，把全部闭迹逐一反向，开放迹保持不动。配对权不变，可以先给每条边的全部副本编号，再逐个选定向。平面外作用不变，角半径因子也不变。接触切面的所有箭都已反向，故这份子概率在 $(m,w)\mapsto(-m,w)$ 下不变。它同时被 $\nu_{ab}(m,w)$ 和 $\nu_{ab}(-m,w)$ 支配，质量至多是两者的亲和度。即得 (8)。

(8) 只向一个方向使用。即使许多开放迹穿过切面，只要留下的整数荷近乎反向对称并且远带压力小，仍可使用 (2)。
