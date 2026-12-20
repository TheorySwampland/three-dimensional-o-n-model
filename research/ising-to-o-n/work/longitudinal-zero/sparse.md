# 稀疏二元观测只保留一个高斯方向

设 $P,Q$ 是固定实单点读数，平移不变态为 $\nu$，$P_i=P(s_i)$，$Q_i=Q(s_i)$。记 $D=[0,1)^3$，$D_R=RD\cap\mathbb Z^3$，下文只取 $R=2^n$。对二进子盒 $B\subset D$ 写
$$
 S_{R,B}(P)=R^{-5/2}\sum_{i\in RB\cap\mathbb Z^3}(P_i-\nu P_0),
                  \qquad S_R(P)=S_{R,D}(P).
$$
假设如下。

* 某个 $\eta>0$ 满足 $\eta\le P\le1-\eta$。对所有实有限支撑的 $b$，有
$$
     \nu\exp\left(\sum_i b_i(P_i-\nu P_0)\right)
        \le \exp\left(\frac C2\langle b,L^{-1} b\rangle\right)
$$
其中 $L$ 为三维正格点 Laplace 算子。
* 对任意有限组二进子盒，$S_R(Q)$ 与这些 $S_{R,B}(P)$ 联合收敛至中心高斯向量，二阶矩收敛，且极限中 $Q$ 的读数与每个 $P$ 的读数正交。

固定 $t>0$，取 $p=t^2/R^2$，只用充分大的 $R$。给定自旋后，在 $D_R$ 各点独立产生记录 $\omega_i$，
$$
 \Pr(\omega_i=0\mid s)=1-p,\quad
 \Pr(\omega_i=+\mid s)=pP_i,\quad
 \Pr(\omega_i=-\mid s)=p(1-P_i).
$$
则
$$
 \boxed{\qquad
        \lim_{R\to\infty}\left\|\mathbb E(S_R(Q)\mid\omega)\right\|_2=0.
 \qquad}                                                              \tag{1}
