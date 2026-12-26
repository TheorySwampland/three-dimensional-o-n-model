# 无噪真单层上逐点函数之和的预测谱

**原格定理，研究推导待复核。** 三维最近邻 XY 取 $\beta_\chi$ 的全格零场自由态。本页取**全部整数半径**，不加柱曲率或磁场极限条件。$V$ 为第一坐标非正的所有真自旋，$D_R=\{R\}\times\{0,\ldots,R-1\}^2$。在给定 $V$ 的条件期望算子上，只限制输入。令
$$
 \mathcal A_R=\overline{\left\{\sum_{i\in D_R} f_i(\theta_i):
        \ f_i\in L^2(\mathbb S^1),\quad \int f_i=0\right\}},\quad
     C_R F=E[F\mid V],\qquad P_R=C_R^*C_R\quad\text{于 }\mathcal A_R .
$$
取复 Hilbert 空间。常数已去掉，任意单点谐波和任意位置系数都保留。记 $P_{q,R}$ 为总角权 $q$ 的部分，$\mu_{q,k}(R)$ 是其特征值，按重数递减排列。它是两个真实镜像单层之间的条件期望压缩，由[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)立即得到。这里没有使用磁报告或稀疏抽样。

## 结论

有常数 $c,C>0$ 使
$$
 \boxed{\qquad
     \mu_{1,1}(R)\le1-c,\qquad
     \mu_{\pm1,k}(R)\le C e^{-c\sqrt k}.
       \qquad}                                                     \tag{1}
$$
另有 $\eta>0$，对任意固定 $s\ge0$ 及 $a>0$，
$$
 \boxed{\quad
    \sum_{|q|\ge2} e^{s|q|}\operatorname{Tr} P_{q,R}^{\,a}
                   \le C_{a,s} R^{-\eta a}
                      \qquad(R\ \text{充分大}).
      \quad}                                                       \tag{2}
$$
因而这里每个正幂的带角迹都一致有界，去掉一荷后趋零。多个位置的函数之积一般不属于 $\mathcal A_R$，本页没有估计在所有单层函数上的迹。

## 平面上的分母

以 $G(x)=\langle z_0\bar z_x\rangle$，$X_R=\sum_{Q_R}G$，$a_R^2=X_R/R^3$。下标 $i,j$ 只记两个切向坐标。在 $q=1$ 的部分，$F=\sum_i f_i z_{(R,i)}$ 的范数及预测范数分别为
$$
  \|F\|^2=f^*A_R f,\quad \|C_R F\|^2=f^*B_R f,\qquad
          A_R(i,j)=G(0,i-j),\quad B_R(i,j)=G(2R,i-j).
$$
以下频率积分用归一化 Haar 测度。设
$$
       a(k)=\int_{-\pi}^\pi \widehat G(\omega,k)\frac{d\omega}{2\pi},
                  \qquad k\in[-\pi,\pi]^2.
