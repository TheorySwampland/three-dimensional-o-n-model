# 分批减弱和任意位置的切割

在三维最近邻 XY 模型取 $\beta=\beta_\chi$，记 $G$ 为零场全格自由态点积，$X_b=\sum_{|x|_\infty\le b}G(x)$。横截面为 $B_R=[-4R,4R]^2\cap\mathbb Z^2$，侧壁自由，长 $L=2R+2$，两端各自全固定。记 $T=\mathcal T_R$ 为相对角在零点的对数配分负二阶导，并设 $R$ 为纪录半径，即 $\mathcal T_\ell\le T$ 对 $1\le\ell\le R$。在原参数的齐次纵场 $h>0$ 下，先取全格自由穷竭，写
$$
 K_h(x,y)=\langle\sin\theta_x\sin\theta_y\rangle_h,\quad
 M=\langle\cos\theta_0\rangle_h,\quad \chi=M/h,\quad A=hM,\quad
 \rho=\tfrac12 h^2\sum_x x_1^2 K_h(0,x),\quad \xi^2=\rho/A,\quad Q=A\xi^3.
$$

## 结论

定义
$$
 N=\max\big\{1,\ \sup_{1\le R^3 A(h)\le\max(1,T^3)} Q(h)\big\},
 \qquad H=\max\{1,T/N\},\quad b=\lceil R/H\rceil,\quad Z_b=X_b/b^2.
$$
存在只依赖临界模型的 $c,C>0$，对一切充分大的纪录半径有
$$
 \boxed{\qquad H^4\le C R Z_b,\qquad
         T\le C N R^{1/4}.\qquad}                                      \tag{1}
$$
更强地，取 $n=2\lfloor R/2\rfloor$，$a=\lfloor(L-n)/2\rfloor$，$I=[a,a+n]\times B_R$。仅在两端属于 $I$ 的边上任意指定 $0\le\Delta_e\le\beta_\chi$。则
$$
 \boxed{\qquad
 \sum_{e\subset I}\Delta_e\le c R H^4/Z_b
 \quad\Longrightarrow\quad \mathcal T_R(\beta_\chi-\Delta)\ge T/2 .
 \qquad}                                                              \tag{2}
$$
这里甚至保留了**原长柱**的两端曲率。没有逐边小量假设，没有空间均匀性要求。由 (2) 得 (1) 只需把中段两相邻层间的全部时间边删掉。这个操作使两端独立，曲率严格等于零，总减量仅为 $\beta_\chi(8R+1)^2$。再用临界红外上界 $Z_b\le C$。

对每层的横边和通往下一层的时间边取减量，沿时间重复形成 $J$。在原截面和该耦合的层间传递核下，记 $E_q(J)$ 为零荷范数和荷 $q$ 范数之比的对数。于是
$$
 \boxed{\qquad
 \sum_{e\ {\rm 每步}}\Delta_e\le c' H^4/Z_b
 \quad\Longrightarrow\quad
 R E_q(J)\le C q\quad(1\le q\le\lfloor T\rfloor).
 \qquad}                                                              \tag{3}
$$
若 $Q$ 在零附近有界，(3) 特别允许每步删去任意位置的 $c''T^4$ 条边，常数可依赖该上界。[单端估计](budget.md)在同一附加条件下只给 $c T^{7/3}\log^{1/3}(2+T)$ 的总量。式 (1) 在相同条件下将[原有上界](volume.md)的 $R^{3/11}\log^{1/11}(2R)$ 改为 $R^{1/4}$。以下证明 (2)，再说明对原谱的下界。

## 一个阶段只要求消去半数减量

删去固定面的常数项，写 $u,v$ 为第一层和末内层上的原端场，均为 $\beta_\chi$。在现有普通边 $J$ 下，$K_{f,J}$ 表示总场为 $f$ 的横向核，写
$$
 t(J)=u^\mathsf T K_{u+v,J}v,\qquad
 F(J,w)=u^\mathsf T K_{u+v+w,J}v,\qquad
 U=K_{u+v+w,J}u,\quad V=K_{u+v+w,J}v .
