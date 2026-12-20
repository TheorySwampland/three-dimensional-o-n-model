# 任意叶权的有符号星图上界

取 $\alpha\ge1$ 实数、任意有限非空指标集，令
$$
     A=\mathbf1\mathbf1^\top+\alpha^{-1}\operatorname{diag}(a_i),
          \qquad a_i>0,\qquad U=\mathbf1 .
$$
沿用[有符号核](radial-sign.md)的定义，$Q=Q_A(U)$。则
$$
                         \boxed{\quad Q\succ0.\quad}                  \tag{1}
$$
没有对测试向量的符号或支撑作限制。这里仍固定了 $U$ 方向。证明不要求[逐边比较](gamma-star.md)的 $\alpha\ge3$。关键是将带符号的边权合成一个积分，在积分后控制符号。参数 $a_i=0$ 的半正定版本由连续性成立。

## 径向变换

取[星形协方差的径向律](radial-star.md#径向随机变量)
$$
        \mu(dz)\propto z^{\alpha-1}e^{-z}\prod_i(z+a_i)\,dz,\quad z>0,
          \qquad m=\mu(z),\qquad B=\operatorname{Var}_\mu(z)/m^2.
$$
写
$$
  R(t)=\mu\left(\frac{z}{z+mt}\right),\quad
          g(t)=\frac1{R(t)}-1-t,\qquad L=\frac1\alpha-B .
$$
由[共同方向的加强界](radial-star.md#同时平移全部叶点)及[公共方向公式](gamma-star.md#消去公共方向)，$L>0$。下文使用一个正测度 $\rho$，满足
$$
       g(t)=\int_{(0,\infty)}\frac{t}{x+t}\,d\rho(x),\qquad
                   \int d\rho=B.                                    \tag{2}
$$

这只用到了 $W=z/m>0$、均值一及方差 $B$。先设 $W$ 取有限多个不同的正值。作为 $t$ 的有理函数，$\mathbb E[W/(W+t)]$ 有彼此不同的负实单极，每两个相邻极之间恰有一个单零点，且在各段上的导数为负。故 $1/R(t)$ 在每个极 $-x$ 的留数为负。再用 $g(0)=0$ 和 $\lim_{t\to\infty}g(t)=\mathbb E W^2-1$ 就得到 (2) 的有限和。一般 $W$ 取有限分割下的条件期望，在 $L^2$ 逼近。相应测度在 $[0,\infty]$ 上有弱收敛子列，任意 $t>0$ 的核连续，极限保持表示且总质量为 $B$。让 $t\downarrow0$ 排除原点质量，令 $t\to\infty$ 排除无穷远质量。这里无穷远极限也直接由 $tR(t)=1-\mathbb E[W^2/(t+W)]$ 得到。

## 公共方向消元

记 $t_i=a_i/m$，$R_i=R(t_i)$，并取
$$
   r_i(x)=\frac{x}{x+t_i},\quad
   k_i=\int r_i\,d\rho=B-g(t_i),\qquad w_i(x)=R_i r_i(x),\qquad
                           C_i=\int w_i\,d\rho .
$$
令 $q_i=(Q\mathbf1)_i$，$q=\sum_i q_i$。由[公共方向公式 (3)](gamma-star.md#消去公共方向)，
$$
       q_i=m R_i(L+k_i),\qquad q=m^2 L,\qquad \sum_i C_i=\alpha L .     \tag{3}
$$
末式用到 $\sum_i R_i=m-\alpha$。

对 $i\ne j$，有
$$
   \boxed{\quad \frac{q_i q_j}{q}-Q_{ij}
         =\frac{C_i C_j}{L}+
                  \int \left(1-\frac1x\right) w_i(x) w_j(x)\,d\rho(x).
       \quad}                                                        \tag{4}
$$
事实上 $\operatorname{Cov}_\mu(z,z/((z+a_i)(z+a_j)))$ 等于
$((1+t_j)R_j-(1+t_i)R_i)/(t_j-t_i)$。由[星图公式 (3)](radial-star.md#径向随机变量)，
$$
 \begin{aligned}
 \frac{Q_{ij}}{R_iR_j}
  &=\frac1\alpha+
       \frac{(1+t_i)g(t_j)-(1+t_j)g(t_i)}{t_j-t_i}\\
  &= L+k_i+k_j+\int(1/x-1)r_i r_j\,d\rho .
 \end{aligned}
$$
相减即得 (4)。若 $t_i=t_j$，差商用导数，第二行的核在该极限一致有界。式 (4) 不要求右侧逐项非负。

## 边权合并

对实向量 $v$ 和正权 $b$ 记
$$
       \mathcal V(b)=\min_{h\in\mathbb R}\sum_i b_i(v_i-h)^2 .
$$
它逐坐标递增，并有
$\mathcal V(C)\ge\int\mathcal V(w(x))\,d\rho(x)$，因为左侧只允许取一个常数。利用 (4) 和消元后行和为零，得到
$$
\begin{aligned}
 v^\top Q v-\frac{(\sum_i q_i v_i)^2}{q}
 &=\sum_{i<j}\left(\frac{q_i q_j}{q}-Q_{ij}\right)(v_i-v_j)^2\\
 &=\alpha\mathcal V(C)
   +\int (1-1/x)\left(\sum_i w_i(x)\right)\mathcal V(w(x))\,d\rho(x)\\
 &\ge \int H(x)\mathcal V(w(x))\,d\rho(x),
\end{aligned}
$$
其中
$$
           H(x)=\alpha+\sum_i R_i\frac{x-1}{x+t_i}.
$$

$H$ 与 $\mathcal V(w(x))$ 都是 $x$ 的有界不减函数，后者在 $v$ 非常数时严格正。因此只需证明 $\int H\,d\rho>0$。由 (2)、(3)，
$$
 \begin{aligned}
 \int H\,d\rho
   &=\alpha B+\sum_i R_i k_i-\sum_i \frac{R_i g(t_i)}{t_i}\\
   &=1-\sum_i\left[\frac{1-R_i}{t_i}-R_i\right]\\
   &=1-m\,\mu\left(\sum_i\frac1{z+a_i}\right)+m-\alpha .
 \end{aligned}
$$
对 $\mu$ 的密度求导并在正半轴积分。若 $\alpha>1$，上式等于
$(\alpha-1)(m\,\mu(1/z)-1)>0$，最后由严格 Cauchy–Schwarz 得到。若 $\alpha=1$，上式等于 $m$ 乘以原点右密度，仍严格正。现在对 $\rho/B$ 用单变量正关联，消元后二次型在所有非常数 $v$ 上严格正。常数方向由 $q>0$ 处理，得到 (1)。

## 方向的范围

若标记行上的协方差为 $A_0=uu^\top+\operatorname{diag}(b_i)$，$u_i,b_i>0$，取正方向 $U=u$，则正对角合同后正是此页。按[有符号恒等式 (4)](radial-sign.md#积和式的逆导数)，在整数 $N=2\alpha\ge2$ 的标记高斯场中，这给出沿共同高斯因子的有符号径向锐上界。对任意支撑于叶点的独立方向 $U$，或者两个以上独立公共因子，此处的一维积分还未给出相同结论。
