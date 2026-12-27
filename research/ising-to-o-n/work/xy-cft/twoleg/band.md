# 低能态的量子一荷项与平均能量的最优幂

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。使用[真壁上的迹类算子 (3)–(8)](matrix.md)、[整个时间板 (1)](../stress/sandwich.md)与[一步正转移](../../ward/flux/gap.md)。不要求 W。取时间零真面律 $\pi$，在 $L^2(\pi)$ 上真空为 $\Omega=1$，一步转移为 $T$，$H=-\log T$，零谱的能量记为无穷。将 $D_h=\Pi\cap Q_h$ 上的量子因子按[真面表示](../../ising-ii/plane.md#平面平方根态的局部实现)嵌入。$s_0^\alpha$ 表示中心单点乘子。$a_t,d_t$ 及 $M_h^\alpha$ 用[双端展开](matrix.md#结论)的记号，$\rho_h$ 为片内真空约化。

## 允许任意参考的谱带

设 $\mathcal E$ 为辅助 Hilbert 空间，$X$ 为片内与辅助的联合收缩。对片内迹类 $D$ 记
$$
              X[D]=(\operatorname{Tr}(D\,\cdot)\otimes
                           \operatorname{id}_{\mathcal E})X .
$$
设 $\mathsf P=1_{[0,B/R]}(H)\otimes I_{\mathcal E}$，$1\le h\le R$。则
$$
 \boxed{\begin{aligned}
    &\left\|\mathsf P\left[
       X-I\otimes X[\rho_h]
            -2\sum_{\alpha=1}^2 s_0^\alpha\otimes X[M_h^\alpha]
                          \right]\mathsf P\right\|
        \le C_B\frac{a_R}{a_h}\sqrt{\frac{d_R}{d_h}},\\
    &\|\mathsf P(X-I\otimes X[\rho_h])\mathsf P\|
                                      \le C_B\frac{a_R}{a_h}.
 \end{aligned}}                                                     \tag{1}
$$
若在自旋共同反号下 $X$ 为奇，第一行的平方根可换成 $d_R/d_h$。系数 $M_h^\alpha$ 不随谱带而变。等价地，对于带内复单位态 $\psi$，包括带有参考的态，令 $\rho_{h,\mathcal E}(\psi)$ 为其在方片与参考的约化，$\rho_{\mathcal E}(\psi)$ 为参考约化，$\sigma^\alpha$ 为参考上的迹类泛函
$\operatorname{Tr}(\sigma^\alpha F)=\langle\psi,s_0^\alpha\otimes F\,\psi\rangle$。则
$$
      \left\|\rho_{h,\mathcal E}(\psi)-
                   \rho_h\otimes\rho_{\mathcal E}(\psi)
                  -2\sum_{\alpha=1}^2 M_h^\alpha\otimes\sigma^\alpha
                                                   \right\|_1
                       \le C_B\frac{a_R}{a_h}\sqrt{\frac{d_R}{d_h}}.
                                                                    \tag{2}
$$
这里无须限制参考的维数。更一般的混态可引入纯化后取部分迹。

## 通过两侧时间板

令 $l=16R$。在 $-l,l$ 之间，把切口插入换为给定 $S_R=\partial Q_R$ 后的预测。对任意有界算子值壁函数 $W(S_R)$，其时间板核的范数至多
$$
                         C E^{\rm free}_{Q_{4R}}\|W(S_R)\|.
                                                                    \tag{3}
$$
事实上，对任意两端向量值波函数 $f,g$，积分配对的绝对值由标量板上 $\|f\|,\|g\|$ 和中间读数 $\|W\|$ 的配对上盖。将[整板估计 (1)](../stress/sandwich.md#重复相乘)用于该非负读数即可。该证明在读数碰到本张壁时直接保留它而不再作条件平均，两次相邻复制的四倍盒仍互离。

假设 $R\ge C_0 h$，$C_0$ 充分大。以 $L_R$ 表[迹类壁读数 (3)](matrix.md#真壁上的迹类读数)。对 (1) 第一行方括号中的算子 $Y$，$(T^l\otimes I)Y(T^l\otimes I)$ 的壁函数恰为
$$
            W=X[L_R-\rho_h-2a_R\textstyle\sum_\alpha
                                                    H_R^\alpha M_h^\alpha],
             \qquad H_R^\alpha=E[s_0^\alpha\mid S_R]/a_R .
$$
时间板两端都在该壁以外。这一公式先在有限维参考、片内连续有限秩矩阵元成立，再对片内用 Fourier 投影作有界强逼近，以 (3) 和迹范数可积性传递。任意参考可按两端向量所需的有限维压缩取极限。由[加权空间中的误差 (8)](matrix.md#配对两份真壁)和
$$
         \int u_R\|D\|_1\,dp_R
                   \le (E u_Rv_R)^{1/2}\|D\|_{\mathcal W_R(\mathcal S_1)}
$$
得 (3) 右侧至多 $C(a_R/a_h)\sqrt{d_R/d_h}$。反号奇时偶误差被消去。去掉首项时直接用同一估计的三项之和得 $C a_R/a_h$。在两端谱带上撤掉时间板只付 $e^{32B}$。这样得 (1) 及对偶迹范数形式 (2)。

对 $R/h$ 在固定有界区间的情形，(1) 第二行平凡。首行只须
$$
          \|1_{[0,B/R]}(H)s_0^\alpha 1_{[0,B/R]}(H)\|\le C_B a_R .
$$
用同一时间板，中心读数给定 $S_R$ 后的上确界至多 $Ca_R$，再以 $\|M_h^\alpha\|_1\lesssim 1/a_h$ 即得。按[原格尺度 (1)](../aperture/kernel.md#两阶接线)各单位的固定倍率比较，收回相应右侧。


## 只控制平均能量

取 $0<e<\infty$。对任一单位向量 $\psi$，若 $\langle\psi,(1-T)\otimes I\,\psi\rangle\le e$，则
$$
       \boxed{\qquad
          \|\rho_{h,\mathcal E}(\psi)
                        -\rho_h\otimes\rho_{\mathcal E}(\psi)\|_1
                       \le C\min(1,\sqrt{eh}).
              \qquad}                                               \tag{4}
$$
无参考时也存在满足 $\langle H\rangle\le e$ 的单位向量使左端至少为 $c\min(1,\sqrt{eh})$。故只给平均能量时该幂最优。这将[低能态的小片估计](positive.md#结论)中的幂提高到 $1/2$。这里没有给出整面波函数在去掉片内后仍能二阶恢复的结论。

证上界。取任意收缩 $X$，记 $Y=X-I\otimes X[\rho_h]$。只须考虑 $eh<1/16$。按 $1-T$ 的谱，将向量分为 $\psi_0,\psi_1,\ldots$，分别在 $[0,e]$ 和 $(2^{j-1}e,2^je]$，端点超出一时保留剩余部分。写 $\Psi_j=\sum_{k\le j}\psi_k$。有 $\|\psi_j\|\le C2^{-j/2}$。若 $\lambda_j=2^j e\le1/(4h)$，则 $\Psi_j$ 的 $H$ 谱在 $[0,2\lambda_j]$。取 $R_j=\lfloor1/(2\lambda_j)\rfloor$，(1) 第二行给出对应压缩范数
$$
                \le C a_{R_j}/a_h
                         \le C(h\lambda_j)^\gamma ,
                   \qquad \gamma>1/2 ,
$$
最后一句用[原格普通严格幂 (1)](../aperture/kernel.md)。更高的谱段用二。对 $\langle\Psi_j,Y\Psi_j\rangle$ 作望远镜，每次增量至多付 $2\|\psi_j\|$ 乘本段压缩范数。因此
$$
       |\langle\psi,Y\psi\rangle|
           \lesssim\sum_{j\ge0}2^{-j/2}\min(1,(2^j e h)^\gamma)
                                  \lesssim \sqrt{eh}.
$$
对 $X$ 取上确界得到 (4)。

为见下界，取 $D_h$ 内的第一分量平均 $F$，令 $U=F/a_h$。由二维求和，$E U^2\le C$，零场 Wick 给 $E U^4\le C'$。另一方面
$$
       \langle U,T^{2h} U\rangle
        =\frac1{2a_h^2 |D_h|^2}
              \sum_{x,y\in D_h} G(x-y+2h e_3)\ge c .
$$
所有距离均在固定倍率内，用轴值比较及普通增长。取充分大的固定 $K$，定义奇乘子 $A=K^{-1}U\mathbf1_{|U|\le K}$，则 $\|A\|_\infty\le1$，四阶矩及转移收缩给
$\|T^h A\Omega\|^2\ge c_K>0$。令
$$
                \phi=T^h A\Omega/\|T^h A\Omega\|.
$$
它与真空正交，$\langle\phi,H\phi\rangle\le C_K/h$，由 $\sup_{s\ge0}s e^{-2hs}\le C/h$ 即得。同时
$\langle\phi,A\Omega\rangle\ge\|T^h A\Omega\|$，因 $T^h\ge T^{2h}$。取 $\theta=c_0\min(1,\sqrt{eh})$，$c_0$ 充分小，置
$$
                \psi=\sqrt{1-\theta^2}\,\Omega+\theta\phi .
$$
其能量至多 $e$。由反号对称，两份对角态对 $A$ 的期望都为零，故 $\langle\psi,A\psi\rangle\ge c'\theta$。这就给出所称迹范数下界。
