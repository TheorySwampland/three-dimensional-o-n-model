# 平板剩余力等于两条开迹在端层的碰撞积分

固定最近邻三维 XY 模型的 $\beta>0$。采用[平板](../large-charge/slab.md)的自由横截面 $B_R$、面积 $M$、传递核 $K$、首特征值 $\lambda_0$ 和正单位首向量 $\psi_0$。写
$$
 D_n=\log\frac{K^n(\mathbf0,\mathbf0)}{\lambda_0^n\psi_0(\mathbf0)^2},
 \qquad t_n=-\left.\partial_\varphi^2\log K^n(\mathbf0,\boldsymbol\varphi)\right|_{\varphi=0},
 \qquad \Pi_n=\lim_R\frac{D_n-D_{n+1}}M,\qquad s_n=\lim_R\frac{t_n}M.
$$
以下保留有限截面，最后再取极限。所得碰撞判据仍缺一个定量分散估计。

## 有限场逼近全固定的相对误差

先在任意有限图上取两组不交的点 $L,H$。在 $L$ 各施加相同纵场 $u>0$，在 $H$ 施加任意非负纵场 $h_k$，无其他外场。写 $G_{ik}=\langle Y_iY_k\rangle$，$m_i=\langle X_i\rangle$，$X_i=\cos\theta_i$，$Y_i=\sin\theta_i$。两端相对角的曲率为 $T(u)=u\sum_{i\in L,k\in H}h_k G_{ik}$。令 $D=\max_{i\in L}\sum_{e\ni i}J_e$。则
$$
 \boxed{\quad T(u)\le T(\infty)\le(1+2/u)e^{2D/u} T(u).\quad}          \tag{1}
$$
常数与两组的大小和间距无关。左边由[相位 Rayleigh 单调性](../lee/phase/rayleigh.md)给出。

令 $I_j$ 为第一类修正 Bessel 函数。若 $G_{ik}>0$，有
$$
 \frac{\langle X_iY_iY_k\rangle}{G_{ik}}\le
 \frac{I_2(u+D)}{I_1(u+D)},\qquad m_i\ge\frac{I_1(u)}{I_0(u)}.        \tag{2}
$$
第二式由 Ginibre 去掉内边。第一式先固定点 $i$ 以外各点的 $X$。余下的 $Y$ 符号在删去 $i$ 后是零场铁磁 Ising。置
$P=\sum_{j\sim i}J_{ij}X_j$，$Q=\sum_{j\sim i}J_{ij}Y_j$。展开 $e^{Y_i Q}$，在有 $Y_iY_k$ 插入时，只剩 $Q^{2r+1}$ 项。其余点上的 $Y_kQ^{2r+1}$ 积分非负，因 Ising 每个符号单项式均值非负。故只需对各 $r\ge0$ 比较单点积分。权为 $Y_i^{2r+2} e^{a X_i}$ 时 $X_i$ 的均值随 $a$ 递增，故可把 $a=u+P$ 换成 $u+D$。在这正参数上，给定 $|X_i|$ 后其均值为 $|X_i|\tanh(a|X_i|)$，随 $|X_i|$ 递增，乘上 $(1-X_i^2)^r$ 只会减小总均值。取 $r=0$ 后该均值等于 $I_2(a)/I_1(a)$，因为 $\int Y_i^2 e^{aX_i}=I_1(a)/a$。这证明 (2)。若两点不连通则相应项为零。

对 $G_{ik}$ 随 $u$ 的导数，按[正交 Ginibre 比较](../lee/response.md)舍去 $L\setminus\{i\}$ 的非正项，留下 $\langle X_iY_iY_k\rangle-m_i G_{ik}$。结合 (2)，当 $T>0$ 时
$$
 \partial_u\log T\le\frac1u+\frac{I_2(u+D)}{I_1(u+D)}
                             -\frac{I_1(u)}{I_0(u)}.
$$
从 $u$ 积到 $w\ge u$，用 $I_0(w+D)\le e^D I_0(w)$ 得
$$
 \frac{T(w)}{T(u)}
 \le \frac{w I_1(w+D)}{(w+D) I_0(w)}
       \frac{I_0(u)}{u}\frac{u+D}{I_1(u+D)}
 \le e^D\frac{I_0(u)}{u}\frac{u+D}{I_1(u+D)} .
$$
而 $\partial_a\log(I_1(a)/a)=I_2(a)/I_1(a)=I_0(a)/I_1(a)-2/a\ge1-2/a$。在 $[u,u+D]$ 积分后，最后一项至多 $e^{2D/u}I_0(u)/I_1(u)\le e^{2D/u}(1+2/u)$。这证明 (1)，也允许先把右端场送至无穷。若 $T(u)=0$，则正边没有连接两组正场的路径，(1) 仍成立。

## 移动一层

