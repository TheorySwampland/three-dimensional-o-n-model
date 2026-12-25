# 以磁窗承受速率时横向平方和的次线性增长

**研究推导，待复核。** 任意固定整数 $N\ge3$。用[横向平方和](transverse.md)的有限图、磁窗、倾斜场和记号。特别
$$
           P_i(k)=G_0(i,k),\qquad D=\operatorname{diag}v,\qquad
           H(t)=\|D^{1/2}G_tD^{1/2}\|_{\rm HS}.
$$
设 $F\ge0$ 为一枚方差归一、第四亏损趋零的窗，$f\ge0$ 只要求磁方差有界且 $X_f$ 有极限分布，可以先取子列。另可取 $F=0$。

## 结论

若 $H(0)\le C$ 且
$$
                   v_i P_i(f)\le C(f_i+F_i)\qquad(\text{所有 }i),
                                                                   \tag{1}
$$
则
$$
             \boxed{\quad\lim_{t\to\infty}\limsup_n
                    \frac{H(t)}t=0 .\quad}                         \tag{2}
$$
这里 $n$ 是图列下标。特别排除[大实场失效情形 (3)](divide.md#结论)中速率 $u=v$ 的那种增长。若 $F=0$，在与 $f$ 相连且 $v>0$ 的位置上，沿用转角和单腿交错还直接有算子范数 $\|D^{1/2}G_tD^{1/2}\|_{\rm op}\le C$，只须以 $f_i/\sqrt{v_i}$ 作 Schur 试向量。

## 横向平方和的微分

写
$$
        S_t=D^{1/2}R_tD^{1/2},\qquad b_t=D R_t f,\qquad a=DG_0 f .
$$
有逐项界
$$
   0\le R_t(i,j)\le \langle X_i\rangle_t\langle X_j\rangle_t
                    \le t^2P_i(f) P_j(f),\qquad 0\le b_t\le2a.     \tag{3}
$$
首项由同号二阶导数非正。明确地，对[独立荷源稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)固定负荷源为非负实数，正荷源形成实稳定多项式，任意正象限点的异位 $\partial_i\partial_j\log$ 非正。可固定其余实参数后看 $\partial_i\log$ 沿 $j$ 向上半平面的虚部非正，取边界导数即可。同位来自对数凹性。下一步用 $\langle(X_i+\mathrm iY_i)(X_j+\mathrm iY_j)\rangle_t\ge0$ 的配对展开，第三步用[单腿交错](../traceaxis/tilt.md#与普通源相同的交错)。末式也可直接将
$$
    G_t(i,f)=t^{-1}\langle X_i\rangle_t
                    =\sum_j\frac{p_j}{1+\lambda_j t^2/2},
                       \qquad p_j\ge0,\quad\sum_j p_j=P_i(f)
$$
按 $-t\partial_t$ 微分。这里允许 $\lambda_j=0$，在稳定逼近上按正源取单腿对数导数，固定负源为 $f$ 的倍数，沿正源 $x f$ 为常数加仅有负实极点、留数非负的分式，由总荷守恒重分配源即得。传到极限给出 $R_t(i,f)\le2P_i(f)$。故
$$
       \|S_t\|_{\rm HS}^2\le t^2 R_t(a,a),\qquad
            \sum_i v_i R_t(i,f)^2\le 2R_t(a,f).                     \tag{4}
$$

[横向微分式 (5)、(6)](transverse.md#第三阶符号的微分式)给任意非负 $w$，
$$
      G'_t(w,w)\le R_t(w,w)/t+
                    C_1 t^{-1/2}R_t(f,w)^{1/2}G_t(w,w)^{3/4}.
$$
取 $G_t=\int h h^{\mathsf T}\,d\nu(h)$，其中 $h\ge0$，[条件开块](transverse.md#用横向核自身作非负分解)给出这种分解。将 $w=D h$ 代入并积分。左边是 $H(t)H'(t)$，只对一个 $G_t$ 求导，分解仅作点上估计。右边首项用迹的 Cauchy，末项用 Hölder 和
$$
    \int R_t(f,Dh)^2\,d\nu=G_t(b_t,b_t),
                   \qquad \int G_t(Dh,Dh)\,d\nu=H(t)^2 .
$$
除以 $H(t)$，忽略全零情形，由 (4) 得
$$
             H'(t)\le R_t(a,a)^{1/2}+
                           C_1t^{-1/2} G_t(b_t,b_t)^{1/4} H(t)^{1/2}.
                                                                    \tag{5}
$$

## 先沿图列取限

磁根参数按降序在一条子列上全部收敛，极限参数之和至多为 $G_0(f,f)$ 的统一上界。对固定 $t$，[横向微分式 (7)](transverse.md#第三阶符号的微分式)给
$$
             R_t(f,f)\longrightarrow r(t)
                 =\sum_j\frac{t^2\lambda_j^2}{(1+\lambda_j t^2/2)^2}
                            \longrightarrow0\qquad(t\to\infty).
$$
末步逐项以常数乘 $\lambda_j$ 支配。由[高斯回归](../arrival/gaussian.md#结论)有 $R_t(F,F)\to0$，由 $R_t$ 的 Cauchy 亦有 $R_t(f,F)\to0$。故 (1)、(3) 给
$$
   \limsup_n R_t(a,a)\le C^2 r(t),\qquad
             \limsup_n R_t(a,f)\le C r(t).
$$

进一步，由 $b_t\le 2C(f+F)$ 与非负横向二点，
$$
 \begin{aligned}
 G_t(b_t,b_t)&\le 2C G_t(b_t,f+F)
                     \le 2C G_0(b_t,f+F)+o_t(1),\\
 G_0(b_t,f+F)^2&\le 2R_t(a,f) H(0) G_0(f+F,f+F).
 \end{aligned}
$$
第一行的 $f$ 项用 (3) 上方所用的单腿交错，$F$ 项由[高斯行](line.md#结论)或将 $b_t$ 当作一枚磁范数有界的窗直接作高斯回归。第二行用 (4) 和 $\sum_i v_iP_i(k)^2\le H(0)G_0(k,k)$，后者只须用 $G_0^{1/2}D G_0^{1/2}$ 的算子范数。于是
$$
               \limsup_n G_t(b_t,b_t)\le C_2 r(t)^{1/2}.
$$

取 $M(T)=\limsup_n\sup_{0\le t\le T}H(t)$。对 (5) 先在图上积分，右边 $H(t)$ 用该图的区间上确界代替。固定 $T$ 后，[有限场上界](transverse.md#结论)、(1)、(3) 使其余因子有统一可积上界，可用逆 Fatou，故
$$
       M(T)\le C+C_3\int_0^T r(t)^{1/2}dt+
                      C_3 M(T)^{1/2}\int_0^T t^{-1/2}r(t)^{1/8}dt .
$$
第一份积分为 $o(T)$，第二份为 $o(\sqrt T)$，即得 (2)。若预先固定 $X_f$ 的极限分布，所有子列给出同一 $r(t)$，因为磁指数矩按紧集收敛，转角与微分决定 $R_t(f,f)$ 的极限。
