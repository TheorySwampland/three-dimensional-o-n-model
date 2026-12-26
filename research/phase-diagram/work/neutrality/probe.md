# 无迹矩阵直接读取固定多荷的开路步数

**研究推导，待复核。** 三维零场最近邻单位球面，$\beta\in\mathcal D_N,\ m_*(\beta)=0$。先取偶周期盒极限，$z_i=s_i^1+\mathrm i s_i^2$，
$$
       G_k(x,y)=\langle z_x^k\bar z_y^k\rangle,\qquad
       G(w)=\langle s_0\cdot s_w\rangle .
$$
固定 $k\ge1$。取 $x=0,\ y=4R e_1$，用带此两端 $k$ 荷的球面实配对。给 $x$ 的 $k$ 根外腿编号，$L_e^a$ 为第 $a$ 条开路在无向键 $e$ 上的步数，$L_e=\sum_a L_e^a$。回退和重访逐次计。这里步数用开路，未把闭圈算入。以下估计取有限周期图的上极限即可，无需给无穷开路指定接法。

## 结论

取 $m\ge1$ 条不同键 $e_j$，要求它们两两、且到 $x,y$ 的距离至少是 $r$，$1\le r\le R$，距离取最大模。记
$$
          b(r)=\left(r^{-3}\sum_{w\in Q_{4r}}G(w)^2\right)^{1/2}.
$$
在以下任一范围，
* $k=1,\ N\ge2$，
* $k\ge1,\ N\ge3,\ m\le2$，
* $k\ge1,\ N\ge4$，

有
$$
  \boxed{\qquad
         \limsup_{\rm vol}\mathbb E_k\prod_{j=1}^m L_{e_j}
               \le C_{N,\beta,k,m}\,[b(r)\log^4(2R)]^m .
       \qquad}                                                       \tag{1}
