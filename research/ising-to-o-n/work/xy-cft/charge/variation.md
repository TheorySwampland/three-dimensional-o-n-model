# 相消散度在全部磁词上的一阶共形变分

**条件推导，待复核。** 取[双包络余项](envelope.md)的格点前提及所给出的非零 $W$，用同一条双向纪录列。令
$$
         \epsilon_n=d_n/w_D(n),\qquad
                    Y=D+c_n F,\qquad W_n=n^4Y/d_n .
$$
$\epsilon_n\to0$，且 $1/\epsilon_n$ 为次幂以下。给定一组互离点 $x_l$ 及内部颜色，$z_l$ 为 $n x_l$ 的最近格点。写
$$
        M_n=z(n)^{-m}E\prod_{l=1}^m s^{a_l}_{z_l},\qquad
        \partial^{(n)}_{l,i}M_n=n\,\nabla_{z_l,i} M_n .
$$
这里 $z(n)^2=g(n)=E[s_0^1s_{ne_1}^1]$，$\nabla$ 使用中心差分。取 $v$ 为任意三维共形 Killing 多项式，$\rho=\operatorname{div}v/3$。则用[格点有效指数](balance.md) $\Delta_n$，
$$
 \boxed{\qquad
   \frac1{\epsilon_n}
       \sum_l\left(v(x_l)\cdot\partial^{(n)}_l+
                         \Delta_n\rho(x_l)\right) M_n
         \ \longrightarrow\
        -\int_{\mathbb R^3} v(x)\cdot
                         [W(x)\prod_l\Phi^{a_l}(x_l)]\,d^3x .
 \qquad}                                                            \tag{1}
$$
右端先在每枚磁腿挖去半径 $\alpha$ 的光滑径向小球，最后送 $\alpha\downarrow0$。此极限存在且不依赖径向截断形状，在无穷远绝对可积。以上在互离紧集上一致。特别对常向量，右端必为零，因为格点有精确共同平移。因此任何该类余项对全部磁词满足
$$
                      \int [W(x)\prod_l\Phi^{a_l}(x_l)]\,d^3x=0 .    \tag{2}
$$
(2) 尚未给出被积函数逐点为零。以下不对单独的 $M_n$ 与极限之差假定幂次速率。

## 外部截断

对固定的 $n$，有原格恒等式
$$
       z(n)^{-m}\sum_{y,j} n v_j(y/n)
                E[Y_j(y)\prod_l s^{a_l}_{z_l}]=0 .                 \tag{3}
$$
因为次数至多二的多项式用中心差分给精确梯度，而 $V_{ii}=U_{ii},V_{ij}=c_n U_{ij}$（$i\ne j$）是一张对称无迹矩阵。