$$
由[三维频率比较和 Fejér 核](../../infrared/scale.md#fejér-核与滑动红外界)，$\widehat G$ 是非负密度，低频上可比于 $X_{\lfloor1/|(\omega,k)|_\infty\rfloor}$，离开零频有统一正下界，且随各个绝对频率递减。又 $X_b/b^2\le C X_r/r^2$ 对 $b\ge r$ 成立。只取 $|\omega|\le1/R$ 得
$$
               a(k)\ge c\frac{X_R/R}{1+R^2|k|^2}.                 \tag{3}
$$
离开低频时也成立，因为 $X_R\lesssim R^2$。因此对以 $i/R$ 为坐标的单位方块 $D=[0,1]^2$ 有
$$
              \left|a_R\sum_i f_i h(i/R)\right|
                     \le C\|F\|\,\|h\|_{C^1(D)} .                 \tag{4}
$$
确实先将 $h$ 作紧支撑 Lipschitz 延拓，格点值为 $h_i$。由 (3)、Parseval 和 Cauchy，左边平方至多
$$
       C\|F\|^2 R^{-2}
          \left(\sum_i|h_i|^2+R^2\sum_{i,j:\,i\sim j}|h_i-h_j|^2\right).
$$
这里 $f$ 在方块外补零，测试延拓避免向方块外截断的跳跃。

## 真一荷的谱隙

若 $\|F\|=1$，取 $h(x)=e^{\mathrm i R k\cdot x}$，在 $|k|\le1/R$ 由 (4) 得 $|\widehat f(k)|\le C/a_R$。在该盘内，只计时间低频的密度满足
$$
        a_<(k)=\int_{|\omega|\le1/R}
                \widehat G(\omega,k)\frac{d\omega}{2\pi}
                         \lesssim \frac{X_R/R}{R |k|}.
$$
确实在 $|\omega|\le1/R$ 用滑动红外界把被积函数放大至 $C X_R/(R^2(\omega^2+|k|^2))$ 即可。

具体地，$f^*A_R f$ 在 $|\omega|\le1/R,\ |k|\le\epsilon/R$ 的质量至多 $C\epsilon$。而
$$
        f^*(A_R-B_R)f=
          \int(1-\cos(2R\omega))|\widehat f(k)|^2
                              \widehat G(\omega,k)\,d\omega\,dk .   \tag{5}
$$
对每个 $k$，把 $[0,\pi]$ 分成 $R$ 段长 $\pi/R$ 的完整周期。在第一段以外，每段上的 $\widehat G$ 可用同一个常数作最大最小比较，因 $\omega$ 至多差一倍，盒和固定倍率可比。故 (5) 至少保留每段固定比例的原质量。第一段若 $|k|\ge\epsilon/R$，同一理由给依赖 $\epsilon$ 的固定比例。若 $|k|<\epsilon/R$，只要求保留 $[1/R,\pi/R]$ 的固定比例，在这一段仍有倍率比较，且余弦差的平均有绝对正下界。负频相同。先固定充分小的 $\epsilon$ 即得 $\|C_RF\|^2\le1-c$。

## 真实读数的有限秩逼近

在 $D\times D$ 上考虑格点表 $B_R/a_R^2$。对每个 $1\le m\le R$，存在秩至多 $C m^2$ 的核 $L_m(x,y)$，使该表与 $L_m$ 在格点上的差是以下两项之和。

* 某个 $C^1$ 核的限制，每侧至多各取一次导数，含混合导数，都有上界 $C e^{-c m}$。
* 一张格点表，一致上界 $C e^{-c R}$。

确实在固定的有限张小坐标盒上使用[分离解析图 (1)](../../ward/flux/chart.md#结论)，取插值阶数为充分小的固定数乘 $R$ 后取整。各图在固定复邻域的上界均为常数，格点误差为后一项。在更小的实盒上只对第一个点的两个切向坐标 Taylor 展开到 $m$ 次。Cauchy 估计给出第一项的导数控制。用两组空间的乘积型光滑单位分割合并即可，半径有界时可增大常数。

连续误差的双线性型用两次 (4)，得到 $C e^{-cm}\|F\|^2$。离散误差也可吸收。事实上 (3) 给 $\|f\|_{\ell^2}\le C a_R^{-1}\|F\|$，故 $a_R\|f\|_{\ell^1}\le C R\|F\|$。于是 $P_{1,R}$ 到秩至多 $C m^2$ 的算子的距离至多 $C'e^{-c'm}$。又一荷维数至多 $R^2$，给 (1)。反号由共轭取到。

## 同时估计其余谐波

固定 $q\ne0$，$A_{q,R},B_{q,R}$ 分别把两个格点二点换成 $G_q(x)=\langle z_0^q\bar z_x^q\rangle$。有 $A_{q,R}\succeq c I$ 一致于 $q,R$。在平面套用棋盘两色，给定图中其余点时，任一颜色内的自旋条件独立，每个单点密度相对 Haar 至少 $e^{-12\beta_\chi}$。取系数平方和较大的一色计算条件方差即可。因此由[同汇点次乘性 (2)](../../switch/visit/bridge.md)和[严格磁幂](../../large-charge/magneticpower.md)，
$$
        \operatorname{Tr}P_{q,R}
        \le C\operatorname{Tr}B_{q,R}
        = C R^2 G_q(2Re_1)
        \le C R^2 (C R^{-1-\eta_0})^{|q|}
$$
其中 $\eta_0>0$。仍有 $\mu_{q,k}(R)\le C R^2 e^{-c\sqrt k}$，因前一段的分离解析图对任意两个单点有界函数只付上确界之积，此处每个上确界为一。用同样的秩逼近和 $A_{q,R}\succeq c I$ 即得。取 $\tau<1$ 充分接近一，使 $\tau(1+\eta_0)>1$，两种上界按 $\tau,1-\tau$ 几何插值，得到
$$
        \operatorname{Tr} P_{q,R}^{\,a}
             \le C_a R^{2a}(C R^{-1-\eta_0})^{a\tau|q|}.
$$
乘 $e^{s|q|}$ 对 $|q|\ge2$ 求和，缩小正指数即得 (2)。对固定的有界 $R$，同侧条件独立下界不变，而单点角密度的 Fourier 系数由 Bessel 级数有一致阶乘上界，所以带权和也有限。
