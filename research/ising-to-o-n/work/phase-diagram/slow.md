# Q1　把平衡态的负响应截到低弛豫率

固定三维、$N\ge3$、正紧逆温区间 $J$。取边长 $n$ 的偶环面，纵场 $0<h\le1$，指数为 $\beta U+h\sum_i X_i$，其中 $U$ 是每条无向近邻键计一次的点积和，$X_i=s_i^1$，$M=\langle X_0\rangle>0$。在此平衡态的 $L^2$ 上，令 $H$ 为[热浴生成元](relaxation.md)的负数，提议权中也加 $h v^1$。它自伴非负。固定光滑非增函数 $\phi:[0,\infty)\to[0,1]$，在 $[0,1/2]$ 上为一，在 $[1,\infty)$ 上为零。给定 $T\ge1$，令
$$
 \begin{aligned}
 C_T(\beta)&=\frac{\langle U-\langle U\rangle,\ \phi(TH)X_0\rangle}{M},\\
 F_T(\beta)&=\frac{\langle U-\langle U\rangle,\ (1-\phi(TH))X_0\rangle}{M}.
 \end{aligned}
$$
内积取同一 $\beta,h,n$ 下的平衡态。由平移对称，$X_0$ 可任换为一个归一空间平均。两项之和恰为 $\partial_\beta\log M$。有限体积 $H$ 的核只有常数，这是各点条件方差全为零和 Gibbs 密度严格正的推论。故 $C_T$ 只读 $0<\lambda<1/T$ 的谱。本文用的率是动力学生成元的谱参数，不是空间 Fourier 动量。

## 一　结论

记 $R=\lceil\sqrt T\rceil$。有只依赖 $N,J,\phi$ 的常数，使
$$
  \boxed{\qquad n\ge32R\quad\Longrightarrow\quad
                          |F_T(\beta)|\le C T^{5/2} .\qquad}        \tag{1}
$$
在任意紧有序区间 $I\subset J$ 上，令 $h=h_n=n^{-1/2}$，对每个固定 $T$ 有
$$
  \boxed{\quad
  \limsup_{n\to\infty}\ \sup_{\beta\in I}|F_T(\beta)|
                    \le C\,T^2/\log(2+T) .
       \quad}                                                      \tag{2}
$$
右侧常数与最小磁化无关，所需体积允许依赖 $I,T$。

因此若 $m_a>0=m_b$，$[a,b]\subset J$，令
$$
     L_n=\log\frac{M_n(a,h_n)}{M_n(b,h_n)}\longrightarrow+\infty .
$$
取 $T_n=c L_n^{2/5}$，常数 $c>0$ 足够小。所有充分大偶环面上都有
$$
        \boxed{\qquad
             \int_a^b C_{T_n}(\beta)\,d\beta\le -L_n/2 .
         \qquad}                                                   \tag{3}
$$
若只取一个始终有序的减半区间 $[a,b]$，$m_b=m_a/2$，$\delta=b-a$ 充分小，则可取
$$
 T=c'\sqrt{\log(1/\delta)/\delta},\qquad
         \limsup_n\int_a^b C_T(\beta)\,d\beta
                            \le-\tfrac12\log2 .                    \tag{4}
$$
两式均为带符号的谱积分，没有把不同率的贡献取绝对值后相加。

## 二　逐层定位

以 $X$ 记 $\Lambda_R$ 内 $X_i$ 的平均。用以零为中心的半径 $2R,4R,\ldots$ 立方体，止于不超过 $n/4$ 的最后一个二倍半径，再添整个环面。每一步记新盒为 $D$，前一盒为 $D'$，第一步的 $D'$ 为空。以 $r$ 表示新半径，最后一步取 $r=n$。有 $|D|\le C r^3$，除第一步外，窗口到新加入点集的距离至少 $c r$。