说明求和与极限。令 $L=|y|_\infty\gg n$。大距离一侧取 $Y_j(y)$，半径 $L/512$；另一侧取全部归一磁词，半径 $C_0 n$，其两倍半径自由盒预测由[分离预测](../stress/fixed.md#用一阶预测控制全分离核)一致有界。$Y$ 均值为零且为内部单态，故由[两端有号预测 (1)](../channel/collar.md)及[双向纪录上盖](balance.md#纪录上的全尺度上盖)，任取小 $\delta>0$ 有
$$
    \left| z(n)^{-m} E[Y_j(y)\prod_l s^{a_l}_{z_l}]\right|
        \le C_\delta d_n L^{-4}(L/n)^\delta(n/L)^{2\sigma},
                      \qquad 2\sigma>1 .
$$
乘 $n v$ 至多再付 $C L^2/n$，故除 $d_n$ 后每二进壳费用至多 $C (n/L)^{2\sigma-1-\delta}$，可和。对 $V$ 也有同样估计，用 $C_{n,\delta}L^{-3+\delta}$ 代替 $d_n L^{-4}(L/n)^\delta$。因此先在 (3) 加光滑远截断，分部积分时落在截断上的一阶差多付 $1/L$，误差也趋零。

## 围住每枚磁点

取 $r=\alpha n$，$\alpha>0$ 足够小。按[两球平衡](balance.md#从两处小球读出真实有效指数)的径向窗 $\chi$ 分开各枚磁点和外区。先用 $x'_l=z_l/n$ 代替 $x_l$。在 $y=z_l+h$，精确展开
$$
          n v(x'_l+h/n)
             = n v(x'_l)+\rho(x'_l)h+\Omega_l h+q(h)/n ,
$$
其中 $\Omega_l$ 反对称，$q$ 是固定二次齐次向量。按 $h$ 的半径 $b=r,r/2,\ldots$ 逐环处理，最后为固定格宽底球。$f_b$ 表相应窗口。

* 常数项使用极向量
  $$
                    H_{b,j}=\sum_h f_b(h)Y_j(h)s_0 .
  $$
  由[一阶定标](dipole.md)，可换成 $\lambda^\partial(H_b)\nabla_j s_0$。在平移回 $z_l$、与其它磁点同测、再乘 $n$ 及磁单位后，误差至多 $C d_n (b/n)^{\eta-\delta}$。确实 $m_{C_1 b}(H_b)\le C b^{-1} z(b) d_n(n/b)^\delta$，在半径 $c_1 n$ 使用一阶余项，最后与各个磁点分别预测。定标主项按 $b$ 求和恰为 $-P_r(c_n)\,v(x'_l)\cdot\partial^{(n)}_l M_n$。
* 伸缩项使用 $\sum_h f_b(h) h\cdot Y(h)s_0$，相同预测界只去掉 $b^{-1}$。按[零阶定标](magnetic.md)换成单磁点，同样误差后合成 $-B_r(c_n)\rho(x'_l)M_n$。
* 旋转项把 $h$ 换成 $\Omega_l h$，整份零阶系数恒为零，因为它是反对称矩阵上线性的立方不变量。
* 二次项直接用同一分离上界，每环至多 $C d_n (b/n)^{1-\delta}$。

取 $\eta$ 为两次幂降中较小者，再取 $\delta$ 足够小，误差总和为 $O(d_n\alpha^{\eta'})$，其中 $\eta'>0$。这些操作对底球成立，因为 $d_n$ 有任意小负幂下界；那里直接用固定支撑的上确界即可。$P_r,B_r$ 定义见[两种通量 (1)](translation.md)。

## 换成实际指数

令 $I_n(\alpha)$ 为 (3) 的外区之和除以 $d_n$。由分离核和上面的绝对尾，固定 $\alpha$ 时它趋于 (1) 右端积分的相应截断，尚不带负号。以上四项给
$$
   I_n(\alpha)
      =\frac{P_r(c_n)}{d_n}
               \sum_l\big(v(x'_l)\cdot\partial^{(n)}_l
                                +\Delta_n\rho(x'_l)\big)M_n
        +\frac{B_r(c_n)-\Delta_n P_r(c_n)}{d_n}
                  \sum_l\rho(x'_l)M_n+O(\alpha^{\eta'}).
$$
第二项的上极限绝对值至多 $C\alpha^{\eta'}$。直接在[两球平衡 (5)](balance.md#从两处小球读出真实有效指数)取 $N=n$，其外区项除以 $d_n$ 后极限为零，正因为[所选余项的全部两磁腿为零](envelope.md)。一切正固定 $\alpha$ 都有 $P_r(c_n)/w_D(n)\to-1$。因此截断积分彼此之差受两份 $O(\alpha^{\eta'})$ 控制，给出共同极限及 (1)。同一证明适用任何上述径向窗。位置换回 $x_l$ 的误差至多 $O(1/(n\epsilon_n))$，用到了分离点一阶差商一致有界。对于恒速，格点各腿同时平移一格不改配对，按二阶差商界将其与各腿导数之和比较，差也是 $O(1/n)$，故 (2) 成立。
