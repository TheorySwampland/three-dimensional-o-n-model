# 斜向场下以普通簇的合并比较横向二次矩

研究推导，待复核。取 $V$ 点任意有限铁磁单位球面图，固定 $N\ge2$。在两根正交轴 $X,Y$ 内给齐次场 $h T$，其中
$$
        T=sX+cY,\qquad U=cX-sY,\qquad
   0<s\le1/2,\qquad c=\sqrt{1-s^2},\qquad 1/V\le h\le1 .
$$
写 $\mu$ 为该律，$q_i=|X_i|$。取 $[0,1]$ 值的 $C^1$ 测试 $F(q)$，逐点不减或逐点不增。设 $F\le P\le1$，$\sum_i|\partial_i F|\le u^{-1}P$，$0<u\le1$。对任一 $|f_i|\le1$ 的确定复表及任意固定 $p>1,D>0$，有
$$
 \boxed{\quad
  |\operatorname{Cov}_\mu(F,|U_f|^2)|
   \le C_{D,p}\frac{V\log(2V)}{u h\sqrt{hV}}
         \left(1+\frac{1}{s\sqrt{hV}}\right)(\mu P)^{1-1/p}
                 + C_D V^{-D}.
       \quad}                                                       \tag{1}
$$
这里 $U_f=\sum_i f_i U_i$。对垂直于 $X,Y$ 的任何一根轴，(1) 同样成立，可去掉括号及对数。常数无需依赖场角、度数和边强。

## 给定振幅的带场符号

先看 Ising，给定实际振幅 $a_i\in[0,1]$，作用为 $\sum J_{ij}a_i a_j\sigma_i\sigma_j+t\sum a_i\sigma_i$，其中 $0<t\le1$。按带鬼点的 FK 表取普通边，忘掉鬼边。每个普通簇 $C$ 的质量为 $x_C=\sum_{i\in C} a_i$，带权和为 $y_C=\sum_{i\in C} f_i a_i$。给定普通边时簇的符号独立，均值 $\tanh(t x_C)$。写
$$
  B_f=\sum_C y_C\tanh(t x_C),\qquad
  V_f=\sum_C |y_C|^2\operatorname{sech}^2(t x_C).
$$
若振幅逐点增加，可保序耦合两张普通边表，因为包括鬼边的开权逐边不减。对任意这样的两张表，有
$$
 \begin{aligned}
        |\Delta B_f|&\le\Delta B_{\mathbf1},\\
        |\Delta V_f|&\le C_D t^{-1}\log(2V)\,\Delta B_{\mathbf1}
                                                         + C_D V^{-D}.
 \end{aligned}                                                      \tag{2}
$$
沿固定开边表先增各点振幅，再一次合并两个簇。$B_f$ 中每处的系数都不减。关于第一步的方差，令 $x=x_C$。增加该簇内一个振幅时导数的模至多
$$
   2x\,\operatorname{sech}^2(tx)
            +2t x^2\operatorname{sech}^2(tx)\tanh(tx)
      \le C t^{-1}\big(\tanh(tx)+tx\,\operatorname{sech}^2(tx)\big).
$$
右边正比于 $B_{\mathbf1}$ 的增速。

合并质量为 $x,y$ 的两个簇，写 $\delta_x=\tanh(t(x+y))-\tanh(tx)$，$\delta_y$ 同理，则 $\Delta B_{\mathbf1}=x\delta_x+y\delta_y$。平方和的对角项损失分别至多 $2x^2\delta_x,2y^2\delta_y$。在 $tx\le (D+6)\log(2V)$ 时用 $x\delta_x$ 支付；否则由 $1-\tanh(tx)\le 2e^{-2tx}$ 得到可忽略的余项。对 $y$ 同样。交叉项的模至多
$2xy\operatorname{sech}^2(t(x+y))\le 2x\delta_x/t$。合并次数小于 $V$，故得 (2)。

## 只在一个平面里作保序耦合

