# 圆球标量在非平滑乘子和小平移下的局部增量

**条件推导，待复核。** 沿用[圆球标量](angular.md)的 $R,H,w,\mathcal L,\alpha,\beta,f_N$。与[小形变](warp.md)不同，此处不移动空间位置。对场作加法扰动时可以不扣除均值；乘在磁场上的确定矩阵只按上确界收费。下文所有球面量都先换到**单位圆球**。

## 加法方向

写 $M(\Phi)=\Phi$ 为球面磁场，可有两种实色。其二点核为 $Q(x,y)=c |x-y|^{-2\Delta}I$，弦长取单位球面嵌入长度。取光滑向量函数 $h$，用
$$
      |h|_Q=\sup_{\langle f,Qf\rangle\le1}
                                  \left|\int h\cdot f\right|
$$
度量平移，测试用光滑 $f$。只用该量有限的平移。共形权使 $|T_g h|_Q=|h|_Q$，由方差配对直接得到。此定义不涉及磁场律在平移下的密度。对方向的另一处上界只用 $|h|_1=\int|h|\,d\sigma$，$\sigma$ 为球面均匀概率。

令 $\Phi^0=\Phi,\Phi^1,\ldots,\Phi^m$ 是固定有限份独立同律磁场，取确定的实矩阵乘子 $D_j$，置
$$
       X=\sum_{j=0}^m D_j\Phi^j+u,\qquad
       \|D_0-I\|_\infty+\sum_{j=1}^m\|D_j\|_\infty+|u|_Q
                                      \le c_p H^{-C_0} .            \tag{1}
$$
先取乘子光滑，$u$ 为光滑确定平移。对 $p>2$ 固定可选 $c_p,C_0$。则
$$
 \boxed{\quad
      \|(d_\Phi f_N-\beta)_X(h)\|_2
          \le C_p\mathcal L^C |h|_1
                  \left(\|d\alpha\|_p+e^{-\gamma N\ell}\|\alpha\|_p\right).
 \quad}                                                            \tag{2}
$$
$h$ 只须光滑，无须 $|h|_Q$ 小。$\gamma>0$ 可减小。取 $X_t=X+t h$ 在整段满足 (1)，则
$$
       f_N(X_1)-f_N(X_0)=
                 \int_0^1\beta_{X_t}(h)\,dt+\text{误差},
$$
误差二阶界为 (2)。主项是支在 $\operatorname{supp}h$ 的 $C H w/R$ 邻域内的磁读数。特别两处确定小平移的支撑相隔 $C H w/R$ 以上且整个矩形满足 (1)，在全部真实场上有相同的混合差小量。

## 群平均对加法的收缩

对任意 $a\in G$，在 $T_a X$ 上单独读一枚原图局部磁窗，与 $T_a\Phi^0$ 的差由 $D_j\circ a$ 的乘子差和 $T_a u$ 产生。原窗的球面核为非负标量核乘一枚实色。绝对值二点上界给每个乘子差的信号标准差至多为其上确界乘常数，Wick 给同单位的次高斯上盖；确定平移的读数由 (1) 及原窗方差上盖控制。乘上 $C H^{3/2}$ 得报告 Hilbert 范数的次高斯单位。再按[单中心的高斯换元](warp.md#每枚局部窗)，取 (1) 中的常数使得所有需要的换元矩均有统一上盖。速度槽使用有号光滑窗，只要在球面上以绝对值估计；核的上确界至多为 $\mathcal L^C$。带 $T_a h$ 的槽是确定的，读数至多为 $\mathcal L^C |T_a h|_1$。所以
$$
        \|\beta_{T_a X}(T_a h)\|_2
                      \le C_p\mathcal L^C\|\alpha\|_p\,|T_a h|_1 .
$$
将左边换成 $(d_\Phi\beta)_{T_a X}(X_i T_a X,T_a h)$ 时，右边换用 $\|d\alpha\|_p$。$X_i$ 表 boost，在已搬过的场上只对本地测试作分部积分，不微分 $D_j$。

按[随机步](local-velocity.md#对角搬运下的余项)取 $a=G_N$。对确定 $h$，
$$
          E_a |T_a h|_1=
          \left(\int_{S^3}\lambda_{\exp(\ell X_1)}(x)^\Delta
                                        d\sigma(x)\right)^N |h|_1 .
$$
每一步只须对左旋转积分，$h$ 在被搬点的平均即为 $|h|_1$。括号为[球函数](orbit.md#一个径向方程)，上界 $C(1+\ell)e^{-\Delta\ell}$。取 $\ell$ 充分大即有严格指数。带有部分步的同式至多多付固定常数。对[有限步导数恒等式](local-velocity.md#对角搬运下的余项)按上述两种上界求和，得 (2)。

## 磁场方向及独立重读

若 $u=0$，令 $W=\sum_{j=0}^m B_j\Phi^j$，$B_*=\sum_j\|B_j\|_\infty$，则
$$
 \boxed{\quad
       \left\|\left[(d_\Phi f_N-\beta)_X(W)\right]\right\|_2
           \le C_p\mathcal L^C B_*
                    \left(N\|d\alpha\|_p+e^{-\gamma N\ell}\|\alpha\|_p\right).
 \quad}                                                            \tag{3}
$$
方括号减去联合均值。若 $B_j$ 只在 $D_j$ 恒零的几份上非零，则不必减均值。由各项的线性性，$B_j,D_j$ 允许有界可测，此时以光滑一致有界逼近的二阶极限读出。单枚窗及任意有限组所需矩由绝对二点与 Wick 控制，趋近可逐项用支配收敛。群积分先按固定 $N$ 处理。

确实各步搬动 $B_j,D_j$ 不改模长，带 $d_\Phi\beta$ 的部分按 (2) 的矩估计只多付 $N B_*$。对末端的 $\widehat J^N\beta$，两份独立路径作用的所有场同时搬运，各项是乘子换成 $B_j\circ a,D_j\circ a$ 后的共同群作用。每份读数在全部场同时反号下为偶。两组切口逼近的误差仍为 $C_p\mathcal L^C B_* \eta^{3-\Delta}\|\alpha\|_p$，$\eta$ 是单位球面切口半径，因各核都有确定上盖。[半周偶径向收缩](local-velocity.md#含速度读数的球面相关)对同时反号的乘积空间仍给 $2\Delta$，按奇偶张量分解，各份奇空间单独有 $\Delta$ 次幂，由相同的单跨边证明。故同一位置求和与[相对步的球函数](local-velocity.md#对角搬运下的余项)给 (3)，这里连速度的 $e^{N\ell}$ 都不需要。若方向只来自独立的未用副本，各项逐份均值为零。

这给出一族允许同时作小量混合的真实磁测量，系数可在每个尺度逐点给出。没有把 (1) 的小球扩大到从一份真磁场全程换为独立副本。
