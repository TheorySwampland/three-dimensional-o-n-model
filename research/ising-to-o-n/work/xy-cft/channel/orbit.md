# 给定全部转角不变量的梯度角流局部极限

**定理，研究推导待复核。** 采用[条件 Ward 比较](invariant.md)的三维临界自由 XY、有限个实角函数 $\xi_l$、其格梯度 $v_l$、转角不变资料 $\mathcal G$、真实角流读数 $J_l=\sum_e v_l(e)j_e$ 和矩阵 $V_{lk}=\sum_e b_e v_l(e)v_k(e)$。允许有限自由弱化子图。假设有固定 $c,C>0$ 使
$$
                           c R I_d\preceq V\preceq C R I_d .
$$
全格中，任取格上按 $x/R$ 取样的固定光滑紧支角函数表，只须这些函数线性无关，假设就由梯度 Gram 矩阵成立。无需柱曲率或标度极限。

给定实 $t\in\mathbb R^d$，$|t|\le C_1$。以 $F$ 表模至多一的读数，允许随格距改变，关于这组转角有确定荷 $q$，$Q=V^{-1/2}q$ 满足 $|Q|\le C_1$。置
$$
   X=V^{-1/2}J,\qquad h=V^{1/2}t,\qquad
    Y=X-h,\qquad W=\exp(h\cdot X-|h|^2/2).
$$
$\phi_d$ 表标准正态密度。则对所有固定 $1\le p<\infty$，
$$
 \boxed{\quad
   \left\|\,\left\| E[W F\,\mathbf1_{\{Y\in dy\}}\mid\mathcal G]
       -e^{\mathrm i q\cdot t+|Q|^2/2}
                         E[F\mid\mathcal G]e^{\mathrm i Q\cdot y}
                                  \phi_d(y)\,dy\right\|_{\rm TV}
                           \right\|_p\le C_p R^{-\epsilon}.
      \quad}                                                         \tag{1}
$$
$\epsilon>0$ 如[磁二点严格增益](../../large-charge/magneticpower.md)。特别 $F=1,t=0$ 时，给定全部不变量后角流仍与标准正态相差一个固定负幂，误差允许按实测资料选择任意联合检验。

还有原始未倾斜的窄窗公式。取任意 Borel 集 $B\subset[-C_2,C_2]^d$，体积 $|B|\ge e^{-R}$，则
$$
 \boxed{\quad
   \frac{(2\pi)^{d/2}\sqrt{\det V}\,
                    e^{t^\mathsf t Vt/2}}
                      {\int_B e^{-t\cdot w}\,dw}
          E[F\,\mathbf1_{\{J-Vt\in B\}}\mid\mathcal G]
        = e^{\mathrm i q\cdot t+|Q|^2/2}E[F\mid\mathcal G]
                                            +O_{L^p}(R^{-\epsilon}).
       \quad}                                                        \tag{2}
$$
例如对固定荷数的有限角字符，$q=O(1)$。在所列稀有事件中，固定多点的全部固定频率磁矩正好得到转角 $t$ 的作用，误差一致趋零。并未声称给定角流值与整张原角表的总变差接近独立。

## 角方向的微分与大偏差区的好集合

写 $w_{le}=(V^{-1/2}v(e))_l$。以 $D_l$ 表将各角沿 $(V^{-1/2}\xi(x))_l$ 移动的导数。故
$$
   D_l\log\mu=-X_l,\qquad D_l X_k=K_{lk}
          =\sum_e w_{le} w_{ke} J_e C_e,\qquad E K=I_d .