记 $U(x)=\beta\sum_{i\sim j\in B_R}\cos(x_i-x_j)$ 为层内指数，取
$$
 f_u(x)=e^{U(x)/2+u\sum_i\cos x_i},\qquad
 D_n(u)=\log\frac{\int f_u(x)K^n(x,\mathbf0)\,dx}
                       {\lambda_0^n\psi_0(\mathbf0)\int f_u(x)\psi_0(x)\,dx}.
$$
由 $f_\beta=e^{-U(\mathbf0)/2}K(\mathbf0,\cdot)$ 有 $D_n(\beta)=D_{n+1}$，归一化场集中给 $D_n(\infty)=D_n$。记分子、分母两个积分的左层磁化与横向二点为 $m^+,G^+$ 及 $m^\circ,G^\circ$。定义
$$
 \Delta m_i=m^+_i-m^\circ_i,\qquad B_{ij}=G^\circ_{ij}-G^+_{ij}.
$$
二者非负。确实，在从 $0$ 至 $n+r$ 的一条自由柱中，左层 $L$ 取场 $u$，在第 $n$ 层 $H$ 加场 $v$，其余无场。由[钉扎响应 (2)](harmonic.md)从 $v=0$ 积至 $\infty$ 时有相应符号。第 $n$ 层锁定后右部因子抵消，未锁定时令 $r\to\infty$ 得上述分母，用正传递核的首态投影即可。

令 $T_n(u)$ 为分子左场和固定右端的相对角曲率。分母中只有一组源，整体旋转不产生代价。两次微分相减，另对 $D_n(u)$ 积一次导数，得到
$$
 \begin{aligned}
 T_n(u)&=u\sum_i\Delta m_i+u^2\sum_{i,j}B_{ij},\
 D_n-D_{n+1}&=\int_\beta^\infty\sum_i\Delta m_i\,du .                 \tag{3}
 \end{aligned}
$$
$T_n(\beta)=t_{n+1}$，$T_n(\infty)=t_n$，由 (1)
$$
 t_n/C_\beta\le t_{n+1}\le T_n(u)\le t_n\qquad(u\ge\beta).          \tag{4}
$$
特别地 $s_n/s_{n+1}$ 有与长度无关的界。

## 标号和位置的两种碰撞

引入两个介于零与一的数
$$
 P_n(u)=\frac{u\sum_i\Delta m_i}{T_n(u)},\qquad
 Q_n(u)=\frac{u\sum_i\Delta m_i+u^2\sum_i B_{ii}}{T_n(u)} .
$$
若使用上述长度 $n+r$ 的有限柱，先对 $v$ 积分，则由[钉扎响应 (5)](harmonic.md)，这两个比例分别是**同编号**和**同点**的端点碰撞概率。具体而言，取 $k\in H$，在其上增加一条标记腿，重数记为 $l$。抽样 $(v,k,l)$ 的密度正比于 $(\sum_{i\in L}V_i(l))^2$，相对于 $dv$ 和后两个变量的计数测度。给定这些量后独立接线两次，每次的标记腿都要求通到 $L$。两次端点的同编号概率为 $P_n$ 的有限柱版本，同点概率为 $Q_n$ 的有限柱版本。最后送 $r\to\infty$，两个概率按比值收敛，不需构造无限接线。

由[钉扎响应 (1)](harmonic.md)逐点积分可知
$$
 (1+c_\beta u)P_n(u)\le Q_n(u)\le(1+2u\coth(2u))P_n(u),\qquad
 Q_n(u)=(2u+O_\beta(1))P_n(u).
$$
因此 (3)、(4) 给出
$$
 \boxed{\quad D_n-D_{n+1}
  =\int_\beta^\infty T_n(u)P_n(u)\,\frac{du}u
  \asymp_\beta t_n\int_\beta^\infty Q_n(u)\,\frac{du}{u^2}.\quad}   \tag{5}
$$
所有比较常数对 $R,n$ 一致。上式也给 $D_n-D_{n+1}\asymp_\beta\int_\beta^\infty\operatorname{Tr} B\,du$。这里 $B$ 仅在左层取迹。

定义 $q_n=\limsup_R\int_\beta^\infty Q_n(u)\,du/u^2$。由 (5) 得 $\Pi_n\asymp_\beta s_n q_n$。例如在 $\rho=0$ 的前提下，若 $x_n=n^2s_n$ 的二进严格纪录足够大时有
$$
 q_{n/16}\le\frac{C}{n\log^2 x_n},                                    \tag{6}
$$
由 $s_{n/16}\le256 s_n$ 和[纪录判据](../large-charge/record.md)即得全部平板界。现在只有平凡 $Q_n(u)\le1$ 和由 $\Pi_n\le C s_{n/2}/n$ 导出的平均界，尚未得到 (6)。左端一条迹在平移平均后分布平坦，并不能说明给定重数后的两条迹很少碰撞。
