# 任意相邻荷在两根柱之间交换的能量增益

取三维最近邻铁磁 XY 的 $\beta=\beta_\chi$，零场，横截面 $B_r=[-4r,4r]^2$，侧壁自由。记 $m=E_1(r)$，$L=\log(2r)$，令 $F$ 是横截面一整条侧边，$\psi_i$ 是原核 $K$ 的荷 $i$ 正 Fourier 单位首向量。对所有整数 $q\ge1$ 写
$$
 a_q(w)=\langle\psi_q,z_w\psi_{q-1}\rangle,\quad
 S_q=\sum_{w\in F}a_q(w)^2,\qquad D_q=\left(\sum_{w\in F}a_q(w)^4\right)^{1/2},
 \qquad z_w=e^{\mathrm i\theta_w}.
$$
用临界全格自由点积 $G$ 定义
$$
 B=1+\sum_{t\in\mathbb Z}\sum_{|j|\le 8r} G(t,j,0)^2,\qquad
 A_q=\frac{D_q^2}{B}+D_q\sqrt{\frac{m}{B L}} .
$$
红外上界给 $B\le C L$。存在只依赖模型的 $c>0$ 使所有 $q,r\ge1$ 有
$$
 \boxed{\begin{aligned}
 E_q(r)+E_{q-1}(r)-E_{2q-1}(3r)&\ge c A_q,\\
 2E_q(r)-E_{2q}(3r)+\tfrac12\gamma_q(r)&\ge\tfrac c2(A_q+A_{q+1}),\\
 A_q&\ge\frac{c'}{L}\left(\frac{S_q^2}{r}+ S_q\sqrt{\frac{m}{r}}\right)
       \ge\frac{c''}{r^{19/3}L^{5/4}} .
 \end{aligned}}                                                         \tag{1}
$$
这里 $\gamma_q(r)=E_{q+1}(r)+E_{q-1}(r)-2E_q(r)$。第二行有一个直接的二择一含义。若一处电荷曲率不够大，拼合后同荷分配的能量就必须有相应降幅。

[单层接缝 (7)](../lee/sparse.md)在第一行给出的增益为 $(c m/L)\log(1+c S_q/L)$。当 $rm$ 很小时，(1) 可多得至少常数倍的 $L/\sqrt{rm}$ 因子。对于一荷另有保留真实接缝协方差的[跨柱二点比较](ribbon.md)。本页无需在非零背景荷下估计温度导数，而利用 $(q,q-1)$ 与 $(q-1,q)$ 未连接时的简并性，使每一个时间位置的首次交换都有相同矩阵元。

## 加权中性上界

两根柱按侧边 $F$ 镜像排列。相应点 $w,w'$ 之间在一段 $n$ 个连续层上增加强度 $h_w\in[0,\beta]$ 的边。写
$$
 P=(K\otimes K)/\lambda_0^2,\qquad
 U=\sum_{w\in F}h_w \cos(\theta_w-\theta_{w'}),\qquad
 V=e^U,\qquad B_n=V(PV)^{n-1}.
$$
令 $\Psi_{ij}=\psi_i\otimes\psi_j$，$b_n=\langle\Psi_{00},B_n\Psi_{00}\rangle$。则
$$
 0\le \log b_n\le C n B\|h\|_2^2 .                                      \tag{2}
$$
在单侧取有限时间自由柱，将连接强度从零按 $s h$ 插值至 $h$。对一条连接边的点积用[单侧 Simon 截断](repulsion.md)，先在单侧走到另一条连接边，跨过去后用连接图点积。前后因子均由增边到临界全格控制。故对数配分比导数至多
$$
 \frac s2\sum_{t,u=0}^{n-1}\sum_{w,y\in F}h_w h_y\,G(t-u,w-y,0)^2 .
$$
这里将 $F$ 的位置用单坐标表示。用 $2h_w h_y\le h_w^2+h_y^2$、行和界 $B$，再积分，令两端远离，得到 (2)。若每层都连接，由同一有限柱估计除以总长度得
$$
 \log\big\|(P^{1/2} V P^{1/2})|_{\text{总荷 }0}\big\|
 \le C B\|h\|_2^2.                                                       \tag{3}
$$
可直接对 $b_n$ 取 $n$ 次根，极限为该范数。事实上 $V^{1/2}PV^{1/2}$ 与 $P^{1/2}VP^{1/2}$ 在每个总荷扇区的非零谱相同，前者的首投影在 $V^{1/2}\Psi_{00}$ 上非零，取至少一个 $h_w>0$ 即有严格正 Fourier 矩阵元。全零情形直接成立。

## 齐次连接给平方项

简记 $E=E_q(r)+E_{q-1}(r)$，$D=D_q$，$\Phi=(\Psi_{q,q-1}+\Psi_{q-1,q})/\sqrt2$。有 $P\Phi=e^{-E}\Phi$，且
$$
 \langle\Phi,U\Phi\rangle=\tfrac12\sum_{w\in F} h_w a_q(w)^2 .
$$
对角项改变两分量荷，只有交叉项存活。用实乘子下概率密度 $|\Phi|^2$ 的 Jensen 不等式，
$$
 \log\langle\Phi,P^{1/2}V P^{1/2}\Phi\rangle
 \ge -E+\tfrac12\sum_w h_w a_q(w)^2 .
$$
这一步保留指数，允许右端的线性项很大。把连接图嵌入 $B_{3r}$ 柱，以总荷 $2q-1$ 的两端矩应用 Ginibre 增边，取长柱衰减率，并扣除 (3)，得
$$
 E-E_{2q-1}(3r)\ge \tfrac12\sum_w h_w a_q(w)^2-CB\|h\|_2^2.
$$
取 $h_w=c_0 a_q(w)^2/B$，其中 $c_0$ 充分小，因 $a_q(w)\le 1$，这同时保证所有连接边强不超过 $\beta$。故降幅至少为 $c D^2/B$。

## 长接缝给一次项

置
$$
 n=16+\lceil C_1 L/m\rceil,\quad
 h_w=\frac{c_0 a_q(w)^2}{D\sqrt{n B}},\quad
 \ell=3n-1,\qquad T=P^n B_n P^n .
$$
$n\asymp L/m$，$D>0$，$h_w\le c_0$。由 (2) 有 $1\le b_n\le C$。按[整段重复的中性比较 (5)](ribbon.md)，$T$ 的中性首值满足
$$
 \log\Lambda_0\le\log b_n+C n r^7 e^{-c n m}.                            \tag{4}
$$
该证明逐条连接边用正协方差及时间带截断，对每条边只用了强度不超过 $\beta$，故适用这里的非齐次权。总荷 $2q-1$ 的首值满足
$$
 \Lambda_{2q-1}\ge e^{-\ell E}\left(b_n+\tfrac n2\sum_w h_w a_q(w)^2\right).
                                                                            \tag{5}
$$
确实，在 $\Phi$ 的 Rayleigh 商中，两项对角元均至少为 $e^{-\ell E}b_n$。在两柱远端分别放荷 $q,q-1$，另一端放相反荷，增边后归一化荷积分不减。将两侧未连接时间长度先趋于无穷，按各自首投影就给出此界，分母的真空增量恰为 $b_n$。

对交叉项，将每个 $V$ 按 $U$ 的幂展开。所有 Fourier 矩阵元非负，保留恰有一个层取一次项、其余层均为常数项的贡献。一次项两侧的未连接本征值完全相同，故每一层都给出 $e^{-\ell E}\sum_w h_w a_q(w)^2/2$。这证明 (5)，没有把带荷柱当作自旋概率。

$T$ 为正自伴传递，固定总荷扇区 Fourier 矩阵元严格正。对相隔周期整数倍的单点 $2q-1$ 荷插入及相反插入，归一化衰减率即为 $\ell^{-1}\log(\Lambda_0/\Lambda_{2q-1})$。因中性首向量乘该单点字符后与相应扇区首向量的内积为正，先在固定 $r,q$ 作无限时间极限即可读出首值。嵌入和增边给 $E_{2q-1}(3r)$ 不超过这个衰减率。由 (4)–(5)，
$$
 E-E_{2q-1}(3r)
 \ge \frac{1}{\ell}\left[
 \log(1+c D\sqrt{n/B})- C n r^7 e^{-c n m}\right].                      \tag{6}
$$

由[相邻荷的侧边振幅 (7)](../lee/sparse.md)，$S_q\ge c r^{-5}$ 对所有 $q$ 成立。故 $D\ge S_q/\sqrt{8r+1}\ge c r^{-11/2}$。又 $c/r^2\le m\le C$，所以可固定 $C_1$ 使 (6) 的误差至多为对数项的一半，对所有 $r,q$ 一致。若 $D\sqrt{n/B}\le1$，(6) 给降幅至少为 $cD/\sqrt{nB}$。若 $D\sqrt{n/B}>1$，齐次连接所得的 $c D^2/B$ 已控制该量。合并得 (1) 首行。

## 回到偶数荷

将 (1) 首行分别用于 $q,q+1$。由整数荷凸性，
$$
 2E_{2q}(3r)\le E_{2q-1}(3r)+E_{2q+1}(3r)
 \le 4E_q(r)+\gamma_q(r)-c(A_q+A_{q+1}).
$$
这是第二行。第三行用 $B\le C L$、上述 $S_q$ 下界及[一荷能隙](scale.md) $m\ge c r^{-5/3} L^{-1/2}$。

临界性用在中性代价的红外行和、侧边振幅下界和一荷尺度估计。所有常数独立于荷，故允许先固定任意整数荷再增大截面。目前 (1) 中跨截面的降幅和同一截面的曲率还不能分离。即使把末行的保证值全给曲率，也没有达到 $r^{-1}$ 尺度。
