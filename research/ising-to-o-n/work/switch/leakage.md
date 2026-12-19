# 二点平方和留在微观尺度的热响应

[高通场的复配分函数](phase.md)假定二点平方和全部进入普通磁场极限。这里去掉该限制，求出剩余平方和对淬火热律的影响。结论包含全部格点位置及颜色指标的矩张量，用的是二次范数。证明用到[多个独立副本的重叠白噪声](white.md)。同一外部噪声上的逼近能辨认对数正态随机因子，避免从全部整数矩推断对数正态分布。

## 设定

采用[重叠白噪声](white.md)的假设和记号。 $X=d_R Y$，单分量协方差 $A_X=d_R^2 A$。把坐标嵌入 $L^2$，用 $C_R=A_X\otimes I_N$ 记全颜色协方差。两种情形均有
$$
C_R\longrightarrow C\quad\text{于算子范数},\qquad
\operatorname{tr} C_R^2\longrightarrow\operatorname{tr} C^2+a .
$$
若 $B_R$ 有界，要求磁场极限为高斯，$C$ 是该场的全颜色协方差，$a=Nb$。若 $B_R\to\infty$，则 $C=0$，$a=N$，**不要求原磁场高斯**。有限平方和时算子范数收敛见[互离时刻的张量逼近](white.md#互离时刻上的张量逼近)。写 $\lambda=\|C\|_{\rm op}$，若 $\lambda=0$ 就把 $1/\lambda$ 读作无穷。

取与[高通场](phase.md)相同的固定有限秩分块投影 $P=P_k$，$D=I-P$，$\eta$ 为独立标准实高斯向量。各投影均逐颜色作用。先送格距趋零，再送网格精度 $k$ 趋无穷。下文的收敛、误差消失及有界性均指这种两步极限。有限格点上定义
$$
K=D C_R D,\qquad v=\operatorname{tr}K,\qquad
Q_P(X)=\|PX\|^2-\operatorname{tr}(P C_R).
$$
有 $\|DX\|^2-v=-Q_P(X)$，且
$$
\|K\|_{\rm op}\to0,\qquad \operatorname{tr}K^2\to a.
\tag{1}
$$
后一式可先用固定秩 $P$ 展开 $\operatorname{tr}K^2=\operatorname{tr} C_R^2-2\operatorname{tr}(P C_R^2)+\operatorname{tr}((P C_R P)^2)$，再用 $C$ 属于 Hilbert–Schmidt 类。

## 结论

取复参数 $z$ 及固定有限组 $L^2$ 测试的复组合 $u$。设
$$
Z_j(z,u)=\mathbb E_X X^{\otimes j}
 \exp\left(z\eta\cdot DX-z^2v/2+u\cdot X\right),\qquad
C_z=C(I+z^2 C)^{-1}.
$$
取从零点延拓的行列式分支，记
$$
\begin{aligned}
Z_*(z,u)&=\det{}_2(I+z^2 C)^{-1/2}
          \exp(u\cdot C_z u/2),\\
S&=\eta\cdot K\eta-\operatorname{tr}K,\qquad
L(z)=\exp\left(z^2 S/2-a z^4/4\right).
\end{aligned}
$$
这里 $C$ 已含全部颜色。令 $T_j(z,u)$ 为均值 $C_z u$、协方差 $C_z$ 的 Wick 矩张量。另令 $\mathcal T_j(z,u)$ 为如下均值及协方差的 Wick 矩张量
$$
m=P C_z u+ z K\eta,\qquad
\Sigma=P C_z P+K.
\tag{2}
$$
格点空间与连续空间按等距嵌入理解。特别是两项 $P C_z u$、$P C_z P$ 中的 $P$ 可直接用格胞上的分块投影。双线性公式用于复参数，范数按共轭内积。

**定理。** 在 $|z|<1/\sqrt\lambda$ 及任意有限维的 $u$ 空间内，任一紧集 $E$ 上有
$$
\boxed{\displaystyle
 \lim_{k\to\infty}\limsup_{R\to\infty}
 \mathbb E_\eta\sup_{(z,u)\in E}
 \left\| Z_j(z,u)-Z_*(z,u)L(z)\mathcal T_j(z,u)\right\|^2=0 .
}\tag{3}
$$
同样结论适用于所有固定阶参数导数。在 $B_R\to\infty$ 时可再把指数内的 $u\cdot X$ 换为 $u\cdot Y$，右边的 $Z_*(z,u)$ 换为原磁窗的极限矩母函数 $\mathbb E e^{u\cdot\Phi}$，张量仍按 $X$ 读取，此时 $C_z=0$。

在实 $z$、$u=0$ 下，去掉配分函数后，淬火热均值和协方差满足
$$
\begin{aligned}
\left\|\langle X\rangle_{z,\eta}-zK\eta\right\|&\to0,\\
\left\|\operatorname{Cov}_{z,\eta}(X)-C_z-K\right\|_{\rm HS}&\to0,\\
\|\langle X\rangle_{z,\eta}\|^2&\to a z^2 .
\end{aligned}\tag{4}
$$
各式均依概率，且在实紧子区间上一致。由 (1)，$S\Rightarrow\mathcal N(0,2a)$，且 $\|K\eta\|^2\to a$ 依概率。于是 $L$ 及其倒数的紧集上确界依概率有界，(4) 由 (3) 除以 $Z_0$ 得到。在发散尺度上，原磁窗的淬火极限保持不变，配分函数却有非平凡的随机极限。

对有限平方和且 $C\ne0$ 的高斯候选，在 $u=0$ 下，(3) 给出
$$
\kappa_4(\eta\cdot DX)\ \longrightarrow\
6\big(\operatorname{tr} C^2-a\big)
\tag{5}
$$
依概率，左边只取热累积量。这是 $\log Z_0$ 在零点的四阶导数。因而微观残留和宏观高斯核给出相反的符号。沿虚轴 $z=\mathrm i q$ 趋近首个极点时，$L$ 与倒数仍依概率有界。由此[虚极点的局部有界性检验](phase.md#虚极点)同样适用。

## 双层压力

独立副本之间令 $W_{ij}=X^{(i)}\cdot X^{(j)}$。由[重叠白噪声](white.md)，对任意固定个数的独立层，
$$
W_{ij}\ \Longrightarrow\ U_{ij}+V_{ij}\quad(i<j),
\qquad
U_{ij}=\sum_\ell c_\ell g_\ell^{(i)}g_\ell^{(j)} .
\tag{6}
$$
其中 $c_\ell$ 为 $C$ 的特征值，$g$ 是各磁窗对应的标准高斯，$V_{ij}$ 为相互独立且独立于所有磁窗的 $\mathcal N(0,a)$。约定 $C=0$ 时 $U_{ij}=0$。所有固定阶混合矩也收敛。

由[双层压力的延拓](overlap.md#高斯候选下到首个极点)同样得到
$$
\mathbb E e^{t W_{12}}\ \longrightarrow\
\exp(a t^2/2)\det(I-t^2 C^2)^{-1/2},
\qquad |t|<1/\lambda .
\tag{7}
$$
确切地，在该页的记号中，$h$ 的极限比只用磁窗时多 $2at/N$，$F^2$ 多 $2a/N$，都是由 (6) 的独立高斯项在两对倾斜下直接算出。它们仍在任一极点内紧区间上有界，故同一个常微分不等式继续有效。若 $C=0$，这恰好允许任意有限 $t$。此处只用正的层间耦合和零场。

下文用 $M_j(\mu,r)$ 表示均值 $\mu$、方差 $r$ 的标量高斯按 Wick 展开所得 $j$ 阶矩，允许复参数。张量间的点积 $\cdot$ 始终按双线性记。

## 两个平方范数

令 $\widehat Z_j(z,u)=Z_*(z,u)L(z)\mathcal T_j(z,u)$。先证明 $Z_j$、$\widehat Z_j$ 的噪声平方范数期望都趋于
$$
|Z_*(z,u)|^2 e^{a|z|^4/2}
\sum_{\ell=0}^{j}\binom j\ell
  \|T_\ell(z,u)\|^2 M_{j-\ell}(a|z|^2,a).
\tag{8}
$$
对真实读数 $Z_j$，按[高通场的二阶计算](phase.md#二阶噪声矩)，平均 $\eta$ 后被积项为
$$
W_{12}^j
\exp\left(
 -z^2 Q_P(X^{(1)})/2-\bar z^2 Q_P(X^{(2)})/2
 + |z|^2 X^{(1)}\cdot D X^{(2)}
 +u\cdot X^{(1)}+\bar u\cdot X^{(2)}
\right).
$$
固定 $P$ 时，(7) 和[差场积分界](phase.md#一个差场积分界)给出一致可积性。格距极限用 (6)。随后 $P\to I$，两个磁窗的高通重叠趋零，但白噪声项 $V_{12}$ 保留。此步的一致可积性与[高通场的两步极限](phase.md#两步极限)相同，额外的高斯 $V_{12}$ 有任意实指数矩。在极限中 $V_{12}$ 因 $e^{|z|^2V_{12}}$ 倾斜而变成均值 $a|z|^2$ 的高斯。将 $(U_{12}+V_{12})^j$ 展开，低频 $U_{12}^\ell$ 的倾斜读数给出 $\|T_\ell\|^2$，即得 (8)。

对 $\widehat Z_j$，由 (1) 及高斯平方的乘积公式，任意固定常数 $c$ 下
$$
\mathbb E e^{c S}\longrightarrow e^{a c^2}.
$$
可在复紧集上取极限，因足够小的 $\|K\|_{\rm op}$ 保证行列式展开收敛，三阶起的余和受 $O_c(\|K\|_{\rm op}\operatorname{tr}K^2)$ 控制。因而 $\mathbb E|L(z)|^2\to e^{a|z|^4/2}$，$L$ 的任意阶绝对矩在紧集上一致有界。

由 (2)，低频和高频的张量槽正交。固定 $\ell$ 个低频槽，其部分在 Hilbert 张量范数中趋于 $T_\ell$。高频 $r=j-\ell$ 个槽的平方范数等于
$$
\mathbb E_{G,G'}\left[
   (zK\eta+G)\cdot(\bar z K\eta+G')\right]^r ,
$$
这里期望作用于整个 $r$ 次幂，$G,G'$ 为独立协方差 $K$ 的实高斯。内部点积中的 $|z|^2\|K\eta\|^2$ 在所有固定阶均值下趋于 $a|z|^2$，两个交叉项在同样意义下趋零，因为方差含 $\operatorname{tr}K^3\to0$。$G\cdot G'$ 独立于 $\eta$，它的矩趋于 $\mathcal N(0,a)$ 各矩，由 $\det(I-t^2K^2)^{-1/2}$ 展开即得。故该条件平方范数在任意有限阶均值下趋于 $M_r(a|z|^2,a)$。对低频槽的位置求和并乘上 $|L|^2$ 得 (8)。

## 同一噪声上的内积

还需识别 $\mathbb E_\eta[ Z_j(z,u)\cdot\widehat Z_j(w,v')]$。先取 $z$ 实，$w^2$ 纯虚，$u,v'$ 任意。直接将 $\eta$ 平移 $zDX$，得到
$$
Z_*(w,v')\,\mathbb E_{X,\eta}
\left[
 e^{-z^2 Q_P(X)/2+u\cdot X}
 L(w;\eta+zDX)\,
 X^{\otimes j}\cdot\mathcal T_j(w,v';\eta+zDX)
\right].
\tag{9}
$$
其中分号后特记正在使用的噪声。实 $z$ 时配方严格成立，$w^2$ 纯虚保证 $L$ 在任何实平移下的模有确定上界。

关键是
$$
X\cdot K X\to a,\qquad
X\cdot K\eta\to0
\tag{10}
$$
均在所有固定阶均值下。第一式把 $X=X^{(1)}$ 固定后，$X\cdot KX$ 等于 $(X^{(1)}\cdot D X^{(2)})^2$ 对第二份的期望。取 $p$ 次幂就有 $p$ 个独立的其他层，按 (6) 先取格距极限再送 $P\to I$，剩下 $p$ 个相互独立的 $V_{1i}^2$，故各次矩趋于 $a^p$。第二式条件于 $X$ 后是方差至多 $\|K\|_{\rm op}X\cdot KX$ 的高斯。由 (10)，平移后
$$
S(\eta+zDX)=S(\eta)+z^2a+o(1).
$$
同时高频的 $r$ 个槽同 $X^{\otimes r}$ 的收缩是
$$
M_r\left(w X\cdot K\eta+w z X\cdot K X,\ X\cdot K X\right)
 \longrightarrow M_r(a w z,a).
$$
以上误差均可乘上 (9) 中其余因子再取极限。理由是固定 $P$ 时 $Q_P$ 下界一致，取完格距极限后，中心化高斯平方的负指数有任意固定实正倍数矩，且对投影一致有界。低频收缩是 $PX$ 的固定阶多项式，在格距极限后所需线性项的方差及二次项的矩均有界。具体地，二次项的高斯矩阵为 $C^{1/2}P C_w P C^{1/2}$，迹范数至多 $\|C\|_{\rm HS}\|C_w\|_{\rm HS}$，由 Schatten 类的 Hölder 不等式即得。

由 (9)、(10)，$L(w)$ 剩余的噪声平均为一的极限，平移多出 $e^{a z^2 w^2/2}$。低频收缩由高斯二次倾斜计算。于是混合内积的极限是
$$
Z_*(z,u) Z_*(w,v') e^{a z^2 w^2/2}
\sum_{\ell=0}^{j}\binom j\ell
 \big(T_\ell(z,u)\cdot T_\ell(w,v')\big)
 M_{j-\ell}(a z w,a).
\tag{11}
$$

该式解析延拓至 $z,w$ 均在开圆盘内。为明确两步极限的用法，(8) 的证明给出紧集上的一致界。具体地，先在固定 $k$ 下由稍大参数的指数矩控制真实读数，再把格距极限移入稍大复球的体积积分，连续端按高斯二次式上界送 $k\to\infty$。平方模的平均值不等式即给出所需界，预测读数直接由 (1) 即可。于是由 Cauchy–Schwarz，混合内积在任意穷尽紧集上沿充分慢的对角序列局部一致有界。若两步极限的解析延拓失败，可在失败点选出 $k\to\infty$，再对每个 $k$ 取任意充分大的 $R$，同时确保上述界在前若干个紧集上成立，以及已证明的收敛在两条参数线上的前若干个稠密点成立。抽取解析收敛子列，极限由对两个变量分别使用恒等定理唯一确定为 (11)，矛盾。这里含 $L(w)$ 的有限格点噪声积分只需在指定紧集上解析，由 (1) 保证。

取 $w=\bar z$、$v'=\bar u$，(11) 正是 (8)。结合两个平方范数的极限，得 (3) 的逐点结论。用相同的局部平均值界和 Cauchy 公式得到紧集及导数版本。若 $B_R\to\infty$ 且外加 $u\cdot Y$，(6) 的所有 $V_{ij}$ 与原磁窗独立，各处的指数矩仍由原磁窗的次高斯性控制。低频张量的正阶项全为零，原磁窗的指数矩作为标量因子保留，故得所述变形。

## 范围

式 (4) 精确分离了不可由有限个宏观方向检测的均值与协方差，且由同一 $\eta$ 给出了近似。特别地，
$$
\big\| \operatorname{Cov}_{z,\eta}(X)-C_R-(C_z-C)\big\|_{\rm HS}\to0.
$$
此处 $\|C_R-C-K\|_{\rm HS}\to0$ 来自固定秩分解和 $C$ 的平方可和性。并不能据此对整个格点空间取迹。$C\ne0$ 时，本页没有建立虚极点处的局部有界性，故还没有得出排除高斯候选的结论。
