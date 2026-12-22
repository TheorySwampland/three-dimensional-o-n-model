# 固定整数荷首态的球面方向律

沿用[余轴估计](neutral.md)的三维零场周期截面、$A=L^2$ 及无限时间首态。固定有限整数 $N\ge2$，固定有序点 $\beta$，最大磁化为 $m>0$，刚度为 $\rho$。$d\omega$ 为单位球面均匀概率。把第 $b$ 个正交平面的复坐标记作 $z_b$。以下为研究证明，待复核。

## 结论

分别指定固定整数荷 $q_1,\ldots,q_d$，$2d\le N$，令 $q=\sum_b|q_b|$。在每个固定时空窗，首态读数按相对先验的密度一致趋于
$$
      \boxed{\quad
            \frac{\displaystyle\int \nu_n
                            \prod_b |z_b(n)|^{2|q_b|}\,d\omega(n)}
                 {\displaystyle\int
                            \prod_b |z_b(n)|^{2|q_b|}\,d\omega(n)} .
             \quad}                                                   \tag{1}
$$
$\nu_n$ 是磁化为 $mn$ 的平移遍历 Gibbs 态。特别只指定第一荷时，磁化在第一平面内的模平方除以 $m^2$ 服从 $\operatorname{Beta}(q+1,(N-2)/2)$，若 $N=2$ 则恒为一。只指定 $d$ 个平面的总荷 $q\ge0$ 并在首空间平均时，(1) 中的权改成 $(\sum_b |z_b(n)|^2)^q$。

$q=0$ 及 $N=2$ 的结论已由[局部分类](../../continuity/charge-local.md)给出。以下取 $N\ge3,\ q\ge1$。证明将整层首态的一个向量读数定位到一条实直线上。定位用到稳定磁化方向的转动、化学势与正交实场的联合压强，以及一个可以任意多次绕转的测试。

## 一　层转移与方向的读数

