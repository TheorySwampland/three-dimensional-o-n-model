# 软墙中单个真二荷核的平均直接读出峰谱

**研究推导，待复核。** 取[固定最高点](top.md)的三维临界自由 XY、常数 $\sigma>0$ 及 $R^{-\sigma}D_R\to0$ 的格距列。可缩小 $\sigma$，要求 $\sigma\le1/4$。记极限磁质量谱为 $\nu$，$a_R=X_R/R^3$，正向法距窗为 $f,h\in C_c^\infty((0,\infty))$，带切向截断的格点窗为
$$
           \ell_f(x)=\mathbf1_{\{|x'|_\infty\le LR\}} f(-x_1/R).
$$
用[时间杀死](soft.md)的 $\lambda_R=\log^2 R/R$、$q=p^2$ 及 $\Pi^q$。在自由逼近盒 $Q_n$ 启动根闭迹过程，初态为一，取
$$
                   V(x)=\lambda_R\mathbf1_{\{x_1\ge0\}} .
$$
以 $q=q(1)$ 写出下列随机核，$0$ 为格点原点，
$$
 \begin{aligned}
 U^q_0(x,y)&=q_0p_xp_y\langle z_0^2\bar z_x\bar z_y\rangle_{pJp},\\
 A_q(f,h)&=\frac{\lambda_R}{2R^3a_R}
             \sum_{x,y\in Q_n}\ell_f(x)U^q_0(x,y)\ell_h(y).
 \end{aligned}
$$
有
$$
\boxed{\quad
  \lim_{L\to\infty}\limsup_R\left|
        \lim_{n\to\infty}\mathbb E A_q(f,h)
      -\int\mathcal Lf(m)\,\mathcal Lh(m)\,d\nu(m)
      \right|=0 .
 \quad}                                                            \tag{1}
$$
$\mathcal L$ 为法向 Laplace 变换。每个 $A_q$ 都是同一张确定铁磁图的单个真二荷核乘正因子。和[硬峰矩阵](top.md)不同，逐样本有至多一个正特征值。无需在软墙边界上另取均匀随机剂量。

## 一张固定法向层

先在有限盒用[根闭迹衰减 (3)](../../non-gaussianity/interior/damping.md#二点和一访)，取期望有
$$
  \frac{\lambda_R}2\mathbb E U^q_0(x,y)
      =\int\lambda_R T_0\,e^{-V\cdot T}\,d\Pi^1_{xy}.
$$
绝对时间 $T_0\le1$，故可在右边先送 $n\to\infty$，用[普通桥紧性](image.md#不损失的方向)。固定步列下实际时间的联合密度收敛由只改有限点的真空配分比收敛，故保留时间也成立。以下记全格普通桥为 $\mu_{xy}$。

对一条路径记 $S_k=\sum_{z_1=k}T_z$，
$$
    d_k=\exp\big(-\lambda_R\sum_{j>k}S_j\big)
           -\exp\big(-\lambda_R\sum_{j\ge k} S_j\big),
    \qquad
    r(x)=x/(e^x-1),\quad r(0)=1 .
$$
有 $\sum_k d_k\le1$。第 $k$ 层每点取权 $d_k\,T_z/S_k$，$S_k=0$ 时全层取零。若再乘 $r(\lambda_R S_k)$ 则得到 $\lambda_R T_z e^{-\lambda_R\sum_{j\ge k}S_j}$。于是 (1) 左侧的核对应后者固定 $z=0$ 的读数。

先不用 $r$。写 $x=(-t,0)$，$y=(-s,w)$，$s,t\ge1$，置
$$
       U_{ts}(w)=\int (1-e^{-\lambda_R\sum_{j\ge0}S_j})\,d\mu_{xy}.
$$
对整张零层加和的读数为 $U_{ts}(w)-U_{t+1,s+1}(w)$。$U$ 不超过触及零层的质量，又至少为触及 $\lceil\eta R\rceil$ 层的质量乘 $1-\exp(-c\eta R\lambda_R)$，后者用[厚带估计](soft.md#穿过厚带)。先取格距极限再令 $\eta\downarrow0$，由[单面镜像](image.md)得[峰层 (2)](top.md#先只取最高层)的同一上界与极限。此处 $s/R,t/R$ 留在固定正紧区间，$w/R$ 有界。近重合端点用该文的统一上界即可。因而对整张零层可用该文 (3) 的分部求和。在切向截断中，同时平移两端后各层权重之和至多一。遗漏的点仍须触及切向远面，故[峰的切向截断](top.md#最高点的切向截断)逐项适用。这就证明了不用 $r$ 的 (1)。

## 没有单层剂量误差

函数 $r$ 介于零和一之间。考虑两窗非负的情况即可。把原先的第一端点移到原点，令第二端点为 $b$。$|b|\le C_{L,f,h}R$。对每个 $b$，全部第一端点此时分别选定一枚点 $z$，全部权重之和仍至多一。因此在 $Q_{AR}$ 外出过的路径对插入 $r$ 的误差至多贡献 $C_{L,f,h}/A$，$A$ 取足够大。这是由[镜面上界](image.md#不损失的方向)和滑动红外对每个 $b$ 付 $C a_R/A$。

对留在 $Q_{AR}$ 的路径，只须证明按有限测度
$$
        \frac1{X_R}\sum_{|b|\le C_{L,f,h}R}\mu_{0b}
$$
有 $\lambda_R\max_{|k|\le AR} S_k\to0$ 依测度成立。把 $S_k$ 换成仅计 $Q_{AR}$ 内的 $S_k^A$。对每个固定整数 $m$，
$$
 \frac1{X_R}\sum_{|b|\le C_{L,f,h}R}\int(S_k^A)^m\,d\mu_{0b}
                         \le C_{A,L,f,h,m}\,X_R^{m/2}.             \tag{2}
$$
确实，按路径次序切 $m$ 个实际时间，标记点为 $z_1,\ldots,z_m$，用 Ginibre 抬升每个余图，得
$$
   \int(S_k^A)^m\,d\mu_{0b}
        \le m!\sum_{z_1,\ldots,z_m}
              G(z_1)\prod_{i<m} G(z_{i+1}-z_i)G(b-z_m) .
$$
标记点在所给层的盒内，可重复。切口把当前一次停留分成两段，各段拼接只要求总时间可用，见[实际时间切口](../../non-gaussianity/intersection/response.md#时间与换终点)。最后一腿对 $b$ 求和为 $O_{A,L,f,h}(X_R)$。其余每腿对层求和至多 $C_A\sqrt{X_R}$。事实上由坐标单调性压到穿过起点的层，以 $g(j)=G(je_1)$ 上界，所得不超过 $C(1+\sum_{j\le 2AR}jg(j))$。$\sqrt{X_R}$ 以内用红外，外面用 $\sum_{j\le 2AR} j^2g(j)\lesssim_A X_R$，后者可按互不相交的一范数壳作面对角比较。于是得到 (2)。

由小 $D_R$ 假设，$\sqrt{X_R}\le R^{3/4+\sigma/4}$，故 $\lambda_R\sqrt{X_R}$ 至少按固定负幂趋零。取足够大的 $m$ 后 (2) 可对 $O_A(R)$ 层取并界。这给所需收敛，先令 $A\to\infty$ 再去切向截断，得到 (1)。

## 余下的一个环境比较

设 $\nu\ne0$。取非负非零 $f$ 及其正平移 $h(t)=f(t-c)$，$c>0$。在有限图上，定义两种环境概率
$$
    d\mathbb P_g(q)
       =\frac{A_q(g,g)}{\mathbb E A_q(g,g)}\,d\mathbb P(q),
                      \qquad g=f,h.
$$
[背景矩阵不等式 (2)](../../switch/background.md)说明 $U_0^q$ 不超过秩一矩阵 $F_{0x}^qF_{0y}^q$，这里用二次型序。因此至多有一个正特征值。逐项非负给出
$$
   \frac{\mathbb E A_q(f,h)}
         {\sqrt{\mathbb E A_q(f,f)\,\mathbb E A_q(h,h)}}
   \ \ge\ \int\sqrt{d\mathbb P_f\,d\mathbb P_h}.                     \tag{3}
$$
右端是两种环境概率的 Hellinger 亲和度。因而若 $\nu$ 支撑不止一个点，令 $n,R,L$ 依次趋于无穷，(1) 给出 (3) 左端趋于严格小于一的数。等价地，在 $L$ 充分大、$R$ 充分大、$n$ 充分大时，必可用某个仅看 $q$ 的事件以固定正差分辨两种端点窗。

但按[偏置损失 (2)](soft.md#偏置后的逐点损失)，这两种概率都满足
$$
              \sup_w\mathbb E_g(1-q_w)\le C R^{-\delta}.
$$
因为 $U_0^q=2\int T_0\,d\Pi^q$。特别，若比较事件换成 $[0,1]$ 值函数，对每个坐标的 Lipschitz 常数之和是 $o(R^\delta)$，则两种均值之差都趋零。这里还不能将这个结论扩展至任意可测事件，故 (3) 尚未排除多质量谱。
