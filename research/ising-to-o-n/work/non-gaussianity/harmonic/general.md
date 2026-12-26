# 任意层间收缩的临界压强与各阶响应

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限 $N\ge3$。在偶周期磁化率端点先取该温度的周期热力学极限，假设 W 及可积二荷纪录，取[实场下余收缩](tilt.md)的共同子列。下面去掉[临界混合压强](schur.md)关于裸 Schur 补的额外条件，无需限制主空间趋一的速率，也无需限制余空间靠近正负一的模式数。

## 矩阵条件

取 $m$ 份独立原层，$m$ 任意固定。$M$ 是所有主磁读数的直和，实维数 $r=mN$，$\pi_i$ 取第 $i$ 层的主分量。$X$ 是一切余模式，协方差为 $\mathcal K$。写
$$
  \mathcal B=
    \begin{pmatrix}C&D^{\mathsf T}\\D&S\end{pmatrix},\qquad
        A=I-C,\qquad R_0=(\tau I+A)^{-1/2},
     \qquad W_{\mathcal B}=\tfrac12 (M,X)^{\mathsf T}
                                           \mathcal B (M,X).
$$
矩阵实对称。任意全空间层间收缩 $\|\mathcal B\|\le1,\ \mathcal B_{ii}=0$ 都适用。所需的确切条件只有
$$
 \boxed{\qquad
     \mathcal B\preceq I,\qquad
          \|A\|\le C_*,\quad \|S\|\le1,\quad S_{ii}=0 .
      \qquad}                                                       \tag{1}
$$
$C_*<\infty$ 固定。因而主模的对角层内作用、同层的主余交叉作用都可保留。令
$$
     T=\mathcal K^{1/2}S\mathcal K^{1/2},\qquad
     A_*=A-D^{\mathsf T}\mathcal K^{1/2}(I-T)^{-1}\mathcal K^{1/2}D .