$$
以下 $J$ 允许已经部分减弱。给定 $h>0$，记 $m=hR^3$，$\eta=C_0/[1+\log_+^2(T/(R\rho(h)))]$。对所有支撑在 $I$ 内且总量至多 $m$ 的 $w\ge0$ 有
$$
 0\le t(J)-F(J,w)\le \eta T,\qquad
 w^\mathsf T(U+V)\le\eta T.                                            \tag{4}
$$
事实上去掉 $w$ 使横向核增加。把新增场接到 $v$，由相位单调性 $t(J)\le F(J,w)+w^\mathsf T U$。再对两项分别去掉另一端放大核，用[任意集中场 (1)](budget.md)即可。常数 $C_0$ 与 $h,J$ 无关。

本阶段开始时，记各边尚未实现的减量为 $d_e$，$S=\sum_e d_e>0$。固定
$$
 w_i=\frac{m}{2S}\sum_{e\ni i} d_e .
$$
在此阶段的任何中间状态，令 $C_e=U_i+V_i+U_j+V_j$ 对 $e=ij$。由 (4)，
$$
 \sum_e d_e C_e\le 2 S\eta T/m .
$$
因此按阶段初的 $d_e$ 计重，满足 $C_e>8\eta T/m$ 的边总权至多 $S/4$。只要已经完成的总减量小于 $S/2$，就仍有正剩余量的边满足 $C_e\le8\eta T/m$。只减弱这类边。在每次小步中允许 $C_e$ 升到 $16\eta T/m$。由[双端导数 (2)](derivative.md)，
$$
 \partial_{J_e} F(J,w)\le U_iV_j+U_jV_i\le (16\eta T/m)^2 .
$$
这给的是减弱时的损失上界，毋须导数为正。严格地，对固定有限图和固定 $w$，所有 $C_e$ 在耦合闭盒上一致连续。取共同正步长使单步变化不超过 $8\eta T/m$，每步取该步长、该边剩余量、距阶段目标的差额三者中的最小值。有限步即到 $S/2$，因为未走满步长时必有一条边耗尽或该阶段结束。

按 (4) 只在阶段开始时支付一次加场误差，在末尾去掉场。于是
$$
 t(J_{\rm 初})-t(J_{\rm 末})
 \le \eta T+C S(\eta T/m)^2 .                                         \tag{5}
$$
关键在于没有对 $U,V$ 的乘积直接使用一阶平均。先选边再用乘积上界，且每个阶段都允许剩余减量集中在全新的位置。

## 只使用有限正场区间

用以下临界输入。由[零剩余刚度](../continuity/onset.md)与[主文 (7)](proof.md)，$T/R\to0$。由[滑动红外比较](../infrared/scale.md)，$X_s/s^2\le C X_b/b^2$ 对 $s\ge b$ 成立。由[全体积一臂界](../os/vector/twist.md)及纪录性，半径 $\lfloor R/8\rfloor$ 盒外固定的中心磁化 $W$ 满足
$$
 W^2\le C T X_R/R^3\le C T Z_b/R .                                    \tag{6}
$$
结合[单端导数 (4)](mark.md)，任一时刻把剩余量 $S$ 全部做完，损失至多 $2 W^2 S$。因此当 $H$ 有固定上界时 (2) 已成立。

取固定小数 $\alpha\in(0,1)$，先假设 $H$ 高于仅依赖 $\alpha$ 的大常数。依次取 $j=0,1,\ldots$，只在右边至少为一时选择 $h_j$ 满足
$$
 R^3 A(h_j)=\alpha^3 T H^2\,2^{-j/4}.
