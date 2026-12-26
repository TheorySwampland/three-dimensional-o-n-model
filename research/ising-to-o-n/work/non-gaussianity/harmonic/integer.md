# 全耦合图上一组实轴的整数局部极限

**研究推导，待复核。** 取[逐点固定实场](slice.md)的三维最近邻零场单位球面、固定有限 $N\ge3$、偶周期磁化率端点及周期热力学极限。沿 W 与可积二荷纪录取共同子列。读前 $k$ 个实轴的竖边总条数，记这些轴为 $A$，其余 $n=N-k$ 轴为 $B$。要求 $1\le k\le N-2$。两层独立时用 $\mathbb E$，写
$$
          H=\langle Y^A,(Y')^A\rangle,\qquad
          W=\langle Y,Y'\rangle,\qquad
          Z_N=\mathbb E e^W,\qquad
          d\mathbb Q_N=Z_N^{-1}e^W\,d\mathbb P^{\otimes2}.
$$
$M=v^\top Y,\ \Delta=M-M'$。仍取 $\tau=\eta^2$。记 $\mathcal L$ 为磁根剖面，$I_j^*=\int_{\mathbb R^j}\mathcal L(z)^2\,dz$。

## 指定一个整数

设 $m$ 取任意确定整数列，$2\tau m\to s\in(0,\infty)$。给定固定 $\beta\ge0$，则
$$
   \boxed{\qquad
    \frac{1}{2\tau Z_N}
       \mathbb E\left[\frac{H^{2m}}{(2m)!}
            e^{W-H+(1-\beta)|\Delta^B|^2/4}\right]
        \longrightarrow
    \left(\frac{2}{1+\beta}\right)^{n/2}
          \frac{\pi^{k/2}s^{k/2-1}}{\Gamma(k/2) I_N^*}\int_{\mathbb R^n}\mathcal L((\sqrt s,y))^2\,dy.
             \qquad}                                                \tag{1}
$$

$\beta=1$ 时，左端就是[实际端点表](../largefield/list.md#三份概率)中前 $k$ 轴合计恰有 $2m$ 条的概率除以格宽 $2\tau$。右端是主剖面律的前 $k$ 坐标平方和的密度在 $s$ 的值。任取固定正紧区间，(1) 以当前 $2\tau m$ 代入右端时误差一致趋零。

## 二次型的一根大特征值

定义
$$
      T=\tfrac\tau2(Y^{\mathsf T}Y'+(Y')^{\mathsf T}Y),\qquad
                       x=\eta(M+M')/2 .
$$
在 $\mathbb Q_N$ 下，$(T,x,\Delta)$ 对共同正交旋转不变，矩阵作共轭。由[全耦合模式极限](../largefield/flux.md#两层场的正交分解)及[按幂控制的余项 (3)](slice.md#一个全耦合图上的矩界)，
$$
 \begin{aligned}
             (x,\Delta)&\Longrightarrow(U,G),\\
      \big\|\|T-xx^{\mathsf T}\|_{\rm op}\big\|_{L^p(\mathbb Q_N)}
                              &\lesssim_p\tau^c \quad(1\le p<\infty).
 \end{aligned}                                                       \tag{2}
$$
$U$ 有密度 $\mathcal L^2/I_N^*$，$G$ 为独立标准 $N$ 维高斯。第二行对对角元直接使用所引估计，再用两坐标的归一和极化。差模式另有
$\sup_R\mathbb E_{\mathbb Q_N}e^{a|\Delta|^2}<\infty$ 对任意 $a<1/2$ 成立。

令
$$
      \rho_R(t)=\tau^{-1}\,\mathbf1_{\{t>0\}}
                      \frac{(t/\tau)^{2m} e^{-t/\tau}}{(2m)!}.
$$
这是一份 Gamma 概率密度，集中在 $s$，上确界为 $O_s(\tau^{-1/2})$，在 $[s/2,2s]$ 之外的上确界指数小。由 Stirling 公式及密度在峰两侧的单调性即可。在 (1) 的原图分子中将第二层前 $k$ 轴一起反号，不改 $W-H,\Delta^B$。于是正负两半相等，左端正好是
$$
        \mathbb E_{\mathbb Q_N}
             \rho_R(\operatorname{tr}(\Pi_A T))\,e^{(1-\beta)|\Delta^B|^2/4} .
                                                                    \tag{3}
$$
不能忽略负半轴的一份质量。

## 在共同旋转中积分

在 (3) 中先作一次独立共同旋转，前 $k$ 轴变为均匀 $k$ 维子空间 $E$，两项分别用 $\operatorname{tr}(\Pi_E T)$ 及 $|\Delta|^2-|\Pi_E\Delta|^2$ 计算。由 (2) 的任意固定阶界，可限于
$\|T-xx^{\mathsf T}\|\le s/(8k)$。事实上例外概率可取为 $\tau$ 的任意固定正幂，用 Hölder 及 $\rho_R$ 的上确界即可去掉。

取 $T$ 最大特征值 $\lambda$ 的单位列 $e$。以 $q=|\Pi_E e|^2$ 分解
$$
       E=E_0\oplus\operatorname{span}\{\theta\},\qquad
       \theta=\sqrt q\,e+\sqrt{1-q}\,w .
$$
$q$ 取 Beta$(k/2,n/2)$ 律。$w$ 为 $e^\perp$ 中均匀单位列，给定它后 $E_0$ 是 $e,w$ 共同正交补上的均匀 $(k-1)$ 维子空间，$(w,E_0)$ 独立于 $q$。这是由固定 $e$ 的正交群对称性和标准高斯方向的平方投影分布得到的。于是
$$
    \operatorname{tr}(\Pi_E T)=r_0+r+q(\lambda-r),
               \quad r_0=\operatorname{tr}(\Pi_{E_0} T),
               \quad r=w^{\mathsf T}T w .
$$
由特征值交错和上面的误差界有 $|r|+|r_0|\le s/8$。给定 $w,E_0$，在 $t\in[s/2,2s]$ 上，压缩迹的密度为
$$
       \frac{\mathbf1_{\{0<q<1\}}q^{k/2-1}(1-q)^{n/2-1}}
                             {\mathrm B(k/2,n/2)(\lambda-r)},
                \qquad q=\frac{t-r-r_0}{\lambda-r}.
                                                                    \tag{4}
$$
$\lambda\le r$ 时在这段上为零。关键是 $n\ge2$，故密度一致有界。确实 $q^{k/2-1}/(\lambda-r)=q^{k/2}/(t-r-r_0)$。差模式因子只须在当前 $q$ 对应的 $E$ 处计算，整个被积式由 $C_s e^{|\Delta|^2/4}$ 控制。于是可以先把 $t$ 上的积分限制在这段内，也可以把 $|\Delta|$ 截到固定大数。

在 (2) 的联合极限中，$\lambda\to |U|^2$，$r,r_0\to0$，而 $\rho_R(t)dt$ 趋于点质量 $\delta_s$。因为 $|U|^2$ 没有原子，极限在 $\lambda=s$ 的可能不连续性不影响计算。更具体地，可将 (2) 与独立的 Gamma 变量一起取几乎处处收敛的表示。在 $|U|>0$ 处，首特征方向趋于 $U/|U|$，符号可用 $x$ 定向。对 $w,E_0$ 的积分用把极限方向送到当前首方向并趋于恒等的正交映射，即可由上述上界通过极限。

极限中 $G$ 独立且旋转不变，故差模式因子平均后给 $(2/(1+\beta))^{n/2}$。(4) 其余部分正是 $|\Pi_A U|^2$ 在 $s$ 的密度，按 $\mathbb R^k$ 极坐标即得 (1)。该密度在正半轴连续，故也得到所说的紧区间一致性。