固定外部 $\xi$，用 $\mu_h$ 表示盒内条件律，$H_D,H_{D'}$ 分别只更新相应的点，都在 $L^2(\mu_h)$ 中解释。令 $U_D$ 为碰到 $D$ 的键能和。定义
$$
 g_{r,h}(\xi)=
  \langle U_D,\ [\phi(T H_{D'})-\phi(T H_D)]X\rangle_{\mu_h}.
$$
空盒时 $H_{D'}=0$。两算子函数在常数上相同，外部能量故可删除。冻结外部与谱函数计算相容，可先用多项式逼近验证。于是
$$
                      M F_T=\sum_r\mathbb E_h g_{r,h} .             \tag{5}
$$
$g_{r,h}$ 只依赖外邻层，最后一步为常数。对任意 $p>0$ 有
$$
          \|g_{r,h}\|_\infty\le C_p T (r/R)^{-p}
                   \qquad (|h|\le2).                               \tag{6}
$$
为证此式，写 $\phi(y^2)$ 为余弦 Fourier 积分，核 $k(s)$ 快速下降。于是 $\phi(T H_D)=\int k(s)\cos(s\sqrt{T H_D})\,ds$。在 $|s|\sqrt T\le c_0 r$，除第一步外用[梯度波动式 (4)](cone.md)得 $C r^3 e^{-c_1 r}$。该证明只用单点速率上界与非相邻条件更新对易，故在上述有界场及最后一次扩大到环面时仍成立。

余下的 $s$ 对每个余弦减去恒等算子。由 $|1-\cos x|\le x^2/2$，内积绝对值至多
$$
   C s^2 T \|H_D^{1/2} U_D\|_2\|H_D^{1/2} X\|_2
                \le C s^2 T(r/R)^{3/2}.
$$
后一步用单点变化量，前一因子至多 $C r^{3/2}$，后一因子至多 $C R^{-3/2}$。内盒同理。由于此时 $|s|\ge c_0 r/\sqrt T$，对 $|k|$ 积分得 (6)。第一步直接对所有 $s$ 用此二次估计。

## 三　小场误差仍随距离快速下降

对每个 $p>0$，
$$
    \|g_{r,h}-g_{r,0}\|_\infty
             \le C_p |h|\,r^3 T (r/R)^{-p}\qquad (|h|\le1).        \tag{7}
$$
只需再证粗的二阶界
$$
     \|\partial_h^2 g_{r,h}\|_\infty
             \le C T r^6 (r/R)^{3/2}\qquad (|h|\le2).              \tag{8}
$$
事实上对场作 Taylor 差商，步长取 $r^{-3}(r/R)^{-p-2}$，在 (6) 取指数 $2p+3$，一次导数的界即得 (7)。

证明 (8)。取 $E=D$ 或 $D'$，写 $H_E=A^*A$，$A_i=\sqrt{a_i}(1-\gamma_i)$，$i\in E$，定义同[梯度波](cone.md)。取
$$
         f(x)=\frac{1-\phi(x^2)}{x^2},\qquad f(0)=0,\qquad
         \mathcal D=\begin{pmatrix}0&A^*\\ A&0\end{pmatrix}.
$$
则
$$
 \langle U_D,(1-\phi(T H_E))X\rangle_{\mu_h}
       =T\langle A U_D,f(\sqrt T\,\mathcal D)A X\rangle_{\mu_h},  \tag{9}
$$
两个向量放在第二个直和块，等式由 $\mathcal D^2$ 的分块或幂级数逼近得到。

为在固定空间求导，各块同时乘 $\psi_h=\sqrt{d\mu_h/d\sigma^{\otimes D}}$，把算子共轭到乘积测度下。每一项 $A_i$ 变成速率平方根乘以一减单点条件密度平方根的正交投影。因单点总场有界，其前两阶导数范数均为 $O(1)$。因此共轭后的 $\mathcal D$ 的前两阶导数范数均为 $O(r^{3/2})$。$f$ 光滑，任意阶导数都可积，其 Fourier 变换的前二阶绝对矩有限。对酉指数用一、二次 Duhamel 积分，故共轭后的 $f(\sqrt T\,\mathcal D)$ 的零、一、二阶导数范数分别至多
$$
        C,\quad C\sqrt T\,r^{3/2},\quad C(\sqrt T\,r^{3/2}+T r^3).
$$
当 $r\ge R$ 时可分别用 $C,C r^3,C r^6$ 控制。

最后，$\psi_h$ 的 $j$ 阶导数逐点至多为 $C r^{3j}\psi_h$，$j=0,1,2$，由盒内总纵自旋绝对值至多 $|D|$ 即得。$A_i U_D$ 只有碰到 $i$ 的键留下，连同前二阶导数都一致有界。$A_i X$ 及其前二阶导数则被 $C R^{-3}\mathbf1_{i\in\Lambda_R}$ 控制。因此 $\psi_h A U_D,\psi_h A X$ 的 $j$ 阶导数范数分别至多 $C r^{3j}r^{3/2},C r^{3j}R^{-3/2}$。对 (9) 应用乘积法则，得 (8)。

## 四　相对界与极限

固定正场。任意依赖于有限集 $S$ 且在第一分量反射下变号的有界函数 $g$ 满足
$$
                  |\mathbb E_h g|\le C M |S|\|g\|_\infty .         \tag{10}
$$
确实先固定横向记录，纵向符号 Ising 的正负场可单调耦合，点 $i$ 处的差别概率即正场的条件符号均值 $b_i$。横向记录在两者下同律。给定其余绝对值后，本点绝对值的条件均值有统一正下界，而 $b_i$ 随本点绝对值非降。故 $\mathbb E_h b_i\le C\mathbb E_h[|X_i|b_i]=CM$，对 $S$ 求和即得。此外 $b_i\ge\tanh(h|X_i|)$，给出 $M\ge c h$。

$g_{r,0}$ 在外部反射下变号，最后一个常数项为零。由 (6)、(7)、(10)，
$$
              |\mathbb E_h g_{r,h}|
                    \le C_p M r^3 T(r/R)^{-p} .
$$
取 $p>3$，按二倍半径及最后一个半径求和，得 (1)。

若 $h_n=n^{-1/2}$ 且 $\beta_n\to\beta$，则 $M_n(\beta_n,h_n)\to m_\beta$，局部弱极限为最大纵磁化的态。确实每点周期压强误差在紧温区为 $O(1/n)$，将独立的周期盒拼接只需更换表面阶的边。用场从零到 $h_n$ 的割线得 $M_n\ge m_{\beta_n}-O(1/(n h_n))$，再用[连续性和最大面唯一性](../continuity/sphere.md)即可。固定 $T$ 和固定半径，$g_{r,h_n}$ 作为外邻层函数一致趋于 $\beta$ 处的零场函数，因条件密度及共轭后的有界算子连续，谱函数可一致多项式逼近。故在紧有序区间上，对每个固定项先取极限，改用[方向可辨性式 (1)](reach.md)得
$$
       \limsup_n \frac{|\mathbb E_{h_n}g_{r,h_n}|}{M_n}
             \le C_p\frac{r^2}{\log(2+r)}\,T(r/R)^{-p}.
$$
前面的可和上界允许在 (5) 中按项取极限。由任意收敛的 $\beta_n$ 序列均成立及紧性，得到 (2)。

最后积分 $C_T+F_T=\partial_\beta\log M$。在 (3) 中 $L_n\to\infty$ 且 $L_n=O(\log n)$，后者因为 $M_n(b,h_n)\ge c h_n$。故 $T_n$ 满足盒长限制，用 (1) 即可。在 (4) 中先固定该区间和 $T$，再按 (2) 取极限，因 $\delta T^2/\log(2+T)$ 可通过 $c'$ 压到任意小的固定量，得证。

## 五　只看一个谱区间

还可直接用 $H$ 的谱投影。写
$$
 S(\beta,\lambda)=\frac1M
      \left\langle U-\langle U\rangle,\ \mathbf1_{(0,\lambda]}(H)X_0\right\rangle .
$$
因为
$$
             C_T=\int_{1/2}^1(-\phi'(z)) S(\beta,z/T)\,dz ,
$$
且权为概率密度，(3) 中对每个充分大 $n$ 都有一个与 $\beta$ 无关的
$\lambda_n\in[1/(2T_n),1/T_n]$，使
$$
       \boxed{\qquad \int_a^b S(\beta,\lambda_n)\,d\beta\le-L_n/2 .
                         \qquad}                                  \tag{11}
$$
同理 (4) 中每个充分大体积可以取一个阈值使积分至多 $-(\log 2)/3$。固定有限盒时，谱投影的矩阵元是可测的，因为在乘积测度下连续的算子族可先取有界连续谱函数再逐点逼近指示函数。因此以上积分换序合法。

若能沿某列体积对 (11) 可能的全部阈值将积分从下控制在统一有限数，就排除了该对温度的重入。此处困难具体落在很小的弛豫率上，低谱投影虽为正算子，但这里是能量和磁化两个不同向量间的矩阵元，其符号仍未确定。