记 $\pi=|\psi_0|^2d\sigma_\Lambda$，其中 $d\sigma_\Lambda$ 为单层乘积先验，$P=\psi_0^{-1} T\psi_0/\lambda_0$ 是平稳层转移。下文 $\mathbb E$ 用 $(s,s')\sim\pi(ds)P(s,ds')$。对向量或复值函数写
$$
       \mathcal D(f)=\tfrac12\mathbb E|f(s)-f(s')|^2,\qquad
       M(s)=A^{-1}\sum_{x\in\Lambda}s_x .
$$

令 $\mathcal H_q$ 是关于 $d\omega$ 的实 $q$ 次球谐空间，维数 $D_q$。在实正交归一基 $(Y_j)$ 中记单位评价向量
$$
               v_q(n)=D_q^{-1/2}(Y_j(n))_j .
$$
其长度由正交不变性及积分确定。用 $R_q(g)$ 表示满足 $v_q(gn)=R_q(g)v_q(n)$ 的实正交表示。由[首态的球谐表示](../../continuity/charge-wave.md)可选实向量表 $F(s)$ 使
$$
    F(gs)=R_q(g)F(s),\qquad PF=e^{-E_q}F,\qquad
       \pi(FF^{\mathsf T})=I/D_q,\qquad \mathcal D(F)=O_q(1/A).      \tag{2}
$$
具体作法是把 $v_q(s_x)\psi_0$ 逐分量投影到 $T$ 的 $\lambda_q$ 本征空间，再除以 $\psi_0$，按共同常数归一。最高荷 $z_1^q$ 给非零投影，故由不可约性得 (2)，能量界用[整层试探](../../phase-diagram/flux.md)。横向平移不改变最高荷首态，因而不改变整份向量。对归一的复球谐 $Y=\sum_j c_jY_j$，相应的物理首向量是 $\sqrt{D_q}\,(c^{\mathsf T}F)\psi_0$，这里对全纯单项式 $Y$ 用[总荷空间同构](../../continuity/charge-order.md#一总荷空间)和单重性。负荷用反射。

定义单层概率 $\tau_L=|F|^2\pi$。这是任一单位最高荷向量给出的单层概率在整个正交群上的平均。故它的固定窗极限是 $\int\nu_n\,d\omega(n)$ 的单层边缘。这里及下文只需[定荷局部分类](../../continuity/charge-local.md#结论)所给的混合性，不预设混合方向。

在 $\tau_L$ 下还有
$$
              |M|\longrightarrow m\quad\text{于二阶均方}.           \tag{3}
$$
设 $S_r$ 为单层 $r\times r$ 方窗向量平均。用[横向两种平均](neutral.md#二横向的两种平均)中的 (6)，取 $R=L$，测试 $Y$ 用全部向量坐标的平方和，其高斯迹估计只多固定倍数。乘子已对全体正交作用不变。用 $F$ 的每个分量乘 $\psi_0$ 在这个无荷限制的上界中作试验即得
$$
                   \tau_L |S_r-M|^2\le C(1/r+E_q).
$$
具体说，上界中 $e^{bY/2}T e^{bY/2}$ 与 $T^{1/2}e^{bY}T^{1/2}$ 范数相同，后者用单位本征向量给出 $\lambda_q$ 乘 $e^{bY}$ 的期望作为下界。先取固定窗极限，再在纯态中用平面平均均方收敛，得到 (3)。故 $M$ 的律趋于半径 $m$ 的均匀球面律。

## 二　角偏移的代价在极轴处消失

给定内部单位向量 $e$，在 $e^\perp$ 内取一个单位坐标平面转动 $B$，记荷生成元为 $Q_B$。对 $u>0$ 置
$$
      h=u^2\rho/m,\qquad
      G_L(u)=A^{-1}\log
            \| e^{h A e\cdot M/2}e^{u Q_B}P e^{h A e\cdot M/2}\|.
$$
三项保持各荷空间。沿任一 $L\to\infty,\ u\to0^+$，
$$
                 \limsup G_L(u)/u^2\le \rho .                         \tag{4}
$$
确实，固定平面外的全部坐标后，$h$ 项成为常数，平面内是圆周铁磁。用[角偏移倍增](../../continuity/charge-ordered.md#一同时放大角偏移和单点扰动)同一证明，先在有限时间再取首值得 $G_L(2u)\ge4G_L(u)$。倍增到固定区间 $[\epsilon,2\epsilon]$，该区间有一致体极限。[单平面与正交实场 (3)](../../continuity/charge-direction.md#定理)在场系数 $\rho/m$ 处给 (4)。这一选择使
$$
         \max_{|n|=1}\left[\rho e\cdot n+
                             \tfrac\rho2|Bn|^2\right]=\rho .
$$

若 $f$ 有 $B$ 荷 $j>0$，支在 $|M-me|\le m\delta$，$0<\delta<1/2$，则
$$
     \mathcal D(f)\ \ge\
       \big[1-\exp\{A G_L(u)-u j-A u^2\rho(1-\delta)\}\big]
                       \,\pi|f|^2 .                                  \tag{5}
$$
将 $e^{-h A e\cdot M/2}f$ 代入范数上界即可。

## 三　局部截断后放大相位

在 $\mathcal H_q$ 的复化中按 $B$ 分解，取任一分量 $f$，使其荷为固定 $j>0$，即 $F$ 与一个单位基向量的配对。取 $0\le\chi\le1$ 为 $M$ 的光滑函数，只读 $|M-me|$，在 $m\delta/2$ 内取一，在 $m\delta$ 外取零。对任意整数 $k\ge1$ 置
$$
           f_k=\chi\,|f|e^{\mathrm i k\arg f}
$$
并在零点取零。它有荷 $k j$。映射 $z\mapsto |z|e^{\mathrm i k\arg z}$ 为 $k$-Lipschitz，由 $|\sin(k t)|\le k|\sin t|$。有
$$
                 A\mathcal D(f_k)\le C k^2\delta^{N-1}+C_\delta .     \tag{6}
$$
这里 $C$ 可依赖固定 $q,m$。变化落在 $f$ 上时，只需估计
$$
        k^2 A\,\mathbb E[\chi(s)^2 |F(s)-F(s')|^2] .
$$
同时转动两层，最后一个平方不变，$\chi(s)^2$ 的群平均至多 $C\delta^{N-1}$，因为任意半径的球面落在该小球中的面积比例都满足此界。应用 (2)。

变化落在 $\chi$ 上时，需要 $\mathbb E[|F(s')|^2 |M(s)-M(s')|^2]\le C/A$。先把 $|F(s')|^2$ 换成 $|F(s)||F(s')|$。对 $M$ 的每个坐标应用[时间差的高斯核分解](neutral.md#一余轴的时间差)，这次在全层上用范数一的 $P$，两个测试都取 $|F|$。在 $t=\pm\sqrt A$ 处的上界即给所需二次矩。由两层交换对称，换回的差额为
$$
       \tfrac12\mathbb E\big[(|F(s)|-|F(s')|)^2|M(s)-M(s')|^2\big]
                    \le 4\mathcal D(F).
$$
这证得 (6)，其中第二项不随 $k$ 增长。

对 $f_k$ 用 (5)，取 $u=k t/A$，其中 $t>0$ 固定。先送 $L\to\infty$，由 (4) 得
$$
   (t j-\rho\delta t^2)\limsup_L\pi(\chi^2 |f|^2)
                     \le C\delta^{N-1}+C_\delta/k^2
                   \qquad (0<t<j/(\rho\delta)).
$$
随后送 $k\to\infty$，取 $t=j/(2\rho\delta)$，得到
$$
               \limsup_L \pi(\chi^2 |f|^2)\le C\delta^N .             \tag{7}
$$
负荷用反向转动。这一步用到任意大的**固定**倍数，先用同一个倍数取横截面极限。

## 四　稳定子与混合权

令 $n=M/|M|$，$v=F/|F|$，零值处任取。在 $\tau_L$ 下取 $(n,v)$ 的任意联合聚点，为同时转动不变的概率。$n$ 均匀，给定 $n$ 后 $v$ 的二阶矩阵可取连续协变版本 $K(n)$。事实上先将联合律用独立 Haar 转动平均，给定新的 $n$ 相当于把原方向送至 $n$ 再在其稳定子上平均。用局部连续截面即可得连续性。

按 (3)、(7)，每个关于 $B$ 有非零荷的单位向量 $a$ 满足
$$
       \int_{|n-e|<\delta/2} a^*K(n)a\,d\omega(n)\le C\delta^N .
$$
除以该球冠的面积再送 $\delta\downarrow0$，得到 $K(e)a=0$。对 $e^\perp$ 内每个坐标平面均成立，所以 $K(e)$ 的像只含在 $\mathrm{SO}(N-1)$ 下不变的球谐。因 $N-1\ge2$，这条实直线恰为 $\mathbb R v_q(e)$，由绕轴不变和调和性递推各系数即知。$\operatorname{Tr}K(e)=1$，故沿全列
$$
       \boxed{\qquad
       \pi\big|F-(F\cdot v_q(n))v_q(n)\big|^2\longrightarrow0 ,
             \qquad n=M/|M| .
              \qquad}                                               \tag{8}
$$

现在 $\sqrt{D_q}\,(c^{\mathsf T}F)\psi_0$ 的单层概率在 $n$ 上给出极限密度 $|Y(n)|^2$。该单层概率至多为 $D_q\tau_L$，故第一节的 $S_r-M$ 比较保留。对全纯单项式，任一时空局部聚点由[定荷周期盒的分类](../../continuity/charge-box.md)是齐次纯态的混合，也可先在固定 $L$ 用时间极限逼近。它的混合方向正由同层 $S_r/m$ 在 $r\to\infty$ 后的律确定。因此取 $Y$ 为归一化的 $\prod_b z_b^{|q_b|}$ 即证 (1)。最后在相应的全纯空间取迹，正交基平方和正比于 $(\sum_b|z_b|^2)^q$，由酉不变性与齐次性即得。