$$
这与[弱二值观测](../embedding/association/witness.md#二值弱观测)有同样的结论。区别在于一旦抽中某个点，信号可以有固定强度。因而可以让 $P$ 与 $1-P$ 同时对数凹，又让 $P$ 在任意给定次数的多项式空间内变化。

## 似然重叠

记 $a=\nu P_0$，$x_i=(P_i-a)/R$。取各点独立、三种概率分别为 $1-p,pa,p(1-a)$ 的参考测度 $\gamma$。如果 $a+Ru_i\in[\eta,1-\eta]$，记 $\mathcal L_u$ 为以 $a+Ru_i$ 代替 $P_i$ 时的记录密度。则精确地
$$
 \int \mathcal L_u\mathcal L_v\,d\gamma
     =\prod_i(1+\lambda u_i v_i),\qquad
                  \lambda=\frac{t^2}{a(1-a)} .
$$
这是因为单点两份密度在空记录下都为一，另两种记录的改变量分别是 $Ru_i/a$ 和 $-Ru_i/(1-a)$。特别地，上式等于
$$
                e^{\lambda\langle u,v\rangle}(1+O_t(R^{-1})),           \tag{2}
$$
其中常数允许依赖 $\eta$。确实 $|u_i|,|v_i|\le R^{-1}$，所有乘积的平方之和不超过 $1/R$。这些公式同时适用于 $x$ 和任一份二进小块上的平均信号。

## 消去高频

以 $P_l$ 记在边长 $2^{-l}R$ 的各个二进小块内取平均的正交投影，$Q_l=I-P_l$，这里投影的下标 $l$ 与单点读数的下标 $i$ 分开使用。$x'$ 是独立副本。由[高频估计](../embedding/association/rank.md#高频观测的消去)，可以选定 $l_0$，使对 $Q_{l_0}$ 的任意子投影 $T$，
$$
 \sup_{R\text{ 充分大}}\mathbb E\exp(\pm4\lambda\langle Tx,Tx'\rangle)<\infty,
 \qquad
 \lim_{l\to\infty}\limsup_R
   \mathbb E|e^{\lambda\langle Q_l x,Q_l x'\rangle}-1|^2=0.            \tag{3}
$$
这里也可以只用[二进块的平方迹估计](block.md)，不需要逐点渐近。简述原来的格林估计。次高斯矩阵为 $K_R=C R^{-2}L^{-1}|_{D_R\times D_R}$。在 $D$ 上按每格常数等距嵌入后，矩阵核为 $CR L^{-1}(i,j)$，在平方可积意义下收敛到牛顿核乘 $C$。这里用 $L^{-1}(i,j)\le C'/(1+|i-j|)$ 及远处渐近。因此 $\|K_R\|_{\rm HS}$ 一致有界，且 $\lim_{l\to\infty}\limsup_R\|Q_lK_RQ_l\|_{\rm HS}=0$。取 $K=T K_R T$，对独立副本先用一次次高斯界，再用标准高斯把二次式线性化后再用一次该界，得到
$$
 \mathbb E e^{s\langle Tx,Tx'\rangle}
            \le\det(I-s^2K^2)^{-1/2}\quad (|s|\|K\|_{\rm op}<1).
$$
取 $l_0$ 充分大即得 (3) 首式。重叠的二阶矩至多 $\operatorname{tr}K^2$，故结合四阶指数矩即得次式。

置 $B_R=S_R(Q)$。将 $B_R$ 截断到 $[-M,M]$ 并乘 $\mathbf1_{\{\|P_{l_0}x\|\le M\}}$，得 $U_R$。这一步的 $L^1$ 误差随 $M$ 增大一致趋零，因为 $B_R$ 有一致二阶界且 $P_{l_0}x$ 是固定个数的紧坐标。以 $\omega^{(l)}$ 表示给定自旋后改用 $P_lx$ 的观测。对任意 $|h|\le1$，$l\ge l_0$，
$$
 \begin{aligned}
 &\left|\mathbb E U_R\big(h(\omega)-h(\omega^{(l)})\big)\right|^2\\
 &\quad\le\big\|\mathbb E_s[U_R(\mathcal L_x-\mathcal L_{P_lx})]\big\|_{L^2(\gamma)}^2\\
 &\quad=\mathbb E\left[U_R U'_R e^{\lambda\langle P_l x,P_l x'\rangle}
               (e^{\lambda\langle Q_lx,Q_lx'\rangle}-1)\right]
                         +O_{t,M}(R^{-1}).
 \end{aligned}
$$
这里 $\mathbb E_s$ 对原自旋样本取平均。展开平方后四个重叠用 (2)，其中交叉重叠的指数与两份投影的重叠相同。乘积中的 $P_{l_0}$ 部分受截断控制，其余指数均用 (3)，故误差项一致，主项由 Cauchy 在先 $R$ 后 $l$ 的极限为零。

## 剩余的块平均

固定 $l$。对 $|h|\le1$，给定 $P_l x$ 后 $h(\omega^{(l)})$ 的条件期望是有界且一致 Lipschitz 的函数，常数与 $R,h$ 无关。事实上在每一点，概率平方根向量为
$$
          (\sqrt{1-p},\sqrt p\sqrt{a+Ru_i},
                          \sqrt p\sqrt{1-a-Ru_i}).
$$
它关于 $u_i$ 的导数范数为 $O_\eta(R\sqrt p)=O_\eta(t)$。乘积测度间的平方 Hellinger 距离至多为各点平方 Hellinger 距离之和，再用总变差界即可。

各小块的归一化指示函数是块常量子空间的一组标准正交基。$P_lx$ 的相应坐标为 $2^{3l/2}S_{R,B}(P)$，与 $B_R$ 有独立的联合高斯极限。在这个固定维数上，延拓上述 Lipschitz 函数并保持上界，在紧集上一致用有限网逼近，紧集外用紧性和 $B_R$ 的一致二阶界，给出
$$
               \sup_{|h|\le1}|\mathbb E B_R h(\omega^{(l)})|\to0.
$$
合并高频估计，对原观测先送 $R$，再送 $l$，最后送 $M$，得到 $\|\mathbb E(B_R\mid\omega)\|_1\to0$。因二阶矩随分布收敛，$B_R^2$ 一致可积。条件 Jensen 使条件均值的平方也一致可积，即得 (1)。
