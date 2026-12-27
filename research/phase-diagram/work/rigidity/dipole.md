# 零场下近邻能量与任意同尺度长键的首项

研究推导，待复核。三维最近邻单位球面模型，任意固定有限 $N\ge2$，$\beta$ 在有序集内任一紧区间 $J$。记 $m=m_*(\beta)>0$，$\rho$ 为体刚度，$\rho'=\partial_\beta\rho$。取严格零场偶周期极限 $\pi$，或任一平移不变 Gibbs 态。写
$$
 U=\tfrac12\sum_{|z|=1}s_0\cdot s_z,\qquad q(x)=\frac{x}{|x|^3}.
$$

## 结论

若 $x,y\in\mathbb Z^3$，$|x|,|y|,|x-y|$ 都在 $[c R,C R]$，$0<c<C<\infty$ 固定，则有某个 $\sigma>0$，一致地
$$
 \boxed{\quad
    \operatorname{Cov}_\pi(U,s_x\cdot s_y)
       =\frac{(N-1)m^2\rho'}{32\pi^2\rho^2}
                          |q(x)-q(y)|^2+O(R^{-4-\sigma}).
       \quad}                                                       \tag{1}
$$
这给[远端至少为 $R^{2+\delta}$ 的检验](../thresholdshell/collinear.md)以外的情形，特别允许 $x=-y$。两磁点和能量点无需共线。$q$ 在去心空间单射，故只要 $\rho'\ne0$，这些位置上的相关首项符号就相同。

在沿纵轴 $T$ 选向的纯态 $\nu$ 中，$Y$ 是任一横向坐标，有
$$
 \boxed{\quad
     \operatorname{Cov}_\nu(U,Y_xY_y)
        =-\frac{m^2\rho'}{16\pi^2\rho^2}q(x)\cdot q(y)
                                         +O(R^{-4-\sigma}).
       \quad}                                                       \tag{2}
$$
即使 $x$ 与 $y$ 在相反半轴上，两个公式仍用**严格零场**。以下用[两窗分别调和](harmonic.md)证明，避免把有场的宏观分离式在固定格距下直接撤场。

## 去掉非偶极分量

取 $D=U-\nu U$，用[两窗式 (1)](harmonic.md#两个同时变动的中心)的记号。先取 $\theta,\eta$，再缩小 $a$ 使 $a<\eta/20$。断言在任一固定紧环带上存在实数 $A_R$，使
$$
          F_R(u,v)=A_R q(u)\cdot q(v)+O(R^{-\delta}),
                       \qquad |A_R|\lesssim_\epsilon R^\epsilon    \tag{3}
$$
对某个 $\delta>0$ 一致成立。这里 $u=v$ 也允许，环带只排除原点。

给出截断的误差。记 $H=R^a,\ h=H^{1/100}$。在 $1/h\le |v|\le h$ 固定 $v$，把 $F_R$ 看作 $1/H\le |u|\le H$ 上的函数。先把 $F_R$ 换成其**环带**调和延拓 $V$，误差至多 $C H^2 R^{-\eta}$，由 Laplace 余项及球内的二次屏障得到。用 $P_l$ 表示对球面方向投影到 $l$ 阶三维球谐。令 $f_l^-,f_l^+$ 分别为内、外边值的 $P_l$ 投影。球谐加法公式和 Cauchy 给
$$
 \|f_l^-\|_\infty\le C_\epsilon (2l+1) R^\epsilon H^{7/2} h^{1/2},
   \qquad
 \|f_l^+\|_\infty\le C_\epsilon (2l+1) R^\epsilon H^{-1/2} h^{7/2}.
$$
在半径 $t$ 处的延拓为
$$
 P_l V(t\omega,v)=
    f_l^-(\omega)\frac{t^{-l-1}-H^{-2l-1}t^l}{H^{l+1}-H^{-3l-1}}
  + f_l^+(\omega)\frac{t^l-H^{-2l-1}t^{-l-1}}{H^l-H^{-3l-2}}.
                                                                    \tag{4}
$$
对于 $1/h\le t\le h$，各 $l\ge3$ 项合计至多
$C_\epsilon R^\epsilon(H^{-1/2} h^{9/2}+H^{-1/2} h^{7/2})$。对于 $l=0,1,2$，增长解改用 $t=1$ 与 $t=H$ 的值。$P_l V(\omega,v)$ 至多 $C_\epsilon R^\epsilon h^{7/2}$，故 $t^l$ 的系数为
$$
       \frac{f_l^+-H^{-l-1} P_l V(\omega,v)}
                    {H^l-H^{-l-1}}
           =O_\epsilon(R^\epsilon H^{-1/2}h^{7/2}) .
$$
因而在中间环带，$F_R$ 可以换成
$$
    \sum_{0\le l\le2} |u|^{-l-1} P_l^u F_R(\widehat u,v)
$$
而误差至多 $C H^{-1/3}$，选 $\epsilon<a/1000$。交换 $u,v$ 后在第一变量单位球上再用一次此式，损失至多 $C h^3$。于是
$$
    F_R(u,v)=
       \sum_{0\le l,j\le2}
         |u|^{-l-1}|v|^{-j-1} B_{lj}(\widehat u,\widehat v)
                  +O(H^{-1/4}),\qquad
       B_{lj}=P_l^u P_j^v F_R|_{S^2\times S^2}.                     \tag{5}
$$
以上仅使用到 $a$ 任意小正数的环带。

在两半径均等于 $t$ 处投影，由[两窗上界](harmonic.md#两个同时变动的中心)，
$$
       \|B_{lj}\|_\infty
          \lesssim_\epsilon t^{l+j+2}
                   (R^\epsilon t^{-4}+H^{-1/4}).
$$
$l+j<2$ 时取 $t=h$，$l+j>2$ 时取 $t=1/h$，均得到严格负幂。余下的 $(0,2),(2,0)$ 由格上立方对称严格消失，因为立方群不固定任何非零二次无迹矩阵。$(1,1)$ 是在同时变换两变量下不变的双线性型，故必为 $A_R\widehat u\cdot\widehat v$。应用 (5) 得 (3)。这一步使用三向近邻能量之和，单独保留某一格边方向时要另处理两个二次无迹分量。

## 用纵向窗求系数

取非负、非零、光滑 $f$，支在以 $\mathbf e_1$ 为中心、半径 $1/8$ 的球内。写 $f_i=f(i/R)$，$I=\int f(u)|u|^{-4}du>0$。按[零场纵向单腿 (1)](../thresholdshell/cusp.md#结论)，有限步平移只改动较低阶，
$$
 R^3\nu\left[D R^{-2}\sum_i f_i(T_i-m)\right]
       =\frac{(N-1)m\rho'}{32\pi^2\rho^2} I+O(R^{-\delta}).          \tag{6}
$$
此后 $\delta>0$ 可逐步缩小。令 $\tau=\theta/20$，取二次幂 $n\asymp R^{1-\tau}$，按边长 $n$ 的立方块 $B$ 铺格，$\overline f_B$ 为块内平均。记 $z_i$ 为全部横轴组成的向量，$z_f(B)=\sum_{i\in B}f_i z_i$，$z(B)=\sum_{i\in B} z_i$。用[纵窗的二次逼近 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/window.md#结论)，可将 (6) 左侧的纵向窗换成下式的中心化，
$$
      -\frac{1}{m R^2}
          \sum_B\frac{1}{|B|}
             \left(z_f(B)\cdot z(B)-\frac{\overline f_B}2|z(B)|^2\right).
                                                                    \tag{7}
$$
原误差二阶范数至多 $C((n/R)^{1/2}+\sqrt R/n)$。误差支撑全在距 $D$ 至少 $cR$ 的同一侧，用 $D$ 的反射预测使 $R^3$ 只剩任给小幂，所以配对误差仍为 $O(R^{-\delta})$。

将 (7) 中每个 $Y_i$ 换成 $Y_R(i/R)$。具体地，对 $g=f$ 或 $g=1$，在 $\sum_{i\in B}g_iY_i$ 中作此变更，系数的差支在 $B$ 的 $s$ 邻域内，绝对上界为常数。在距块边界大于 $s$ 的内侧，上界为 $C(s/R+1/s)$，用一次格点求积及 $f$ 的光滑性。于是系数差的绝对和至多 $C n^2 s$，结合 (3) 的[横向二点输入](harmonic.md#零场四阶的幂余量)的绝对行和 $O(n^2)$，误差二阶范数至多 $C n^{5/2}(s/n)^{1/2}$。变更前后八阶范数都至多 $C n^{5/2}$，故误差四阶范数至多 $C n^{5/2}(s/n)^{1/6}$。逐块相加后，(7) 的二阶误差至多
$$
          C R^{-2}(R/n)^3 n^2 (s/n)^{1/6}
             = O\big(R^{\tau+(\tau-\theta)/6}\big).
$$
仍是严格负幂，仍可与 $R^3 D$ 配对。

因此 (6) 的左侧等于
$$
 -\frac{N-1}{mR^3}\sum_B \frac{1}{|B|}
              \sum_{i,j\in B}(f_i-\overline f_B/2)F_R(i/R,j/R)
             +O(R^{-\delta})
       =-\frac{N-1}{2m} A_R I+O(R^{-\delta}).
$$
末步先用 (3)，再把 $q(j/R)$ 换为 $q(i/R)$，费用 $O_\epsilon(R^\epsilon n/R)$，同一块内 $f,|q|^2$ 也有这样的误差，最后用 Riemann 和。故
$$
                     A_R=-\frac{m^2\rho'}{16\pi^2\rho^2}
                                      +O(R^{-\delta}).               \tag{8}
$$

## 回到两个确定点

可选 $\phi$ 使除常数外多项式矩至固定阶 $k>10/\theta$ 均为零。只须取同一径向核若干不同尺度的线性组合，对有限个偶次数解 Vandermonde 方程。以格点为中心时，离散归一及对应矩的误差小于任意固定负幂，由光滑紧支撑的求积公式或逐坐标 Poisson 求和。对 (2) 中互离的三点，在各自宽 $s$ 的两窗中作高阶平均，按[三处高阶差分](../thresholdshell/elbow.md#从波到点)余项为 $O((s/R)^k)$。具体使用有限差分 Taylor 多项式，整步平移的二项式系数是位移的多项式，余项用同阶差分的 $O_k(R^{-k})$ 界。混合方向可在同一空带转移上合并各坐标的差分，或对中间位置把位移分到另外两枚插入上。结合 (3)、(8) 得 (2)。

最后按[态分类的适用范围](../../input/README.md)，内部正交不变的联合量可在 $\nu$ 计算。写
$$
    \nu(D s_x\cdot s_y)
       = m\nu(D T_x)+m\nu(D T_y)+(N-1)\nu(D Y_xY_y)
                           +\nu(D(T_x-m)(T_y-m)).
$$
最后一项由[两枚中心化纵腿 (6)](harmonic.md#互离点的粗界)为 $O_\epsilon(R^{-5+\epsilon})$。前两项用 (6) 所用的逐点公式，中间用 (2)，给 (1)。没有将平移不变态分类用于任意外界。