$$
由[单点上界](rotation.md#结论)可用 $b(r)\lesssim r^{-1}$。若有 $G(w)\lesssim (1+|w|)^{-p}$，$1<p<3/2$，则可以用 $r^{-p}$。更一般的两端只须 $G_k(x,y)\ge cR^{-C}$ 及两端距离至少 $r$。没有对 $G_k$ 作固定倍率比较。

特别地，$N\ge3$、位于两端外距 $\ge cR$ 的任意确定键集 $D$，在 $|D|b(\lfloor cR\rfloor)\log^4(2R)=o(1)$ 时，所有这 $k$ 路同时避开 $D$ 的概率趋一。这里保持的是原图的开路质量。对 $N\ge3$ 未断言在普通键全部删弱以后，归一化点积也必保留，后者还涉及删路后的配分比，见 [XY 的删弱论证](deletion.md#先在一批同移位置上求和)。

## 有限图上的精确读数

在普通有限图上，将每条边的 $\exp(J_e s_i\cdot s_j)$ 按编号副本展开，每点 $2l$ 根腿的每一配对权为 $1/[N(N+2)\cdots(N+2l-2)]$。沿线把内部指标收缩。记 $\zeta=e_1+\mathrm i e_2$ 为内部向量，所有内积作双线性延拓。因 $\zeta^2=\bar\zeta^2=0$，有贡献的各路都接 $x,y$，每条给二，闭圈给 $N$。除以这份有源总质量定义 $\mathbb E_k$。

$N\ge3$ 时取
$$
     A=\operatorname{diag}(1,1,-2/(N-2),\ldots,-2/(N-2)),\qquad
     W_e=J_e s_i^{\mathsf T} A s_j .
$$
给定所有配对，在各闭圈 $\ell$ 上独立均匀抽 $A$ 的一枚本征值 $\xi_\ell$，重根按重数计。记 $L^\ell_e$ 为该圈的步数，
$$
        D_e=L_e+\sum_{\ell}\xi_\ell L^\ell_e .
$$
对任意实表 $t$ 有
$$
   \mathbb E_k\exp\left(\sum_e t_e D_e\right)
     =\frac{\left\langle z_x^k\bar z_y^k
          \exp\left(\sum_e J_e s_i^{\mathsf T}
                      (e^{t_e A}-I)s_j\right)\right\rangle}{G_k(x,y)} .
                                                                    \tag{2}
$$
确实逐边换成矩阵 $J_e e^{t_e A}$。沿开路 $\zeta,\bar\zeta$ 都是相同的本征向量，因而仍无同侧接法。闭圈给矩阵乘积的迹，除以 $N$ 即为上述条件平均。$k=1$ 时任意 $N\ge2$ 均可改用实端 $s_x^1,s_y^1$ 和 $A=\operatorname{diag}(1,-1,0,\ldots,0)$，将右式的端项及分母同步改成实端版本。只有一条开路，其配对律不变。

在 (1) 所列范围内，$\mathbb E \xi_\ell^j\ge0$ 对 $1\le j\le m$ 均成立，且一阶为零。因而各 $e_j$ 不同时，(2) 的混合导数给
$$
  0\le\mathbb E_k\prod_{j=1}^m L_{e_j}
           \le\mathbb E_k\prod_{j=1}^m D_{e_j}
           =\frac{\langle z_x^k\bar z_y^k\prod_{j=1}^m W_{e_j}\rangle}
                  {G_k(x,y)} .                                     \tag{3}
$$
一次时等号，二次时只多出常数乘两枚步在同一闭圈的总数。$N=3,k\ge2$ 的上述 $A$ 有 $\operatorname{tr} A^3=-6$，这个逐项论证不覆盖三次。

$N\ge4$ 还有一个精确的不同开路标记。取
$$
   c=e_1+\mathrm i e_3,\qquad d=e_2+\mathrm i e_4,\qquad
   B=cc^{\mathsf T}+dd^{\mathsf T}.
$$
则 $B^2=0,\ \operatorname{tr} B=0$，$\zeta^{\mathsf T}B\zeta=\bar\zeta^{\mathsf T}B\bar\zeta=0$，$\zeta^{\mathsf T}B\bar\zeta=2$。对任意复表 $t$，
$$
  \boxed{\quad
    \frac{\left\langle z_x^k\bar z_y^k
                 \exp\left(\sum_e t_e J_e s_i^{\mathsf T}B s_j\right)
             \right\rangle}{G_k(x,y)}
       =\mathbb E_k\prod_{a=1}^k\left(1+\sum_e t_e L_e^a\right).
       \quad}                                                       \tag{4}
$$
直接逐边用 $I+t_e B$，每个闭圈仍给 $N$，每条路只能取一枚 $B$。同侧接法仍为零。无源配分精确不变。

## 任意小盒中的总步数和闭圈颜色

取边集 $F$ 在一座半径至多 $r$ 的格盒内，写 $D(F)=\sum_{e\in F}D_e$。对固定 $h\ge1$ 有
$$
           \limsup_{\rm vol}\left(\mathbb E_k |D(F)|^h\right)^{1/h}
                       \le C_h\,r^3 b(r)\log(2R).                    \tag{5}
$$
以 $\pm t$ 乘 $F$ 的指示代入 (2)。分子取绝对值，上界为普通期望
$$
       e^{C t^2 r^3}\left\langle \exp\left(\pm t\sum_{e\in F}W_e\right)
                              \right\rangle ,\qquad 0\le t\le1 .
$$
这里用 $e^{\pm t A}-I\mp t A$ 的范数界及端项模不超过一。用[无迹二次式 (1)](../disorder/quadratic.md#结论)和[任意分量推广](../disorder/signed-pair.md#分解测试矩阵)，其非负矩阵的平方迹至多 $C r^3\sum_{w\in Q_{4r}}G(w)^2$，因为度有界、端点距离至多 $2r$。此处先在有限周期盒用实际点积，再对固定 $r$ 取极限。故取 $t=c/(r^3 b(r))$，分子有固定上界。

另一方面，给定第一平面半径后条件角为铁磁 XY。对其角矩用[整数荷二次幂下界](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)，半径至多一，再作 Jensen，得 $G_k(x,y)\ge G_1(x,y)^{k^2}$。由[发散温度的轴下界 (3)](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)，这里 $G_1(x,y)\gtrsim R^{-2}$。因此 $\mathbb E_k e^{t|D(F)|}\lesssim R^{C_k}$，对概率上界 $\min(1,C R^{C_k}e^{-t u})$ 积分即证 (5)。条件在配对上用 Jensen，同一上界亦适用于 $L(F)$，这一点不受 (1) 的 $m$ 限制。

## 从盒内平均搬回指定键

把每枚 $e_j$ 分别平移 $v_j\in Q_l$，$l=\lfloor c_m r\rfloor$，取 $c_m>0$ 充分小。因各盒互离，(3) 右端在极限中仍非负。对独立的 $v_j$ 求和后等于各盒同方向键集 $F_j$ 的 $D(F_j)$ 乘积均值。由 Hölder 和 (5)，平均值至多 $C_m[b(r)\log(2R)]^m$。

对分子用[分离解析图 (1)](../../../ising-to-o-n/work/ward/flux/chart.md#结论)中有界局部插入的证明。说明其适用性。此处只需有界词版，沿坐标和过格点面对角切缝作整组平移时，在空隙两侧作反射内积。两端向量的范数各由所在侧函数的上确界控制。平移不变性和整数、半整数坐标面反射正性给正收缩转移，面对角方向只需过格点的镜面，取沿该面对角向量一步的正收缩，其正性由中间格点面反射得到。以上反射均由偶周期盒继承。因此原文的有隙单变量解析延拓、以整组平移消去投影重合及张量插值适用于这里的 $N$ 和周期极限，不涉及磁词 Wick 比较。可在格盒上用每坐标次数 $\le C d$ 的多项式以误差 $C e^{-cd}$ 逼近分子，$1\le d\le cr$。

取 $d=C'\lceil\log(2R)\rceil$，使除以分母后的误差至多 $R^{-10m}$。次数 $\le M$ 的一元多项式在中心有
$$
          |P(0)|\le \frac{C(M+1)}{2l+1}
                              \sum_{u=-l}^l |P(u)|,\qquad
                              l\ge C_0 (M+1).
$$
确实 $M\ge1$ 时置 $Q(t)=(1-(t/l)^2)^M P(t)$。在中间半长区间 $[-l/2,l/2]$ 取 $M+1$ 个等距插值点，有
$$
    \max_{[-l,l]}|P|\le C^M\max_{[-l/2,l/2]}|P|
                \le (4C/3)^M\max_{[-l,l]}|Q|.
$$
第一步直接对 Lagrange 基函数取绝对值求和。故 $|Q|$ 最大点离端点至少 $c l$，其中 $c>0$ 为固定小常数。在该点两侧宽 $c l/2$ 内用实区间的 Bernstein 多项式导数界，$|Q'|\le C'(M/l)\max|Q|$，即将 $Q(l\cos\theta)$ 作三角多项式。因此至少 $c'l/M$ 个格点上有 $|P|\ge|Q|\ge\max|Q|/2$，而 $Q(0)=P(0)$。常数多项式直接成立。

在 $3m$ 个坐标逐次使用，误差及平均值至多乘 $C_m\log^{3m}(2R)$，证 (1)。若 $r\le C''\log(2R)$，可在 (5) 中对单键取 $r=1$ 后用 Hölder，因 $b(r)\ge r^{-3/2}$，同样足够。

## 两个删弱推论

对普通 XY，在[确定性删弱](deletion.md#分别移动两端)末段的三维对角多项式用上述格盒中心界，只须乘 $C\log^3(2R)$。因此该文 (1) 和[稀疏自适应披露](adaptive.md#读数及结论)的 $\eta$ 里都可将 $\log^7(2R)$ 换成 $\log^4(2R)$。

对 $N\ge3$，给定第一平面的全部半径 $r_i$，只把角图的 $J_e r_i r_j$ 改成 $v_e J_e r_i r_j$，$0\le v_e\le1$。写 $C^r_{k,v}(x,y)$ 为该角图的 $k$ 荷点积，$\mathbb E_r$ 仍按原图抽半径。若改动键均离两端至少 $r$，则
$$
    0\le\limsup_{\rm vol}
     \left[1-\frac{\mathbb E_r (r_x r_y)^k C^r_{k,v}(x,y)}
                    {G_k(x,y)}\right]
       \le C b(r)\log^4(2R)\sum_e(1-v_e).
$$
在有限图上先用[普通角删路](deletion.md#先在一批同移位置上求和)，再用[同一组开路的两种染色](../../../ising-to-o-n/work/non-gaussianity/traceaxis/color.md#一份公共的底层测度)把角图的未归一开路步数还原到 $N$ 分量，此处两平面腿相接给二、同号相接给零。最后用 (1) 的一次情形。这里只改变条件角图，未给半径律另乘角配分比。
