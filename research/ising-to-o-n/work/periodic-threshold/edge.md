# 用一列参考边估计自旋，代价为观测强度的负三次方

## 结论

取三维最近邻格子或边长 $L\ge4$ 的周期格，单点自旋在 $S^{N-1}$ 上，$1\le N<\infty$。每条格边沿正坐标方向记一次。允许自旋的联合律 $\mu$ 任意，只要求存在 $\rho>0$，给定其余全部自旋后每点条件律均支配球面均匀概率的 $\rho$ 倍。$N=1$ 时取公平符号。记 $x=\nabla s$，$t>0$。观察
$$
                     Y=t x+\sqrt t\,\xi ,
$$
其中 $\xi$ 是与 $s$ 独立的标准实高斯向量。则对全部确定性、有限支撑的向量值实系数 $f$，
$$
 \boxed{\quad
       \mathbb E\operatorname{Var}(\langle f,s\rangle\mid Y)
               \le C (1+t^{-3})\|f\|_2^2 .
 \quad}                                                             \tag{1}
$$
常数只依赖 $N,\rho$。这改进了[单点五次多项式](recovery.md#梯度高斯记录与后验磁化率)给出的 $t^{-5}$。该单点读数另有固定微观支撑的用途。

证明实际给出一族依赖 $t$ 的实多项式 $P_i$。对有限周期格，$P_f=\sum_i f_i\cdot P_i$ 满足
$$
 \boxed{\begin{aligned}
 \mathbb E_\mu|P_f(x)-\langle f,s\rangle|^2
                      &\le C V e^{-c (t\wedge1)^2 V}\|f\|_2^2,\\
 \mathbb E_{\mu,\zeta}|P_f(x+\zeta/\sqrt t)-P_f(x)|^2
                      &\le C (1+t^{-3})\|f\|_2^2,
 \end{aligned}}                                                     \tag{2}
$$
$V=L^3$，$\zeta$ 是独立的圆对称复高斯，每实、虚部的方差均为一。复变量只作全纯代入，内积用双线性延拓。第二行同样允许 $\mathbb E|\zeta_e^a|^2\le2$ 的相互独立圆对称复高斯。该行也是[双副本的梯度核](replica.md)所需的估计。

## 一　疏开的边及不穿过它们的电流

固定一个根 $i$。依次选定向边 $e_m=(a_m,b_m)$，两两无共同端点，避开 $i$。第 $m$ 条和其以前的边均在根的半径 $C m^{1/3}$ 内。对每个 $m$ 选实标量边函数 $g_m$ 满足
$$
 \nabla^*g_m=(\delta_{a_m}+\delta_{b_m})/2-\delta_i,\qquad
 \|g_m\|_2\le C,\qquad g_m(e_r)=0\ \text{对所有 }r .
$$
支撑也包含在半径 $C m^{1/3}$ 的立方体内。在周期格只需取到某个 $M\ge c V$，先取 $L$ 充分大。

具体地，取相对根各坐标模四为二的点作起点，沿第一方向走一步，按最大范数半径排列。先忽略禁用边，在边长 $l\asymp m^{1/3}$ 且包含根和两个端点的自由立方体内解上述散度方程。单位点源到另一点的电流二范数平方有常数上界。的确在方盒图 Laplace 算子的常数正交补上取逆，所需平方即两点差与逆算子的配对。每轴的自由路径取离散余弦正交基，三轴乘积基的上确界为 $O(l^{-3/2})$，非零特征值为
$4\sum_{a=1}^3\sin^2(\pi k_a/(2l))\ge c|k|^2/l^2$，$0\le k_a<l$。故该配对至多
$$
              C l^{-1}\sum_{0<|k|\le 2l}|k|^{-2}\le C .
$$
两条单位电流取平均得到所需端点。对每条禁用边把电流沿第二方向的一个方格绕行三步。没有经过其它禁用边，各边承担的绕行次数有统一上界，二范数至多增大固定倍。取周期格的前 $M=\lfloor c_0 V\rfloor$ 条，$c_0$ 充分小，所有这些构造均在无重叠片内完成。不同根使用各自平移的安排。

## 二　逐边的真实恒等式

对根 $i$ 省略该下标，记
$$
       d_m=x_{e_m},\quad h_m=\sum_e g_m(e)x_e
           =u_m-s_i,\quad u_m=(s_{a_m}+s_{b_m})/2 .
$$
单位长度给 $d_m^{\mathsf T}u_m=0$。对任意边阵列 $z$ 定义
$$
 \begin{aligned}
 A_m(z)&=z_{e_m}z_{e_m}^{\mathsf T},\qquad
 C_m(z)=I-\epsilon A_m(z),\\
 U_0(z)&=I,\qquad U_m(z)=C_1(z)\cdots C_m(z),\\
 P_i^{(M)}(z)&=-\epsilon\sum_{m=1}^M
                    U_{m-1}(z) A_m(z)\sum_e g_m(e)z_e .
 \end{aligned}                                                       \tag{3}
$$
乘积次序如所写。取 $\epsilon=c_1(t\wedge1)^2$，$c_1$ 只依赖 $N,\rho$，充分小。对真实梯度有
$$
              P_i^{(M)}(x)=(I-U_M(x))s_i                            \tag{4}
$$
因为 $A_m(x)u_m=0$ 且 $\epsilon U_{m-1}A_m=U_{m-1}-U_m$。

## 三　带复高斯噪声的收缩

令 $z=x+\zeta/\sqrt t$。给定全部自旋，有
$$
 \mathbb E_\zeta A_m(z)=A_m(x),\qquad
 \mathbb E_\zeta\|A_m(z)\|_{\rm op}^2\le C_N(1+t^{-2}).
$$
前式用复高斯的纯二次矩为零。再把 $s_{a_m}$ 条件于其余自旋积分，对任意实单位向量 $v$，
$$
 \mathbb E[(v\cdot(s_{b_m}-s_{a_m}))^2\mid s_{\ne a_m}]
                 \ge \rho/N .
$$
因而在给定除 $s_{a_m},\zeta_{e_m}$ 以外的自旋及噪声后，
$$
 \mathbb E[C_m(z) C_m(z)^*\mid\text{其余}]
 \preceq I-2\epsilon(\rho/N)I+C_N\epsilon^2(1+t^{-2})I
 \preceq (1-c_2\epsilon) I .
$$
$*$ 为共轭转置。以前的 $U_{m-1}$ 不用该点和该边噪声。按最后一个因子逐次积分得到
$$
    \mathbb E\|U_m(z)\|_{\rm F}^2\le N e^{-c_2\epsilon m}.             \tag{5}
$$
同一式也适用于 $z=x$。这一步不要求参考边的真实自旋独立。

## 四　总噪声只付一次 $t^{-1}$

写 $w_m=\sum_e g_m(e)\zeta_e$。这些向量可以彼此相关，但与所有参考边噪声独立，每个二阶矩至多 $C_N$。由 (3) 的望远镜，
$$
 P_i^{(M)}(z)-s_i
   =-U_M(z)s_i-\epsilon\sum_{m\le M}U_{m-1}(z) A_m(z) u_m
     -\frac{\epsilon}{\sqrt t}\sum_{m\le M}U_{m-1}(z) A_m(z) w_m .     \tag{6}
$$
记 $A_m(z)=A_m(x)+E_m$。第二项中 $A_m(x)u_m=0$。对第二、三项里含 $E_m$ 的部分，给定真实自旋及全部非参考边噪声，剩余参考边噪声依次独立，$E_m$ 条件均值为零。因而求和项按 $m$ 两两正交。对任一 $0\le k<M$，有
$$
 \begin{aligned}
 &\mathbb E\left|\epsilon\sum_{k<m\le M}U_{m-1}(z)E_m u_m\right|^2+
 \mathbb E\left|\epsilon\sum_{k<m\le M}U_{m-1}(z)E_m w_m\right|^2\\
 &\hspace{12mm}\le C\epsilon^2(1+t^{-2})
                    \sum_{m>k}e^{-c_2\epsilon(m-1)}
               \le C e^{-c_2\epsilon k}.
 \end{aligned}
$$
用到了 $w_m$ 与真实自旋和参考边噪声的独立性。第三项中余下的部分按二阶范数直接求和，
$$
 \left\|\epsilon\sum_{k<m\le M}U_{m-1}(z) A_m(x) w_m\right\|_{L^2}
 \le C\epsilon\sum_{m>k} e^{-c_2\epsilon(m-1)/2}
 \le C e^{-c_2\epsilon k/2}.
$$
结合 (5)–(6) 得
$$
 \begin{aligned}
 \|P_i^{(M)}(z)-s_i\|_{L^2}&\le C(1+t^{-1/2}),\\
 \|P_i^{(M)}(z)-P_i^{(k)}(z)\|_{L^2}
                &\le C(1+t^{-1/2})e^{-c\epsilon k}.
 \end{aligned}                                                       \tag{7}
$$
这两个式子同样允许没有复噪声。无穷格上可送 $M\to\infty$，在真实梯度上由 (4)–(5) 得到 $s_i$ 本身。

## 五　空间求和与真实记录

取 $P_i=P_i^{(M)}$，无穷格取二阶极限。对
$E_i=P_i(x+\zeta/\sqrt t)-P_i(x)$，给定自旋后均值为零，因为对全纯多项式作圆对称高斯平均等于取中心值。对两个根 $i,j$ 距离 $r$，令 $k=\min(M,\lfloor c_3 r^3\rfloor)$。取 $c_3$ 充分小，两个根各自截到 $k$ 后的误差所读噪声不交，故条件协方差为零。用 (7) 控制截断差及另一因子，得到
$$
       \|\mathbb E E_i E_j^*\|_{\rm op}
              \le C(1+t^{-1})e^{-c\epsilon r^3}.
$$
$k=M$ 时直接用不交性。对空间求和，行和至多 $C(1+t^{-1})/\epsilon$，因为每个半径的球面有 $O((1+r)^2)$ 个点。用 $2|f_i||f_j|\le |f_i|^2+|f_j|^2$ 即得 (2) 的第二行。第一行由 (4)–(5) 和 Cauchy–Schwarz 给出。数量 $V e^{-c (t\wedge1)^2 V}$ 至多 $C(1+t^{-2})$，故两项总共只需 $C(1+t^{-3})$。有限多个小盒可取 $P_i=0$ 并放大常数，(2) 仍成立。

最后取 $\zeta=\xi+\mathrm i\xi'$，其中 $\xi'$ 是独立标准实高斯，对第二份噪声取条件平均，
$$
         \widehat s_i(Y)=\mathbb E_{\xi'}P_i(Y/t+\mathrm i\xi'/\sqrt t).
$$
有界二阶矩及条件 Jensen 给
$$
        \mathbb E|\langle f,\widehat s(Y)-s\rangle|^2
                            \le C(1+t^{-3})\|f\|_2^2.
$$
条件期望的二阶最优性即给 (1)。在无穷格上即使只考虑给定原自旋后由噪声引入的误差，其平均空间协方差也有上述指数尾。有限盒里的真实截断项则单独按 (2) 第一行估计。
