# 双侧能量动量只付压强余项

**格点定理，研究推导待复核。** 三维最近邻真自由 XY 在 $\beta_\chi$，不识别磁化阈值。原格能量为 $H$，两轴的格步主支动量为 $P_{\rm lat}$。取
$$
     \mathsf H=RH,\quad \mathsf P=R P_{\rm lat},\quad
     P_M=\mathbf1_{\mathsf H\le M},\qquad
     p=\mathcal P_R
$$
使用[带权压强](moving.md#能量单位)的记号。不额外要求 $p$ 一致有界。以下在[固定原格带的两组三分量](pressure.md)中同时去掉全空间和带内的额外对数。

## 结论

固定有界开坐标矩形 $U\Subset W$，任取 $s,t>0,\ s^2+t^2<1$。有分别支在 $W$ 和 $U^c$ 的有界自伴三元组
$$
               A=(E,Q_1,Q_2),\qquad B=(F,J_1,J_2)
$$
使下式在整个格点空间成立，
$$
    \boxed{\qquad
             \mathcal C_s(A)\ge0,\qquad \mathcal C_t(B)\ge0,\qquad
        \mathcal C_s(A)=
          \begin{pmatrix}
           E & s(Q_1+iQ_2)\\ s(Q_1-iQ_2)&E
          \end{pmatrix}.
                       \qquad}                                     \tag{1}
$$
因此两者都可由各自支撑上的[正方向测度](lattice.md#正的方向测度)读取。特别对每个态有 $s|\langle Q\rangle|\le\langle E\rangle,\ t|\langle J\rangle|\le\langle F\rangle$。

有固定的 $b,\lambda,\zeta>0$，使
$$
        \boxed{\qquad
             \|(A+B-(\mathsf H+bp,\mathsf P))P_{\lambda R}\|
                                    \le C e^{-cR^\zeta}.
                       \qquad}                                     \tag{2}
$$
按分量计，任一分量 $D_*$ 有
$$
      \|D_*\|\le CR,\qquad \|D_*(\mathsf H+p)^{-1}\|\le C .          \tag{3}
$$
还可在 $P_{\lambda R}$ 输入上将 $D_*$ 换成比较算子 $D_*'$，仅付 $C e^{-cR^\zeta}$ 的全输出范数误差，并有
$$
       \|E_j D_*' E_k\|\le C(p+\max(j,k))e^{-c |j-k|^\nu},
           \quad E_j=\mathbf1_{[j,j+1)}(\mathsf H)                  \tag{4}
$$
其中 $\nu<1$ 可充分接近一。与[单条方向](../modular/spatial.md)的区别在于，两轴共用一份内能量及一份外能量。给定 $s=t$ 时，动量系数 $1/s$ 可任意接近 $\sqrt2$；这里未控制该极限中的常数，也未证明两轴可同时取系数一。

## 先在低带上分配

取[逐轮选择 (1)–(2)](predict.md#读数与结论)的一组 $n$ 个速度，用 $N+1$ 轮。在 $U,W$ 间放 $m=n(N+1)$ 层严格嵌套的矩形，每层一份该速度的[正能量二分](nested.md#结论)。从内向外按先后轮次排列，每一轮内任意排列。令 $\mu,M$ 为[嵌套读数的正测量](observe.md#结论)，按轮次写 $x=(x^1,\ldots,x^{N+1})$。总量记为 $h$。实际原格带上 $M(h)$ 恰为 $(\mathsf H,\mathsf P)$。令 $a(x)$ 为引文 (1) 的仿射等变选择，置
$$
                    A_0=M(a(x)),\qquad B_0=M(h-a(x)).
$$
则在固定小原格带两端，
$$
         \mathcal C_s(A_0),\quad\mathcal C_t(B_0)
                                            \quad\ge -C p I .       \tag{5}
$$
确实，标量三向量 $u$ 对应的 $\mathcal C_s(u)$ 的最小特征值为 $u_0-s|u'|$。第一侧按 (2) 的负部界直接积分。第二侧在 (2) 用到的权允许依赖总量 $h$ 和严格早于当前轮的全部读数，正好可以应用[当前层的两种读法](observe.md#当前层的两种读法)末段。每个负部代价都是 $O(p)$，总层数固定。逐项积分正矩阵得到正算子矩阵，由此得两侧的 (5)。

## 两套支撑上的共同修正

记 $D u$ 为全表中重复的 $u_0+v_i\cdot u'$，$L$ 只对第一轮取[左逆](predict.md#读数与结论)，$LD=1$。由 $a(x+D u)=a(x)+u$，
$$
           a(x)=L x+a((1-D L)x),\qquad
           h-a(x)=L(D h-x)-a((1-D L)x).
$$
第一式的线性项取 $M$ 后有内支持的真实代表至 $\doteq$ 的精度，第二式的线性项同样有外侧代表。此处 $\doteq$ 指只限固定原格小带输入的伸缩指数范数误差。对共同的非线性修正，$(1-D L)D=0$，$a$ 为 Lipschitz，故由[消去总平移的读数](observe.md#消去总平移的读数)有一份 $Z$ 满足
$$
       \|Z-M(a((1-D L)x))\|\le C,\qquad
             Z_{\rm in}\doteq Z\doteq Z_{\rm out},
$$
两侧的真实自伴代表全空间范数至多 $R$ 的固定幂。这里 $x$ 表整张表，$D L$ 的输出也覆盖整张表。

在两侧分别取线性项代表，加 $Z_{\rm in}$ 和减 $Z_{\rm out}$，记结果为 $A^\circ,B^\circ$。所有支撑仍有严格余量。由 (5) 及 $p\ge1$，在某个共同的 $P_{\lambda_0R}$ 两端有
$$
            \mathcal C_s(A^\circ),\quad\mathcal C_t(B^\circ)
                                                      \ge -C_1p I .
$$

另一方面，同一 $Z$ 两次出现恰好相消。因此
$$
                     A^\circ+B^\circ\doteq(\mathsf H,\mathsf P).     \tag{6}
$$
$Z$ 的常数精度只用于正性，不计入 (6) 的误差。

## 保留整块的正性

把两份能量各加 $bp/2$，取 $b>2(C_1+1)$。在 $P_{\lambda_0R}$ 两端，两个正块下界均为一，能量的上界由 (6) 与对侧非负性给出，动量由本侧正块控制。因此对每个 $P_M\le P_{\lambda_0R}$，各分量的压缩范数至多 $C(M+p)$。各分量的原格全空间范数至多 $R$ 的固定幂。此时按[再作一次正平滑](pressure.md#再作一次正平滑)处理这两份正块，保留所加的常数。

具体地，在稍小的原始带上对总时间作短 Gevrey 正平滑，得到 (4)，两块仍为正，总和误差保持。用短时间交换给两侧各自的真支持，再按[Chebyshev 截取](../modular/clip.md)将正块同时截到 $[0,CR]$。此处原件的多项式范数可被任意固定伸缩指数吸收。若真实正块两对角 $D_1,D_2$ 不等，把它们一同换成 $(D_1+D_2+|D_1-D_2|)/2$。因为 $\||D_1-D_2|P_{\lambda R}\|=\|(D_1-D_2)P_{\lambda R}\|$，输入端的伸缩指数精度仍在。于是得到 (1)、(2)、(4)。(3) 再于小原始带内用 (4) 的分块行列和，带外用全空间范数即可。
