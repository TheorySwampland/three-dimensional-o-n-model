# 四副本的定向计数

问题是在一般有限图上对 XY 的四点亏损作定量下界。本页给出一个精确的有限和改写。它把标记、四阶量、二次代价放在同一个 Walsh 空间中。下文的恒等式无条件成立，最后的比较仍是待证不等式。

## 约定

设 $z_x=e^{i\theta_x}$，$X_x=\sqrt{2}\cos\theta_x$。以下把顶点同时写作形式单位向量，外腿 $a,b,c,d$ 是带标签的，可同址。记

$$
F(q)=\langle e^{i q\cdot\theta}\rangle,\qquad
G_{ij}=F(i-j)=\langle X_i X_j\rangle,\qquad
K=-\kappa_4(X_a,X_b,X_c,X_d).
$$

三个配对按 $ab|cd,ac|bd,ad|bc$ 排列。对应的两点乘积为 $P_i$，定义

$$
q_1=a+b-c-d,\quad q_2=a-b+c-d,\quad q_3=a-b-c+d,
\qquad p_x=a+b+c+d-4x.
$$

因只有中性项留下，$K=\sum_i P_i-\frac12\sum_i F(q_i)$。设 $w_x\ge0$ 为任意标记权。

## 计数引理

用每条无向边的重数向量 $m$ 描述总多重图 $M$，重边有区别，固定各边参考方向，$B$ 为有向关联矩阵，每列是边首减边尾。记 $L=\sum_e m_e$，$\Omega_M=\{\pm1\}^L$，对 Walsh 特征 $\chi$ 取

$$
v_q(\chi)=\sum_{\epsilon\in\Omega_M}1_{B\epsilon=q}\chi(\epsilon),
\qquad v_i=v_{q_i},\qquad h=\sum_x w_x v_{p_x}.
$$

在下文写 $[Y]$ 表示对 $M,\chi$ 的正权求和

$$
[Y]= Z^{-4}\sum_{m\ge0}\left(\prod_e\frac{(J_e/2)^{m_e}}{m_e!}\right)
  2^{-L}\sum_{\chi}Y(M,\chi).
$$

这里 $Z$ 用归一化 Haar 单点测度，$J_e$ 是 Gibbs 指数中点积的系数。令

$$
H=\begin{pmatrix}
1&1&1&1\\
1&1&-1&-1\\
1&-1&1&-1\\
1&-1&-1&1
\end{pmatrix}.
$$

对任意四个整数源 $r_j$，有

$$
\prod_{j=0}^3 F(r_j)=\left[\prod_{j=0}^3 v_{(Hr)_j}\right].                  \tag{1}
$$

**证明。** 四个独立副本边因子相乘后再按总次数展开。每条带标号的边选一个副本及一个定向，得到 $\pm e_j$ 八个向量之一。按 $B$ 求各点净流量为 $r$，即给出上式左边（源整体反号无碍）。左乘 $H$ 把这八个向量双射至逐边四符号乘积为 $+1$ 的向量。由于 $H^2=4I$，变换后源为 $Hr$ 与原约束等价。逐边乘积条件的指示函数为 $2^{-L}\sum_\chi\prod_j\chi(\epsilon_j)$，代入即得。所有定次项绝对值至多指数增长，阶乘保证无条件收敛。

特别地，写

$$
\mathcal D=2\sum_{i<j}v_i^2v_j^2-\sum_i v_i^4,\qquad
\mathcal B=h^2\sum_i v_i^2 .
$$

将四个变换后的源依次取成 $(p_x,q_1,q_2,q_3)$、$(q_i,q_i,q_j,q_j)$、$(q_i,q_i,q_i,q_i)$ 及 $(p_x,p_y,q_i,q_i)$ 后，由 (1) 得

$$
\begin{aligned}
[h v_1v_2v_3]&=\sum_x w_x G_{ax}G_{bx}G_{cx}G_{dx},\\
[\mathcal D]&=2K,\\
[\mathcal B]&=\sum_{x,y}w_xw_y G_{xy}^2
 \sum_{ij|kl}F(i+j-x-y)F(k+l-x-y).
\end{aligned}                                                        \tag{2}
$$

其中 $i,j,k,l$ 在末式取外腿标签。用下面的二副本界，末式至多

$$
\sum_{x,y}w_xw_y G_{xy}^2\sum_{ij|kl}
(G_{ix}G_{jy}+G_{iy}G_{jx})(G_{kx}G_{ly}+G_{ky}G_{lx}).                  \tag{3}
$$

这正是 [Ising I 的有限图二访型](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/FourPoint/Finite.lean)，自旋改成方差为一的同一分量。该文件中 Ising 的 $J=-\kappa_4/2$，注意系数。

## 二副本界

固定一张图 $M$，记 $n_i=v_i(1)$ 为无符号定向数。两副本的变换矩阵 $\bigl(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\bigr)$ 把一条有向双色边双射至任意二符号。于是 $Z^2 F(q_i)$ 在 $M$ 的系数为 $n_i^2$，$Z^2 P_i$ 的系数为 $n_j n_k$，$\{i,j,k\}=\{1,2,3\}$，系数基底为 $\prod_e(J_e/2)^{m_e}/m_e!$。

加上四条有标签的外腿，逐点把入边与出边任意双射。给定定向时双射数为 $\prod_x (d_x/2)!$，$d_x$ 含外腿，否则若度为奇数三种定向数均为零。忘掉定向后得到局部配对和一组闭圈与两条外腿链。每个闭圈可独立定向，外腿链两端须异号且方向唯一。令 $W_i$ 是诱导外腿配对 $i$ 的局部配对总数，逐圈乘 $2$，再除以上述阶乘积。则 $n_i=W_j+W_k$。因此

$$
 P_j+P_k-F(q_i)\ge0
$$

甚至在同一 $M$ 的未归一化分子中成立，系数为 $n_i(n_j+n_k-n_i)=2n_i W_i$。这给出 (3)，也说明 $\mathbb E_\chi\mathcal D\ge0$ 对每个 $M$ 成立，因为只需再乘两个无源配分函数。

## 需要的比较

由 (2)，若对每张图能证

$$
 \left(\mathbb E_\chi h v_1v_2v_3\right)^2
 \le C\,\mathbb E_\chi \mathcal D\ \mathbb E_\chi \mathcal B,           \tag{4}
$$

对 $M$ 用一次 Cauchy–Schwarz 即得 XY 四点单泡下界。甚至只需在 $[\cdot]$ 下证明。一个更强的充分条件为

$$
\mathbb E_\chi \min_{i<j}v_i^2v_j^2\le C\,\mathbb E_\chi\mathcal D .    \tag{5}
$$

因为可瞬时把绝对值最大的 $v_i$ 与 $h$ 配成一组，余下两个留下最小乘积。切勿逐频率用 $\mathcal D$ 作正权。例取边 $ab,ac,ac,cd$，特征只读两条 $ac$ 边中的第一条，$|v|$ 为 $1,0,0$ 的排列，$\mathcal D=-1$。此处有符号的消去与二副本无符号三角不等式是不同问题。

另一个保留正性的表述是 $v_i^2$ 的逆 Walsh 变换。以 $T$ 表示翻转的边集，则

$$
\mathbb E_\chi v_i^2\chi(T)
=\#\{\epsilon:B\epsilon=B(\epsilon\,1_{T^c}-\epsilon\,1_T)=q_i\}
=n_0(T)n_i(M\setminus T),
$$

其中 $n_0$ 表示散度为零的定向数。因此三个逆变换逐点非负且满足三角不等式。这个结构能否给出 (4) 是当前要解决的步骤。