$$
用当前格距的量。记 $G$ 是与 $X$ 同协方差的中心实高斯。取 $\mathcal L$ 为[单层磁根剖面](../continuation/response/ising.md#固定空间分块的双层窗口)。

## 结论

取 $q=1+s\tau$，$0\le s\le s_0$，$s_0>0$ 固定充分小。则
$$
 \boxed{\begin{aligned}
     &\det(\tau I+A)^{1/2}
                         \mathbb E e^{q W_{\mathcal B}}\\
     &\quad=
        \frac{\det{}_2(I-T)^{-1/2}}{(2\pi)^{r/2}}
        \int_{\mathbb R^r}
           e^{-u^{\mathsf T} R_0 A_* R_0 u/2+s|\eta R_0u|^2/2}
                            \prod_i\mathcal L(\eta\pi_i R_0u)\,du
                     +o(1).
 \end{aligned}}                                                     \tag{2}
$$
右边主项在固定正紧区间内。误差对 (1) 及所述 $s$ 一致。特别 $s=0$ 时，左侧唯一要扣除的发散因子是 $\det(\tau I+A)^{-1/2}$，所有速率的过渡都保留在右边。

另给任意固定次的响应。写 $W_J(x)=x^{\mathsf T}J x/2$，并在下式中取
$$
       Q(u,x)=\text{有限个 }u_j,\ \langle w,x\rangle,\
                                        W_J(x)\text{ 的多项式} .
$$
每一列 $\|w\|\le1$，每一 $J$ 为实对称阵，$J_{ii}=0,\ \|J\|\le1$。允许参数随格距变化，次数、项数和系数有固定上界。则 (2) 带上 $Q$ 后的精确形式是
$$
 \boxed{\begin{aligned}
    &\det(\tau I+A)^{1/2}\,
         \mathbb E\!\left[e^{q W_{\mathcal B}} Q(R_0^{-1}M,X)\right]\\
    &\quad=\frac1{(2\pi)^{r/2}}\int_{\mathbb R^r}
        e^{-y^{\mathsf T}A y/2+s|\eta y|^2/2}
                  \prod_i\mathcal L(\eta\pi_i y)\,
      \mathbb E_G\!\left[e^{W_S(G)+(Dy)^{\mathsf T}G}Q(u,G)\right]du
                +o(1),\qquad y=R_0 u .
 \end{aligned}}                                                     \tag{3}
$$
因此微分的方向可以同时混合空间和颜色。主模式按 $(\tau I+A)^{1/2}$ 缩放，归一因子固定在微分基点。

## 高斯一侧

记
$$
    l=Dy,\qquad d=l^{\mathsf T}(I-S)^\dagger l,\qquad
        b=y^{\mathsf T} A y-d,\qquad H=\eta |y|.
$$
由 $I-\mathcal B\succeq0$，$l\in\operatorname{Ran}(I-S)$，$b\ge0$ 且 $\|l\|^2\le2d$。于是
$$
                   |u|^2=H^2+b+d .
$$
因 $\|\mathcal K\|\le\theta<1$，按[夹心 Schur 补 (3)](blend.md#schur-补)有 $A_*\succeq cA$，其证明只用 $I-\mathcal B\succeq0$。$\det{}_2(I-T)$ 有一致正上下界，因为 $\|T\|\le\theta$ 且二范数一致有界。高斯积分给 (3) 在 $Q=1$ 时的右边恰为 (2) 的主项，一次迹由 $S_{ii}=0$ 消失。结合 $\mathcal L$ 的高斯上界和紧集正下界，这一主项有要求的上下界。

对多项式 $Q$，高斯一侧仍有一致的可积包络。事实上可将 $W_S(G)+l^{\mathsf T}G$ 的系数稍微加至 $1+\xi$，其指数的 $1+\xi$ 阶范数仍至多
$C\exp\{(1-c')y^{\mathsf T} A y/2\}$。这是因为
$$
  (1+\xi)\mathcal K^{1/2}(I-(1+\xi)T)^{-1}\mathcal K^{1/2}
                  -\mathcal K^{1/2}(I-T)^{-1}\mathcal K^{1/2}
$$
的算子范数为 $O(\xi)$，且 $\|l\|^2\le 2 y^{\mathsf T} A y$。$W_J(G)$ 有一致的小指数矩，仍由零迹和夹心阵二范数界，故对 $Q$ 用 Hölder 即可。

## 平滑后的主磁参数

以 $g$ 表独立的标准实 $r$ 维高斯，$0<\epsilon\le1$ 固定。令
$$
     A_q=qA-(q-1)I,\qquad
     U(z,X)=-z^{\mathsf T}A_q z/2+q\big(W_S(X)+(Dz)^{\mathsf T}X\big).
$$
在 (3) 左边把 $qW_{\mathcal B}=|M|^2/2+U(M,X)$ 换为
$|M|^2/2+U(M+\epsilon g,X)$，保留插入中的原 $M$。所得量记为 $\mathcal Z_\epsilon[Q]$。将 $M+\epsilon g$ 的实际值记为 $y=R_0u$，雅可比恰好抵消行列式归一。置
$$
         \beta=\epsilon^{-2}-1,\qquad
         J_y=W_S(X)+(Dy)^{\mathsf T}X-d/2 .
$$
于是 $\mathcal Z_\epsilon[Q]$ 是下式关于 $du$ 的积分，
$$
    (2\pi\epsilon^2)^{-r/2}
        e^{-q b/2+sH^2/2}
        \int e^{qJ_y-\beta |M-y|^2/2}
                  Q\big(u+R_0^{-1}(M-y),X\big)\,d\nu_y .
                                                                    \tag{4}
$$
$\nu_y$ 是[余收缩](tilt.md)中未归一的独立层主模倾斜。内积分中 $|Q|$ 至多为 $(1+|u|)^n$ 乘该页 (4) 的有限个读数乘积的绝对值之和再乘固定常数，$n$ 固定。事实上 $\|R_0^{-1}\|\le\sqrt{1+C_*}$。

## 统一尾界

先取 $H>L\sqrt{\log(1/\eta)}$，其中 $L$ 固定待选。对 (4) 内积分，按 Hölder 使用[余收缩的两端估计 (1)、(2)](tilt.md#三个估计)，分别以幂
$$
          b_1=1-b_2-b_3,\qquad
          b_2=(s\tau+b_3)/(a\tau),\qquad b_3=\xi\tau
$$
分配三项。$a>0$ 为该处常数，$\xi>0$ 和 $s_0$ 充分小，故 $b_1\ge1/2$，并且 $b_1+(1+a\tau)b_2=q$。第三项为 $Q$ 的 $1/b_3$ 阶范数。

在 $\nu_y$ 下的这个范数至多
$$
        C_Q (1+|u|+|y|+1/b_3)^{C_Q} e^{b_3|y|^2/2}.
$$
确实用 Cauchy 退到独立零场并付二倍阶数，零场各因子用[未相互作用的矩 (4)](tilt.md#有限个观测量与低空间模式)。先取 $\xi,s_0$ 足够小，利用 $|u|\lesssim|y|$，得到 (4) 的绝对值至多 $C_{\epsilon,Q}\eta^{-C_Q}(1+|y|)^{C_Q}e^{-cH^2}$。因 $du\lesssim dy$，选择 $L$ 充分大使这一段积分趋零。

余下 $H\le L\sqrt{\log(1/\eta)}$，有 $d\le C_*|y|^2\le T_0/4$，$T_0=\tau^{-1}\log^3(1/\eta)$。再取 $s_0$ 不超过[插入估计 (6)](tilt.md#插入有界个数的读数)中的 $a_1$，用该式。令 $K_0=e^{C_0(1+H)}$，(4) 绝对值至多
$$
    C_{\epsilon,Q} (1+|u|)^n e^{-cH^2-c b+C_Q H}
              \Big(\mathbf1_{d<K_0}+e^{-c d}+e^{-c\tau T_0}\Big).
$$
第三项的积分趋零，因为区域体积及 $|u|$ 的上界只损失 $1/\eta$ 的固定次幂。第二项有一致的高斯尾。第一项也有可积包络，因为此时 $|u|^2\le H^2+b+e^{C_0(1+H)}$，对每个固定 $j$，多乘 $(1+|u|)^j$ 以后仍一致有界。以上尾界也适用于 $|Q|$。

## 紧集内的比较

在 $u$ 的任意固定紧集上，$H,d$ 都有界，$\|l\|\le\sqrt{2d}$。在 $\mu_y$ 下，
$$
       M-y,\quad \langle w,X\rangle,\quad W_J(X)
$$
的任意固定有限组联合读数可在极限中换成
$$
              g,\quad \langle w,G\rangle,\quad W_J(G)
$$
其中 $g$ 独立于 $G$。包括 $l,S$ 在内的系数可随格距变化，在各自有界范围内一致。
确实取任意序列，抽子列令 $\eta y$ 及各系数在单层协方差本征基中的固定矩阵元收敛。对固定多个正极限特征值对应的读数用[实场联合高斯极限 (2)–(3)](../largefield/pressure.md#初始强场的重叠)。余下的线性读数在二次均值中由协方差算子尾控制，层间二次型则用[两端平方谱截断](layer.md#只给主模耦合)，利用 $J_{ii}=0$ 和各层独立。两边均可这样截断。

此外 $\nu_y(1)-\prod_i\mathcal L(\eta\pi_i y)\to0$，由主磁根公式。由[插入估计 (6) 后的一致可积性](tilt.md#插入有界个数的读数)，上面的比较在乘指数和插入以后仍成立。$q\to1$，所以紧集内 (4) 的积分可换为 (3) 右边相应的积分，唯一的变动是将 $Q(u,G)$ 换成
$$
             \mathbb E_g Q(u+\epsilon R_0^{-1}g,G) .
$$
确实 $\epsilon^{-r}e^{-\beta |g|^2/2}$ 在标准实高斯下作密度，只把 $g$ 的标准差换成 $\epsilon$。这里的 $g$ 只为计算独立极限，不参与 $G$ 的加权。

结合尾界得每个固定 $\epsilon$ 时的全空间比较。新增的高斯平移对 (3) 主项的改变量为 $O_Q(\epsilon^2)$，由多项式展开和高斯一侧的可积包络。这也给每个固定 $Q$ 的 $\mathcal Z_1[|Q|]$ 一致有界，可直接用 $1+Q^2$ 作上界。

## 撤去平滑

先对平滑噪声积分，得到
$$
 \begin{aligned}
    \det(I+\epsilon^2 A_q)^{1/2}\mathcal Z_\epsilon[Q]
       &=\det(\tau I+A)^{1/2}\mathbb E
            \left[ e^{qW_{\mathcal B}} Q(R_0^{-1}M,X)e^{E_\epsilon}\right],\\
       E_\epsilon&=\tfrac{\epsilon^2}2
         f^{\mathsf T}(I+\epsilon^2 A_q)^{-1}f,\qquad
                       f=A_q M-qD^{\mathsf T}X .
 \end{aligned}
$$
因 $-s_0\tau I\preceq A_q\preceq C I$，有 $0\le E_\epsilon\le C'\epsilon^2 E_1$。对充分小的 $\epsilon$，由凸性 $e^{E_\epsilon}-1\le C'\epsilon^2(e^{E_1}-1)$。因此撤去平滑及其行列式因子总共花费至多 $O_Q(\epsilon^2)$，用 $\mathcal Z_1[|Q|]$ 的一致界即可。先令格距趋零，再送 $\epsilon\downarrow0$，得到 (3)。

如果全体层间作用按同一个非负数 $q\le1$ 衰减，可直接把 $q\mathcal B$ 看成新的收缩，在 (2)–(3) 取 $s=0$，因此从下方趋向临界也没有速率限制。特别是任意旋转、闭路错位及空间作用不保主模的情形都包含在内。这些公式是在 W 假设下得到的必要条件。