$$
正场磁化连续递增，$A$ 从零增至无穷。所选诸场均在定义 $N$ 的场窗内，因 $T=o(R)$ 一致趋零。设 $b_j=\alpha^{-1}(R/H)2^{j/12}$，有
$$
 A(h_j)b_j^3=N,\qquad \xi(h_j)\le b_j,\qquad
 R\rho(h_j)\le\alpha T\,2^{-j/12}.
$$
于是
$$
 \eta_j\le\frac{C_0}{1+[\log(1/\alpha)+j(\log2)/12]^2}.
$$
固定 $\alpha$ 足够小，保证 $\sum_{j\ge0}\eta_j\le1/8$。

由 $\sum_x |x|_2^2 K_{h_j}(0,x)=6\chi(h_j)\xi(h_j)^2$，横向行和至少一半在半径 $\lceil4b_j\rceil$ 盒内。用 $2 K_{h_j}\le G$ 及滑动红外比较，
$$
 \chi(h_j)\le X_{\lceil4b_j\rceil}\le C b_j^2 Z_b,\qquad
 m_j^2=R^6 h_j^2=\frac{R^6 A(h_j)}{\chi(h_j)}
 \ge c_\alpha\,\frac{R T H^4}{Z_b}\,2^{-5j/12}.                         \tag{7}
$$
此处 $R/H\to\infty$，故取整只改常数。

初始总减量 $S_0\le c R H^4/Z_b$。逐阶段用 (5)，$S_j=2^{-j} S_0$。由 (7)，除加场外的累计损失至多
$$
 C\sum_j S_j(\eta_j T/m_j)^2
 \le C_\alpha c\, T\sum_{j\ge0}2^{-7j/12}\le T/8
$$
只须将 $c$ 选小。到首个未选场的 $k$，$2^{-k}<(\alpha^3 T H^2)^{-4}$。直接用 (6) 完成剩余减量，损失至多
$$
 2 W^2 S_k\le C c T H^4 2^{-k}\le C_\alpha c T\le T/8 .
$$
这证明 (2)，全过程没有在场窗下端以外假设 $Q$ 的行为。

## 回到同一自由侧壁的传递核

若减量沿时间重复，每步总减量满足 (3)，则 $I$ 内总减量至多 $(n+1)c'H^4/Z_b$。只在 $I$ 内实施 (2)，再把 $a,a+n$ 两层分别锁到原两标签。相位单调性与两外段各只见一个角给出 $t_n(J)\ge T/2$。按[中段切割的取谱论证](mark.md)，$t_{n/2}(J)\le CT$，从虚角比较和整数倍平方界得 (3)。这里横边在相邻核各计一半，零耦合用正耦合的范数连续性取极限。

若另有 $\sup_{0<h\le1}Q(h)<\infty$，则 $N$ 在全部大纪录上一致有界。由 (1) 取此前最大纪录，再按[主文 (7)](proof.md)以 $R=\lfloor1/|\mu|\rfloor$ 读压强，
$$
 \boxed{\quad
 \mathcal T_R\le C R^{1/4},\qquad
 g_{\beta_\chi}(\mu)\le C|\mu|^{11/4},\qquad
 E_q(R)\ge c |q|\left(\frac{|q|}{|B_R|}\right)^{4/7}
 \quad (1\le |q|\le |B_R|).
 \quad}                                                               \tag{8}
$$
第二式取充分小的 $|\mu|$。最后取 $\mu=\operatorname{sgn}(q)c_1(|q|/|B_R|)^{4/7}$，使 $|B_R|g(\mu)\le|\mu q|/2$，由 $E_q(R)\ge\mu q-|B_R|g(\mu)$ 即得。常数可依赖 $Q$ 的上界。

(1)–(3) 无须这一附加条件。临界输入集中在 (6)、(7) 和场窗趋零处，有序相不能使用相同的红外体积界。即便在 (8) 的条件下，固定荷分母仍是 $R^{8/7}$。要排除原题的近线性谱，仍需要在固定荷后放大截面的次序下消去余下的尺寸损失。