$$
$J_e$ 是边耦合，$C_e=\cos D_e\theta$。第一式指原角密度的对数导数。$|w_{le}|\le C R^{-3/2}$，故 $K$ 有确定常数界，任意 $n\ge1$ 次 $D_l$ 导数有确定上界 $C_n R^{-3n/2}$。由[梯度补偿指数 (2)](invariant.md#条件指数及任意次数)，$E[W\mid\mathcal G]$ 在每个固定 $L^p$ 中有界。在未归一化的 $W\mu$ 下还有
$$
     E\left[W\exp\{c_3 R^{1+\epsilon}\|K-I_d\|\}\right]\le C_3,
                    \qquad E[W e^{|Y|}]\le C_3 .                    \tag{3}
$$
第二项只须将 $h$ 改为 $h+b$，其中 $b$ 有界，用同一补偿公式及有限个方向。第一项逐矩阵元估计。附加的中心化余弦权为 $u_e J_e(C_e-E C_e)$，$|u_e|\le Cc_3 R^{-2+\epsilon}$。记 $a_e=t\cdot v(e)$，则去相位后的边强除以原耦合为
$$
              \sqrt{(1+u_e)^2+a_e^2}
                   =1+u_e+\tfrac12 a_e^2
                              +O(|u_e|a_e^2+a_e^4).
$$
补偿消去前两项的均值偏移，误差求和有界。对中心化能量用[行列式界 (4)–(5)](compensation.md#无符号限制的键能量指数矩)，$c_3$ 足够小即得 (3)。

取实光滑截断 $\chi(K)$，在 $\|K-I_d\|\le1/4$ 为一，$\|K-I_d\|\ge1/2$ 为零，$0\le\chi\le1$。由 (3)，扔掉 $1-\chi$ 的条件全变差误差在每个固定 $L^p$ 下至多 $C_p e^{-c_pR^{1+\epsilon}}$，即使另乘 $|Y|$ 的任意固定次幂也成立。这里和下文可用如下换算。对 $s>p$，
$$
    |E[W U\mid\mathcal G]|
         \le E[W\mid\mathcal G]^{1-1/s}
                            E[W |U|^s\mid\mathcal G]^{1/s}.
$$
取 $p$ 阶范数再作 Hölder，右侧至多 $C_{p,s}(E[W|U|^s])^{1/s}$。

## 低频是梯度补偿公式

取 Fourier 号为 $e^{\mathrm i k\cdot y}$，先不乘 $\chi$。当 $|k|\le\sqrt R$，在[条件指数 (1)](invariant.md#条件指数及任意次数)中取 $z=t+\mathrm iV^{-1/2}k$，直接给出
$$
  E[W F e^{\mathrm i k\cdot Y}\mid\mathcal G]
       =e^{\mathrm i q\cdot t-|k|^2/2-Q\cdot k}
                    \big(E[F\mid\mathcal G]+H_R(k)\big),
      \qquad \left\|\sup_{|k|\le\sqrt R}|H_R(k)|\right\|_p
                                  \le C_p R^{-\epsilon}.           \tag{4}
$$
$H_R$ 还可在每个这样的 $k$ 的单位复邻域中取同一界，因所用的 $z$ 一致有界。因此对 $k$ 的任意固定阶导数，去掉主项后的 $L^p$ 范数至多为 $C R^{-\epsilon} e^{-c|k|^2}$。换成带 $\chi$ 后每阶再付 (3) 的指数小量。

## 高频由沿轨道的分部积分给出

对 $k\ne0$ 置 $l=k/|k|$，$D_l$ 表按 $l$ 线性组合刚才的导数，$K_l=l^\mathsf t K l$。令 $b$ 光滑且支在截断的好区。则
$$
 E[W F b e^{\mathrm i k\cdot Y}\mid\mathcal G]
       =\frac{1}{\mathrm i|k|}E[W F(\mathcal T_l b)
                                  e^{\mathrm i k\cdot Y}\mid\mathcal G],
$$
其中
$$
       \mathcal T_l b=
         (l\cdot Y+l\cdot(I_d-K)h-\mathrm i l\cdot Q)\,\frac b{K_l}
                                   -D_l\left(\frac b{K_l}\right).
$$
这是沿该方向分部积分，$D_l e^{\mathrm i k\cdot Y}=\mathrm i|k|K_l e^{\mathrm i k\cdot Y}$。任意不变测试导数为零，$F$ 的导数由荷条件确定。对 Borel 读数可先平移积分变量，再只对光滑因子与确定的相位求导，得到相同等式。好区有 $K_l\ge1/2$。

从 $b=\chi(K)Y^\nu$ 开始反复作用 $\mathcal T_l$，所得各项由 $|Y|+\sqrt R\|K-I_d\|+1$ 的固定多项式上盖，常数依赖次数和 $\nu$。这是因为对 $K$ 的任何正阶微分乘 $\sqrt R$ 后仍一致有界。由 (3) 及条件换算，对任意 $M$，
$$
     \big\|\partial_k^\nu E[W F\chi e^{\mathrm i k\cdot Y}
                                      \mid\mathcal G]\big\|_p
                                      \le C_{\nu,M,p}|k|^{-M}.      \tag{5}
$$

## 密度与原尺度小窗

对固定的整数 $b,m$，由 (4)、(5) 可将带 $\chi$ 的条件测度减去 (1) 的主项，得到一份密度 $g_R$，满足
$$
     \left\|\sup_y(1+|y|)^b
                     \sum_{|\nu|\le m}|\partial^\nu g_R(y)|
                                       \right\|_p\le C_{b,m,p}R^{-\epsilon}.
$$
确实低频误差连同任意固定阶导数与多项式权有这个一阶积分界，高频 $|k|>\sqrt R$ 在 (5) 取 $M$ 充分大。对 Fourier 反演用 Minkowski 即可，绝对可积由 Fubini 同时给出。取 $b>d$，再恢复舍去的质量就得 (1)。

写 $w=J-Vt=V^{1/2}Y$。原测度从倾斜测度乘回 $e^{-t^\mathsf t Vt/2-t\cdot w}$。在指定盒中 $|V^{-1/2}w|\le C R^{-1/2}$，主项密度可用零点值替换，误差 $O(R^{-1/2})$。密度误差在积分后只付 $C |B|/\sqrt{\det V}$ 乘 $O_{L^p}(R^{-\epsilon})$，舍去的质量比 $e^{-R}/\sqrt{\det V}$ 还小任意负幂。于是有 (2)。
