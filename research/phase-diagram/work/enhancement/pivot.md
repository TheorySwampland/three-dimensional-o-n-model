# 只留活动圆周的终点校正

研究推导，待复核。取 $N=3,4$ 的有限连通零场普通指数图，固定 $s_a=e_X$。第一块用 $X,Y$ 二维，余下 $l=N-2$ 维记为 $V$。令 $r_i=X_i^2+Y_i^2$，半径表律为 $\nu$。固定 $b\ne a$，置 $t=C_{ab}=X_b$，$r=r_b$，$G=\langle t\rangle$。以下在同一个图上选好两个光滑实函数 $w,\lambda$，然后在任意改键时保持不变。

## 结论

有 $w,\lambda\ge0$，使读数
$$
        H=t+w(r)-\lambda(r)Y_b^2
$$
具有三条性质。

* 在任何非负强度表下，$\langle H\rangle=\langle C_{ab}\rangle$。
* 在原表律下，$E[H\mid r_b]=G$。
* 给定全部半径，$W=E[H\mid(r_i)_i]$ 随每条键强不减，随每个 $r_i,\ i\ne a,b$ 不减。

与[两种角读数](lock.md)不同，这里只用一张条件圆周。设 $\theta$ 为该圆周，给定表后
$$
     W=\sqrt r\,\langle\cos\theta_b\rangle_r
        +\frac{r\lambda(r)}2\langle\cos(2\theta_b)\rangle_r
                         +w(r)-r\lambda(r)/2 .                       \tag{1}
$$
故第三条由圆周 Ginibre 得出。特别对任一点对 $e$，
$$
       \operatorname{Cov}(C_{ab},C_e)
          =\nu\,\partial_{J_e} W
            +E_\nu\operatorname{Cov}_\nu(W,P_e+U_e\mid r_b),
$$
其中 $P_e,U_e$ 是两块的条件点积，导数不作用在 $w,\lambda$ 上。第一项和条件协方差内的 $P_e$ 项都非负，后者由[半径格条件](../../../ising-to-o-n/work/phase-diagram/tilt.md#二倾斜场轴)而来。$U_e$ 项仍为非正方向。另有逐点的无偏关系
$$
                E[H\mid X_b]=X_b ,
$$
因而把 $H$ 乘任一 $X_b$ 的函数也保留相应等式。

## 留住 $X$ 方向的转动

在垂直于 $X$ 的子空间内，同时转动 $Y$ 与 $V$ 中的一根轴 $V^p$，取
$\delta Y=V^p,\ \delta V^p=-Y$。对 $Y_b V_b^p f(r)$ 分部并把 $p$ 求和，得到
$$
       E\big[(1-r-lY_b^2)f(r)+2(1-r)Y_b^2 f'(r)\big]=0 .
$$
因为转动不改 $X_b$，还可乘任意 $X_b$ 的函数。选 $f=w/(1-r)$，其中 $w$ 光滑且在一处为零，给出
$$
         \lambda(r)=(l-2)w(r)/(1-r)-2w'(r).                         \tag{2}
$$
因此第一条及无偏关系对任一这种 $w$ 都成立。第一条也允许新图不连通。

以 $m$ 记原来 $r$ 的密度，置
$$
    P(r)=E[X_b\mid r],\qquad D(r)=E[Y_b^2\mid r].
$$
上述分部给
$$
                (2Dm)'=\left(1-\frac{(l-2)D}{1-r}\right)m          \tag{3}
$$
于开区间。不能在 $l\le2$ 时另假设 $Dm$ 在一处为零。取
$$
           w(r)=\frac{\int_0^r [G-P(u)]m(u)\,du}{2D(r)m(r)} .         \tag{4}
$$
$m$ 为 $(1-r)^{l/2-1}$ 乘光滑正因子，$D$ 为 $r$ 乘光滑正因子，$P$ 也光滑，均由端点的角积分得到。故 $w$ 光滑至两端，近一处把分子写成 $\int_r^1(P-G)m$ 可见 $w(1)=0$。由 (2)–(4)，
$$
                    w-\lambda D=G-P .
$$
于是第二条成立。$P$ 非降，因 $r$ 增大时其余半径的条件律按格序上升，给定其余表的角均值也上升。故 $w\ge0$。

## 系数的符号

要证 $\lambda\ge0$，只需在 $P(r)<G$ 时证 $w(r)\ge G-P(r)$。若 $l=2$，(3) 的右边是 $m$，直接用 $P$ 单调即可。$l=1$ 时，先证
$$
                     P'(r)\ge\frac{G-P(r)}{2(1-r)} .                \tag{5}
$$
一方面 $P(r)/\sqrt r$ 非降，因它是条件圆周单位角的读数，用上面相同的格序与 Ginibre 比较。故 $P'\ge P/(2r)$。另一方面 $P(r)/r$ 非增。事实上固定 $s_a,s_b$ 后积分掉其余点，所得未归一核为 $K(t)=\sum_{n\ge0}c_n t^n$。由[两端核的导数次序](../../../ising-to-o-n/work/longitudinal-zero/terminal.md)，$c_n>0$，$(n+1)c_{n+1}/c_n$ 非增。写 $b_j=\int\cos^{2j}\theta\,d\theta/(2\pi)$。则
$$
      \frac{P(r)}r=
       \frac{\sum_{j\ge0} c_{2j+1} b_{j+1} r^j}
            {\sum_{j\ge0} c_{2j}b_j r^j}.
$$
同次系数之比为 $(2j+1)c_{2j+1}/[(2j+2)c_{2j}]$，随 $j$ 不增。把 $r$ 增大只会使分母归一的次数按随机序上升，故商非增。于是 $G\le P(1)\le P(r)/r$，证得 (5)。

现在在 $P(r)<G$ 的区间内，用 (3) 计算
$$
  \frac{d}{dr}\left[\int_0^r(G-P)m-2Dm(G-P)\right]
      =Dm\left[2P'-\frac{G-P}{1-r}\right]\ge0 .
$$
中括号在零处为零，得到需要的下界。这样三、四分量的系数符号都得证。
