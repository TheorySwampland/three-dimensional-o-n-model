# 由两份同形测试恢复一端对整张真面的预测

**条件推导，待复核。** 三维最近邻自由 XY，$\beta_\chi$，假设[标准柱曲率 H](../../os/vector/twist.md)。不要求标度极限。只问一对互为镜像的测试的平均条件协方差，便可在一端留下任意真记录。

## 结论

令 $M$ 为一张格点坐标整面的真角，$\vartheta$ 为关于它的反射。$A$ 为负侧边长至多 $C_0 R$ 的立方体内一组真角，距 $M$ 至少 $c_0 R$。常数只用 $C_0,c_0$ 和 H 的常数。

* $S$ 是从 $A$ 产生的任意标准 Borel 报告，包括所用的公开计划。$X=X(A,S)$ 是任意实读数，$|X|\le1$。
* 在正侧 $\vartheta A$ 上用**同一规则**得到 $T,X'$。两侧的私有随机数彼此独立，独立于整个自旋表。例如 $S$ 读随机位置的全部真角，$T$ 按独立计划读镜像位置。
* $B$ 是 $M$ 及正半空间中的任意真实记录，可再用私有随机数。

记 $\delta= E|\operatorname{Cov}(X,X'\mid S,T)|$。则
$$
 \boxed{\qquad
      E\big|E[X\mid S,B]-E[X\mid S]\big|
                             \le C\delta^{1/6}.
        \qquad}                                                     \tag{1}
$$
左边可把绝对值换成平方，右边乘二。特别，若 $B$ 是一只固定有隙的真立方体，则
$$
        \|E[X\mid B]\|_2
              \le \|E[X\mid S]\|_2+C\delta^{1/12} .                 \tag{2}
$$
这由先补给 $S$ 再用收缩即得。

## 两份反对称张量

记 $\pi$ 是 $M$ 的真律。用[分离两端的乘积支配及迹类分解 (1)](../../ising-ii/compact.md#不同参考律之间的分解)，有概率参考 $\alpha,\zeta$ 及统一 $K$，使 $A,M$ 的联合密度 $k(a,m)$ 相对 $\alpha\otimes\zeta$ 满足
$$
      0\le k\le K,\qquad
          \|k:L^2(\zeta)\longrightarrow L^2(\alpha)\|_{S_1}\le K .
                                                                    \tag{3}
$$
两项原先若用不同的参考，每端各取二者的等权混合。密度上界只损四倍。核的转换在两个输入输出各乘一次原参考相对混合的密度，每个转换的算子范数至多 $\sqrt2$，故迹范数也只损常数。特别 $d\pi/d\zeta\le K$。可在有限反射对称自由盒中作全部论证，也可用[无限整面分隔](../../ising-ii/plane.md)及[全格的分离界](../../ising-ii/compact.md#格点和磁场芽)。

再由同一乘积支配，选 $S,T$ 上的共同参考概率 $\nu$，使其联合密度 $k_0(s,t)$ 相对 $\nu\otimes\nu$ 至多 $K$。确实可先对 $A,\vartheta A$ 取两端参考，镜像识别后取混合，再用相同的私有通道推出。使 $\nu$ 还包含将 $\alpha$ 送入 $S$ 通道所得参考的一半，只增加 $K$ 的常数倍。因而 $S,M$ 的密度相对 $\nu\otimes\zeta$ 也有统一上界。

记 $l_s,r_s$ 为关于 $\nu\otimes\pi$ 的两项密度，
$$
    l_s(m)=\frac{dP_{S,M}}{d(\nu\otimes\pi)},\qquad
    r_s(m)=l_s(m) E[X\mid S=s,M=m].
$$
有 $\int\|l_s\|_{L^2(\pi)}^2d\nu(s)\le C$。确实若 $a(s,m)$ 是关于 $\nu\otimes\zeta$ 的联合密度，$b=d\pi/d\zeta$，则左边是 $\int a^2/b\,d\nu d\zeta\le \|a\|_\infty$，零分母处填零。$\|r_s\|_2\le\|l_s\|_2$。

在实空间 $L^2(\pi)$ 的二阶外幂中令
$$
             w_s=l_s\wedge r_s,\qquad
       f\wedge g=(f\otimes g-g\otimes f)/\sqrt2 .
$$
它有可积范数。由给定 $M$ 后两侧条件独立、反射同律，$k_0(s,t)=\langle l_s,l_t\rangle$，另三项 $\langle r_s,l_t\rangle,\langle l_s,r_t\rangle,\langle r_s,r_t\rangle$ 分别是乘上 $X,X',XX'$ 的密度。故
$$
    \langle w_s,w_t\rangle
        = k_0(s,t)^2\operatorname{Cov}(X,X'\mid S=s,T=t),\qquad
    \iint |\langle w_s,w_t\rangle|\,d\nu(s)d\nu(t)\le K\delta .
                                                                    \tag{4}
$$
$k_0=0$ 时四项密度均为零。若 $u(s)=\int l_s d\pi$，对 $h\in L^2(\pi)$ 还有
$$
      \langle w_s,1\wedge h\rangle
                       =u(s)^2\operatorname{Cov}(X,h(M)\mid S=s).
                                                                    \tag{5}
$$
这一步使两张独立计划的平均估计控制一张实际计划。没有把 $s=t$ 代入零测集上的条件密度。

## 只在镜面截秩

由分隔和收缩，(1) 只需证 $B=M$。左边是有号测度
$$
         E[(X-E[X\mid S])\mathbf1_{\{(S,M)\in\cdot\}}]
$$
的全变差质量。对 $0<\epsilon\le1$，$u<\epsilon$ 的部分至多付 $2\epsilon$。其余部分取任意联合测试 $|H(s,m)|\le1$，在 (3) 的右奇异向量中取前 $n$ 枚 $h_1,\ldots,h_n$（不够则只取非零项）。对 $H(s,\cdot)$ 在 $L^2(\zeta)$ 中投影，所得为
$$
            H_n(s,m)=\sum_{j=1}^n d_j(s) h_j(m),
                 \qquad \sum_j d_j(s)^2\le1 .
$$
以 $H_n$ 代 $H$ 的代价至多 $2K/\sqrt n$。事实上将 (3) 分成前 $n$ 项与余核，积分用 $\alpha(da)P(ds\mid a)\zeta(dm)$。读数 $X-E[X\mid S]$ 与 $u\ge\epsilon$ 的限制均只读 $a,s$，所以前 $n$ 项对误差为零。余核二阶范数至多 $K/\sqrt n$，用 Cauchy 即可。

按 (5)，投影项只需估计
$$
 \left|\sum_{j=1}^n\left\langle
       \int \frac{\mathbf1_{\{u\ge\epsilon\}}d_j(s)}{u(s)}
                              w_s\,d\nu(s),\ 1\wedge h_j
                      \right\rangle\right|
                 \le C\sqrt{n\delta}/\epsilon .
$$
确实各 $1\wedge h_j$ 的平方范数至多 $K$。左槽向量平方范数之和展开后，由 $\left|\sum_j d_j(s)d_j(t)\right|\le1$ 与 (4) 上控为 $K\delta/\epsilon^2$。对 $j$ 作 Cauchy 即得。总费用为
$$
       2\epsilon+2K/\sqrt n+C\sqrt{n\delta}/\epsilon .
$$
取 $n=\lceil\delta^{-1/3}\rceil,\ \epsilon=\delta^{1/6}$，即证 (1)。在 $\delta=0$ 时先放大为任意小正数。

## 一端是一张任意观测

若 $A$ 还产生一张报告 $U$，允许与 $S$ 使用相同私有数，正侧镜像用同一规则，仍只要求两侧私有数彼此独立。取
$$
       \delta_*=\sup_{|f|\le1}
        E|\operatorname{Cov}(f(S,U),f(T,U')\mid S,T)| ,
$$
上确界只取实函数。则
$$
 \boxed{\quad
   E\|\mathcal L(U,B\mid S)-\mathcal L(U\mid S)
                            \otimes\mathcal L(B\mid S)\|_{\rm TV}
                       \le C\delta_*^{1/8}.
 \quad}                                                             \tag{6}
$$
总变差按事件差的上确界。仍先换 $B=M$。与上节相同，此时测试为 $H(s,z,m)$，$z$ 为 $U$ 的值。在积分中以 $H(s,U,M)$ 减去对 $z$ 按给定 $s$ 的真实条件律作的平均。在第二项引入一份给定 $s$ 独立重抽的 $U$，于是同一投影余核仍只付 $2K/\sqrt n$。$u<\epsilon$ 仍只付 $2\epsilon$。

投影后第 $j$ 项取 $X_j=d_j(S,U)$，$|X_j|\le1$，在 (4)、(5) 中取代 $X$。若包含私有随机数，即在 $r_s$ 中取给定 $S,M$ 的条件均值。逐个 $j$ 用 (4)，积分中权为 $\mathbf1_{\{u\ge\epsilon\}}/u$，故单项至多 $C\sqrt{\delta_*}/\epsilon$。取 $\epsilon=\delta_*^{1/8},\ n=\lceil\delta_*^{-1/4}\rceil$ 即得 (6)。

(1) 可用于任意有限组磁窗的特征指数，只需分别取正弦、余弦。实指数有统一更高矩时可以先作固定截断再去截断。(6) 可用于有私有噪声的整份磁窗。这里只需要两侧采用同一测试，不要求观测的整个联合核先在两端收敛。
