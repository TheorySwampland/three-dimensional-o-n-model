# 用一张平方表估计星能量的高斯误差

研究推导，待复核。取三维最近邻零场铁磁单位球面模型，固定有限 $N\ge2,\ \beta>0$，$m_*=0$。用[单轴正权公式](calibrate.md)的 $q_i=X_i^2,U_i,F_i^\phi,H_i^\phi$。全格参考态为 $\pi$，$H_i^\phi$ 中取 $\pi$ 给定全体 $q$ 后的条件均值，即[真实条件号图](prism.md#只看一根轴的平方)。令 $k_0$ 为[高次荷二次增压](power.md)中的门槛。

## 结论

可选仅依赖 $N$ 的多项式 $\phi\ge c_N>0$，使对任意有限支撑实表 $v$ 有
$$
 \boxed{\qquad
    \log\pi\exp\sum_i v_i(U_i-R_i)\le C_{N,\beta}\sum_i v_i^2,
               \qquad R_i=F_i^\phi\ \text{或}\ H_i^\phi .
       \qquad}                                                       \tag{1}
$$
周期盒的对应结论在右端加 $o_L(V)$，一致于任意 $v$，用该盒自己的条件号图。特别对包含平方表的任何记录 $\mathcal B$，也可取 $R_i=\mathbb E[U_i\mid\mathcal B]$，常数至多乘四。事实上 $U_i-\mathbb E[U_i\mid\mathcal B]$ 是 $U_i-H_i^\phi$ 减去自身的条件均值，用 Cauchy 和 Jensen 即可。此处只在真实记录上平均。

## 正的多项式

固定偶整数 $l$ 满足 $2l\ge k_0$。可同时做到
$$
        W_n=1\quad(0\le n<l),\qquad W_n<1\quad(n\ge l),             \tag{2}
$$
其中 $W_n=\nu(q^n w)/\nu(q^n),\ w=q\phi,\ \nu=\operatorname{Beta}(1/2,(N-1)/2)$。写 $a=1/2,\ b=(N-1)/2$。取充分大整数 $p$，用升阶乘定义
$$
 \begin{aligned}
 D_p(q)&=(1-q)^p\sum_{j=0}^l(-1)^j\binom lj
                  \frac{(p+a+b+l-1)_j}{(a)_j}q^j,\\
                 w(q)&=1-D_p(q).
 \end{aligned}
$$
由 Leibniz 公式，
$$
 q^{a-1}(1-q)^{b-1}D_p(q)=
       \frac{1}{(a)_l}\frac{d^l}{dq^l}
                    [q^{a+l-1}(1-q)^{b+p+l-1}].
$$
故分部 $l$ 次给出 (2)，边界各项均为零。又 $D_p(0)=1$，故 $\phi$ 是多项式。

验证正性。把 $q=x/p$，在紧集上连同一阶导数有极限
$$
      D_p(x/p)\longrightarrow e^{-x}
             \sum_{j=0}^l(-1)^j\binom lj \frac{x^j}{(1/2)_j}
       =\frac{\int_{\mathbb R} t^{2l}e^{-t^2}\cos(2\sqrt x\,t)\,dt}
                    {\int_{\mathbb R} t^{2l}e^{-t^2}\,dt}.
$$
末式由高斯 Fourier 积分求 $2l$ 阶导数得到。极限函数在正半轴严格小于一，原点导数为 $-(1+2l)$。且 $0\le x\le p$ 时 $|D_p(x/p)|\le C_l(1+x^l)e^{-x}$，常数也允许依赖 $N$。先取尾部、再取紧集和原点邻域，得 $D_p(q)<1$ 对所有 $0<q\le1$ 成立，$\phi(0)>0$。取定这样的 $p$ 后再用紧性。由[正权公式 (1)](calibrate.md#可调的单轴函数)，用这一 $\phi$ 时实场过点余项非负，只有 $T_i\ge l$ 才会贡献。
## 两次分部

照[单轴估计 (3)](calibrate.md#另一种选择保留星能量估计)写
$$
        F_i^\phi-U_i=A_i^\phi+(w(q_i)-1)U_i .
$$
$A_i^\phi$ 是关于真实单点条件律的加权散度，在给定其它点时均值为零。由一致有界及独立集着色有
$\log\pi e^{\sum v_i A_i^\phi}\le C\sum v_i^2$，周期盒同样成立。由 (2)，$w(q)-1$ 在单球上与任何次数小于 $2l$ 的多项式正交。事实上给定 $X$ 积掉正交分量，再平均 $X$ 的两号后，这种多项式化为次数小于 $l$ 的 $q$ 多项式。故球谐展开只含次数 $k\ge 2l$ 的有限项。各阶可在旋转的 $\Re z^k$ 上展开，$z=X'+\mathrm i Y'$，$X',Y'$ 为正交单位轴坐标。

对每一项取切向量场 $z_i^{k-1}\nabla_i z_i$ 的实部或虚部。因为 $\nabla z\cdot\nabla z=-z^2$ 且 $\Delta_{S^{N-1}}z=-(N-1)z$，它给出的加权散度是相应部分的
$$
       B_i=\beta\sum_{j\sim i} z_i^{k-1} z_j-(N+k-2+U_i)z_i^k .
$$
$B_i$ 同样有独立集上的条件中心化。由[高次荷 (1)、(6)](power.md)，另两种同号项均有二次指数矩上界。解出 $z_i^k U_i$，有限项用 Hölder 合并，得 $F_i^\phi$ 版。

## 只留下平方

给定全体平方表，取两次条件独立的第一轴符号。以撇号记第二次读数。差 $\sum_i v_i(F_i^\phi-F_i^{\phi\prime})$ 的每条边系数为
$\beta(v_i\phi(q_i)+v_j\phi(q_j))$，绝对值至多为 $a_{ij}=\beta\|\phi\|_\infty(|v_i|+|v_j|)$。条件下奇次差矩为零，任意边差的乘积平均非负，见[符号差矩](../percolation/noise.md#任意多枚边的差)。因此指数矩至多为取确定边权 $a_{ij}$ 的两次读数之差的指数矩。后者由[真实符号能量 (1)](../percolation/noise.md)对两份分别中心化，再用 Cauchy，代价至多 $C\sum_i v_i^2$。全格上也成立，因为条件自由号图在固定有限组边上的差矩为有限图极限，上述确定权差矩的真实平均上界可从周期盒传下。

具体说，若有周期盒条件二副本沿子列的极限，在该极限里两份符号的条件联合律满足给定同一平方表后的二副本 Gibbs 方程。参考态的实际号图在几乎每张记录上唯一，由[零磁化下的条件识别](../resample/mass.md#无磁化发散点)所用的符号唯一性，故联合律必为条件直积。也可直接在全格作[符号高斯尾](../percolation/noise.md)的两份条件分部及端点改表论证。于是由条件 Jensen 给出 $F_i^\phi-H_i^\phi$ 的结论，与上一节合并即证 (1)。

特别地，对周期图扰动 $\lambda_L$，若熵密度上极限至多 $d$，就有
$$
 \limsup_L\frac1V\sum_i |\lambda_L(U_i-H_i^\phi)|^2\le C d .
$$
在 (1) 的周期版逐点优化确定实表即可。这个估计控制任意扰动下的误差，却不控制平方表分布改变带来的 $\Delta H_i^\phi$。因此不能把它直接当成[温度导数的单侧条件](calibrate.md#未解的单侧条件)。