给定平面外的坐标 $\mathcal W$，以 $r_i$ 记剩余半径。$q$ 的条件密度是独立先验乘两份符号配分，振幅 $q_i,\sqrt{r_i^2-q_i^2}$，场分别为 $hs,hc$。两份都给格条件，由 Griffiths 对不同振幅求混合导数即可，第二份的两个负链式因子相乘仍正。故以 $F$ 乘权再归一的 $q$ 与原 $q$ 可以保序耦合。若条件质量 $\mu(F\mid\mathcal W)$ 为零，可略去此份 $\mathcal W$。

在两份振幅上将两根轴各自的普通边表作 (2) 的保序耦合。在每份中给定振幅两轴条件独立。分别用上标 $X,Y$ 指两套 $B_f,V_f$，写
$$
        B_f^U=c B_f^X-s B_f^Y,\qquad V_f^U=c^2 V_f^X+s^2 V_f^Y.
$$
$|U_f|^2$ 的条件均值为 $|B_f^U|^2+V_f^U$。两轴的增量方向恰好相反。故从原份到乘权份时 $\Delta B_{\mathbf1}^U$ 有固定符号，且
$$
       |\Delta B_f^U|\le|\Delta B_{\mathbf1}^U|,\qquad
       |\Delta V_f^U|
             \le \frac{C_D\log(2V)}{hs}|\Delta B_{\mathbf1}^U|
                       + C_D V^{-D}.                                \tag{3}
$$
按 $\mathcal W$ 的原边缘乘以 $\mu(F\mid\mathcal W)$ 对此耦合积分，记积分为 $\int_* $。给定 $\mathcal W$ 后 $U_{\mathbf1}$ 均值为零，故
$$
        \int_*|\Delta B_{\mathbf1}^U|
         =|\mu(F U_{\mathbf1})|
         =h^{-1}|\mu(\mathcal R F)|\le \frac{\mu P}{hu}.            \tag{4}
$$
$\mathcal R$ 在 $T,U$ 平面整体转动，$\mathcal R T_i=-U_i$。绝对值在零点的导数按光滑逼近或绝对连续处理。

原律下 $U_f$ 的实部及虚部均有方差尺度 $C V/h$ 的高斯尾。的确，可先用给定 $U$ 轴外记录的无场符号展开，将实权的偶矩以上界一的全一权代替，再整体转动。条件 Jensen 把尾界传给 $B_f^U$。对 $\int_* $ 的任一份边缘，这样的尾上界仍成立，因相对原律的未归一密度分别为 $\mu(F\mid\mathcal W)$ 及 $F$，两者都至多一。所以计算 $|\Delta |B_f^U|^2|$ 时可将两份均值截在 $C_D\sqrt{(V/h)\log(2V)}$，错误至多 $C_D V^{-D}$。合用 (3)–(4) 得
$$
 \left|\mu\operatorname{Cov}(F,|U_f|^2\mid\mathcal W)\right|
     \le C_D\left(\sqrt{(V/h)\log(2V)}
                   +\frac{\log(2V)}{hs}\right)\frac{\mu P}{hu}
                   + C_D V^{-D}.
$$
剩余的条件均值项按[平面外信息的矩 (1)](../doubling/cone.md#真实测试和虚测试)及 Hölder 控制。这就给出 (1)。

## 其它空轴

若 $Z\perp X,Y$，只给定 $Y,Z$ 平面之外的记录。$F$ 已知，条件场沿 $Y$、大小 $hc$。同一[锥内矩估计](../doubling/cone.md#真实测试和虚测试)以 $hc$ 代 $h$ 仍成立。条件角图只用 $hc$，原图上的 $h s X$ 是垂直的实场，取 $Y$ 为锥时间轴时不占宽度。原图真实指数矩则用场大小 $h$ 的整体转动。若 $hcV<1$ 直接用 $|Z_f|\le V$。故条件二阶矩的中心化 $p$ 范数至多 $C_p V/(h\sqrt{hV})$，由 Hölder 即得所述界。
