# 两个远方体窗的横向二荷平方和

**原格推导，待复核。** 三维临界自由 XY 假设[非零全格距磁极限 W](../normalization.md)，写 $a_s,b_s$ 为[一、二荷点单位](../arm/calibrate.md)，$g_s=a_s^2,\ \Gamma_s=s^3 b_s$，$q=2\Delta$，$1<q<D_2<3/2$。在非负纵场 $h$ 下，记
$$
     S_i=\sin2\theta_i,\qquad L_{ij}=\langle S_i S_j\rangle_h,\qquad
             P_i(u)=\langle S_iY_u\rangle_h,\qquad
             K(i,j)=\langle Y_iY_j\rangle_h .
$$
$L,P,K$ 逐点非负，由[横路抽取](../arm/vacuum.md#记号与抽路)。下文只使用点的实际振幅为一的情形。

## 条件与结论

取有限原格子图，允许削弱，在两座边长 $s$ 的立方体 $I,J$ 附近保留通常的格点。令 $r$ 为两盒中心的最大模距离，$r\ge 100s$。要求如下两项。

* 在两盒各自的二十倍放大内，满足[局部输入](../pulse/tilt.md#局部输入)，即至多两普通腿、两二荷的最近距离上界及局部普通偶极下界，上界可以先在一张补满图上取得。至多固定多个 $s$ 盒的并视作同一张表，距离在 $s$ 截断。这给 $m_i\lesssim a_s$ 和[二荷指数矩 (1)](../pulse/tilt.md#加一枚补奇偶的标签)。
* 对 $I,J$ 的每一座盒 $Q$，可在其二十倍放大中选一点 $z_Q$，距盒至少 $c s$，使 $K(i,z_Q)\ge c g_s$ 于整个 $Q$。可改用各边长 $c_1 s$ 的有限细分，每片另取一点。

第二项在两盒有充分大的完整缓冲且该处 $m_i\le C a_s$ 时局部成立。以足够小的固定 $c_1$ 细分，取距子盒 $c_1s$ 至 $2c_1s$ 的点。由[留盒二点下界](../arm/transfer.md#保留软端占据)所用的保留未出盒路径估计，撤场二点至少为 $c' g_{\lfloor c_1s\rfloor}$，再用 $2K(i,z)\ge G_0(i,z)-m_im_z$。用 $c_1$ 足够小即可。以下仅写一个点足够的情形，细分后所有点权常数可依赖 $c_1$。第一项的[内区应用](../pulse/local.md#局部磁矩的上盖)取 $W_R\lesssim a_s$，内场逐点至多 $C/(s^3a_s)$，远端可任意放置纵场。

则对任意固定 $\eta>0$，
$$
 \boxed{\begin{aligned}
   P_i(j)&\le C a_s b_s\,g_r/g_s
                             && (i\in I,\ j\in J),\\
   \operatorname{Av}_{i\in I,j\in J}L_{ij}^2
        &\le C_\eta b_s^4(g_r/g_s)^{2-\eta}.
 \end{aligned}}                                                     \tag{1}
$$
不要求柱曲率或平移不变场。第一个界对两端互换成立。第二个界只给方均，不声称任意一对格点都有这一读数。

## 一枚二荷与一枚普通端

先用未倾斜图的 $B_i(u,v)=\tfrac12\int T_i\,d\mu_{uv,h}$。以 $z=z_I$ 作[中间腿 (3)](../amplitude/face.md#通过一个中间端换位)，
$$
  \tfrac12 P_i(j)=B_i(h,j)
       \le 2\frac{m_i}{K(i,z)}B_i(j,z)
             +2\frac{K(i,j)}{K(i,z)}B_i(h,z).
$$
这里 $B_i(h,z)\lesssim a_s b_s$ 由局部两腿估计。$B_i(j,z)$ 逐路撤场后由[一枚远端 (2)](../../large-charge/onefar.md#结论)至多为 $C b_s g_r$。$K(i,j)\lesssim g_r$ 也只用撤场。代入即得首式。若读 $P_j(z_I)$，使用 $z_J$ 作中间腿也得相同结论。下文另用
$$
            B_i(j,j)\le C b_r^2 ,
$$
直接由撤场后的同点双标签和 Ginibre。撤场时所有配分比按[真实横路](../arm/vacuum.md#记号与抽路)比较。

## 保留一次远处标记的全部矩

以下写 $\rho=g_r/g_s$，常数与 $s,r$ 无关，$z=z_I$。对每个 $j\in J$、任何非负权 $v_i$ 满足 $\operatorname{Av}_{i\in I} v_i^2\le1$，以及固定整数 $k\ge1$，有
$$
 \int T_j \left(\operatorname{Av}_{i\in I} v_iT_i\right)^k
                   \,d\mu_{zh,h}
              \le C_k a_s b_s^{k+1} .                              \tag{2}
$$
把路从 $z$ 起按顺序切 $k+1$ 次，其中一处在 $j$，其余依次在 $I$ 中取点，每处放一枚二荷，正负沿同一条路交替，第一处与 $z$ 的普通腿异号，最后一段可接实际场。每种标记次序的积分至多为相应荷矩乘 $C_k$，见[偶数枚切口](../pulse/tilt.md#真路上的偶数枚切口)的逐段证明。这里一端可接实际场，因此奇数次也允许，包括位置重合时按单纯形上的有序时间读数。对这些矩用[固定有限表 (1)](../pulse/tilt.md#加一枚补奇偶的标签)的零倾斜值。$z,j$ 给 $C a_s b_s$，剩下需证
$$
        \operatorname{Av}_{i_1,\ldots,i_k\in I}
                  \prod_{\alpha=1}^k v_{i_\alpha} b_{d_\alpha}
                          \le C_k b_s^k ,
$$
其中 $d_\alpha$ 是该点到其它标记的最近距离，下截到一、上截到 $s$。因 $z,j$ 都远离 $I$，可把它们从其它标记中去掉，只付常数。每点向一个最近邻连有向边，并列时按标号从小到大取，故每个有向圈是互指的二环。确实若圈更长，各边长度相同，每个后继的标号都小于前驱，会循环矛盾。固定有向图后舍去距离次序。逐片去掉入度为零的叶子，每次用 Cauchy 及
$$
          \sup_x\operatorname{Av}_{i\in I} b_{1\vee|i-x|_\infty}^2
                                      \lesssim b_s^2
$$
付 $C b_s$。最后的二环用 $2v_i v_k\le v_i^2+v_k^2$ 及同一行和付 $C b_s^2$。行和只需 $2D_2<3$。单点图单独用 $b_s$ 即得 (2)。

取 $\epsilon_i=\delta/\Gamma_s$ 于 $J$，其余为零。固定任意小 $\xi>0$，选 $\delta>0$ 充分小，门槛可依赖 $\xi$。由[带标记的真实路指数矩](../pulse/tilt.md#真路上的偶数枚切口)，
$$
   \int T_j \exp\left(\xi^{-1}\sum_i\epsilon_i T_i\right)d\mu_{zh,h}
                         \le C_\xi a_s b_s .
$$
这里要先在 $j$ 处切开一次，用 $z_j^2\bar z_z$ 的实际配偶，时间为两段合计。又有 $\int T_j\,d\mu_{zh,h}=P_j(z)\lesssim a_s b_s\rho$。故由 (2) 及 Hölder，适当增大 $k$、减小 $\delta$ 后，
$$
   \int T_j\left(\operatorname{Av}_{i\in I}v_iT_i\right)
           e^{\epsilon\cdot T/2}\,d\mu_{zh,h}
                \lesssim_\xi a_s b_s^2 \rho^{1-\xi}.                \tag{3}
$$
例如可取 $1/k\le\xi/2$，指数因子用 $2/\xi$ 阶。

## 在第二座盒加入负纵向平方

用[扩充的横场二次式](quadratic.md)在盒 $J$ 加上述 $-\epsilon_j X_j^2$，沿用 $D_i,k$ 的记号。对 $i\in I,\ j\in J$，
$$
 \begin{aligned}
       k(Y_z)&\gtrsim g_s,\qquad k(Y_h)\lesssim a_s,\\
       k(S_j)&\lesssim_\xi a_s b_s\rho^{1-\xi},\qquad
       D_i(Y_h,Y_z)\lesssim a_s b_s,\\
       D_i(Y_j,Y_j)&\lesssim_\xi b_s^2(b_r/b_s)^{2-2\xi},\\
       \left(\operatorname{Av}_{i\in I} D_i(Y_z,S_j)^2\right)^{1/2}
                        &\lesssim_\xi a_s b_s^2\rho^{1-\xi}.
 \end{aligned}                                                      \tag{4}
$$
逐项说明。第一行用[余配分比 (3)](../pulse/tilt.md#负纵向平方)两侧界及一枚普通标签接场的指数矩。第二行首项由[回到原纵场 (4)](quadratic.md#回到原纵场的路)先换回 $m_j^p$，再用[倾斜插值 (5)](../pulse/tilt.md#负纵向平方)于 $i\to j$ 后另接 $j\to h$ 的实际配偶。此表是 $2j-i$，原质量为 $P_j(i)/2$，粗界为 $C a_s b_s$。第二行末项直接用 $\mu_{zh,h}$ 在 $i$ 的标记。第三行对 $B_i(j,j)$ 用同一倾斜插值，两枚同号 $i$ 到两枚反号 $j$ 只须原质量 $C b_r^2$ 与粗界 $C b_s^2$。末行对 $i$ 的均方用非负 $v$ 作对偶，由[接回 $j$ 的切口 (5)](quadratic.md#回到原纵场的路)和 (3) 即得。

现在取任意确定非负表 $w_{ij}$，$\operatorname{Av}_{I,J} w_{ij}^2\le1$。对每个 $i$ 令 $c_j=w_{ij}/|J|$，$v_i=(\operatorname{Av}_{j\in J} w_{ij}^2)^{1/2}$。于是 $\sum_j c_j\le v_i$，$\operatorname{Av}_I v_i^2\le1$，且在[中间腿 (2)](quadratic.md#一枚普通端作中介)中，
$$
 \begin{aligned}
      a&\lesssim 1/a_s,\qquad
      b\lesssim_\xi v_i b_s\rho^{1-\xi}/a_s,\\
      E_c&\lesssim_\xi v_i^2 b_s^3 (b_r/b_s)^{2-2\xi}.
 \end{aligned}
$$
末项正用 $\sum c_j^2/\epsilon_j\lesssim_\delta b_s v_i^2$，不需改变 $J$ 中的倾斜权。代入 (2) 及[旋转式 (3)](quadratic.md#旋转的接触项)，对 $i$ 平均。$a D_i(Y_z,S_c)$ 一项先对每个 $j$ 用 (4) 末行及 Cauchy，再对 $j$ 平均。其余各项用 $\operatorname{Av}_I v_i\le1$ 及 $b_r/b_s\lesssim\rho$。得到
$$
     \operatorname{Av}_{I,J} w_{ij}\langle S_iS_j\rangle_\epsilon
                    \lesssim_\xi b_s^2\rho^{1-\xi}.                 \tag{5}
$$

## 撤去倾斜

令 $Z=\operatorname{Av}_{I,J}w_{ij}S_iS_j$。其原图二阶矩至多 $C b_s^4$。确实展开两份 $Z$，四枚二荷的绝对磁矩上界至多为 $C b_{1\vee |i-i'|_\infty}^2 b_{1\vee |j-j'|_\infty}^2$，在每盒用上述行和，再对积权 $w_{ij} w_{i'j'}$ 用算术几何均值即可。给定全部振幅 $|X|$，条件均值 $Z_0$ 非负，这是纵横两套符号 Ising 的二点均非负。倾斜只读振幅，因此在原图及倾斜图的条件均值相同。

以 $\mathfrak d$ 表原律相对倾斜律的密度。由[二荷指数矩 (1)](../pulse/tilt.md#加一枚补奇偶的标签)，$\delta$ 足够小时 $\langle \mathfrak d^{2/\xi}\rangle_h\lesssim_\xi1$，因为密度中 $\sum\epsilon_j/2$ 的常数项抵消。由 Hölder，
$$
    \langle Z_0\rangle_h
       \le \langle Z_0\rangle_\epsilon^{1-\xi}
             \langle Z_0 \mathfrak d^{1/\xi-1}\rangle_h^\xi
       \lesssim_\xi
           (b_s^2 \rho^{1-\xi})^{1-\xi}(b_s^2)^\xi .
$$
第二步用了 (5) 及原图 $Z_0$ 的二阶矩。取足够小的 $\xi$ 并用非负 $w$ 的均方对偶，即得 (1)。这里只需体窗上的任意测试系数均方有界，未要求它们光滑。
