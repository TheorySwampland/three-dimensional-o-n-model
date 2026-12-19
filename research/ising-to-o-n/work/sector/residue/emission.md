# 单个共用点的混合角开迹

取有非负耦合 $J$ 的有限图，固定一点 $o$ 的角为零。以 $z_i=e^{i\theta_i}$，写

$$
m_i=\langle z_i\rangle,\quad G_{xy}=\langle z_x\bar z_y\rangle,\quad H_{xy}=\langle z_x z_y\rangle,\quad
B_{xy}=\langle\sin\theta_x\sin\theta_y\rangle=(G_{xy}-H_{xy})/2 .
$$

再取独立同分布副本 $\theta'$，两份共用 $o$。这是[触面迹](fold-moment.md)的单点镜面。对内部 $x,y$，允许重合，令

$$
S'_x=\sin(\theta_x-\theta'_x),\qquad
D_{xy}=\langle S'_x\sin\theta_y\rangle=m_x B_{xy},\qquad
A_{xy}=\mathbb E\sum_{\lambda\text{ 触面}}L_\lambda(x)L_\lambda(y).
$$

依[触面迹的式 (1)](fold-moment.md)，$\mathbb E\Lambda_x\Lambda_y=A_{xy}+H_{xy}^2$。以下把 $A,D,B$ 化为相同开迹上的四种余图配分函数。

## 开迹测度

令 $\psi,\varphi$ 为折叠角，$\theta=\psi+\varphi,\theta'=\psi-\varphi$，$X_i=\cos\varphi_i,Y_i=\sin\varphi_i$。对从 $x$ 到 $y$ 且不通过 $o$ 的每一条有序走步 $\gamma=(v_0=x,\dots,v_n=y)$，可重复顶点、重复边，$x=y$ 时包括零步。记 $h_i=\#\{j:v_j=i\}$。对步下标子集 $S\subseteq\{1,\dots,n\}$，令

$$
q=-\sum_{j\in S}(\delta_{v_{j-1}}-\delta_{v_j}).
$$

在每个 $h_i>0$ 的点引入 $t_i\in[0,1]$，其余 $t_i=1$。取 $p_i=\sqrt{t_i}$，$K_{ij}=p_i J_{ij}p_j$。记单侧未归一化带荷积分

$$
Z_K(k)=\int_{\theta_o=0} \exp\left(\sum_{ij}K_{ij}\cos(\theta_i-\theta_j)+i\sum_j k_j\theta_j\right)
\prod_{j\ne o}\frac{d\theta_j}{2\pi}.
$$

它是实非负数，$Z_K(-k)=Z_K(k)$。共同测度为

$$
\int F\,d\mu=
\frac1{Z_J(0)^2}\sum_{\gamma,S}
\frac{\prod_{j=1}^n J_{v_{j-1}v_j}}{2^{n+1}}
\int F(\gamma,S,t)\prod_{i:h_i>0}\frac{(1-t_i)^{h_i-1}}{(h_i-1)!}\,dt_i .
$$

以点名代替相应的单位向量，写

$$
u=Z_K(q),\qquad v=Z_K(q+x-y),\qquad a=Z_K(q+x),\qquad b=Z_K(q-y).
$$

将 $S$ 换成其补集会交换 $u,v$ 并交换 $a,b$。有精确式

$$
\boxed{\begin{aligned}
2\int u^2\,d\mu &=G_{xy}-m_xm_y,&
2\int a^2\,d\mu&=m_xm_y-H_{xy},\\
D_{xy}&=2\int p_x a u\,d\mu,& D_{yx}&=2\int p_y b u\,d\mu,\\
A_{xy}&=4\int p_xp_y a b\,d\mu,& B_{xy}&=\int(u^2+a^2)\,d\mu .
\end{aligned}}
\tag{1}
$$

## 推导

按 $2J_{ij}\cos(\psi_i-\psi_j)(X_i X_j+Y_iY_j)$ 展开折叠权，在 $\varphi$ 的实坐标展开中取 $Y_x,Y_y$ 两个标号外端。由于 $Y_o=0$，二端必相连。披露连线 $\gamma$ 及线上各步的 $\psi$ 方向，$S$ 为逆走步方向者。角指数产生的荷为 $x-y+2q$。取一条指定步时，选择带标签的边副本消去相应幂级数阶乘，且取 $\psi$ 方向后步权为 $J$。每个点若有 $l$ 个未披露配对，则局部分母分解为

$$
\frac{1}{2^{h+l}(h+l)!}=
\frac1{2^h 2^l l!}\int_0^1 t^l\frac{(1-t)^{h-1}}{(h-1)!}\,dt
\qquad(h>0).
$$

因此每个余半边及每条余 $\varphi$ 外腿分得 $p_i$。已披露配对数全图之和为 $n+1$。这就给出 $\mu$。按每个总次数先作有限计数，所有目标计数非负，最后可对次数求和。余角积分中，若 $\psi,\varphi$ 的荷分别为 $s,d$，且 $s\pm d$ 皆逐点为偶，则该积分是 $Z_K((s+d)/2)Z_K((s-d)/2)$。

* 在 $Y_xY_y$ 上添 $\cos(\psi_x-\psi_y)$，得到 $(G_{xy}-m_xm_y)/2$。余图的两个方向分别给 $u^2,v^2$。若改添 $\cos(\psi_x+\psi_y)$，得到 $(m_xm_y-H_{xy})/2$，余图的两个方向给 $a^2,b^2$。
* 由 $\psi\mapsto-\psi$ 对称性，$D_{xy}=2\langle X_x Y_x Y_y\cos\psi_y\rangle$。余图的 $X_x\cos\psi_y$ 给 $p_x(au+bv)/2$。对 $S$ 取补集得所述式。另一方向同理。
* $S'_xS'_y$ 中取出 $4Y_xY_y$，还留两个 $X$ 外端。只保留这两个 $X$ 外端各自通向 $o$ 的部分，正得 $A_{xy}$。确实，缩去两个标记后，所选触面迹在两标记之间为 $Y$ 色，其余为 $X$ 色。指定标记各在一段时，两个标记的 $2$ 因子恰好抵消新增配对的两个 $1/2$，余下阶乘比正是抽两个长度位置的权。若两标记落在同一段，沿迹的两种次序都要计入，给 $2/((r_x+1)(r_x+2))$，恰为该段长度的二次矩。零长的 $Y$ 连接因此也已计入。由于剩余的 $X_x,X_y$ 直连项可逐条把该段改成 $Y$，应取的余积分是 $p_xp_y(X_xX_y-Y_xY_y)=p_xp_y\cos(\varphi_x+\varphi_y)$，给出 $p_xp_y ab$。乘回四即证。

## 逐条走步的障碍

若能证明 $A_{xy}B_{xy}\gtrsim D_{xy}D_{yx}$，即可得到 $A_{xy}\gtrsim m_xm_y B_{xy}$。然而固定 $\gamma,t$ 后，即使先求和全部 $S$，该形式也不成立。

考虑一条从 $o$ 开始的链，先经过一条边到 $w$，再经 $n$ 条边到 $x$。取 $y=x$，$\gamma$ 从 $x$ 到 $w$ 原路返回。在所有 $p_i>0$ 时写 $c_i=I_1(K_i)/I_0(K_i)$，$d_i=I_2(K_i)/I_0(K_i)$。下标 $0$ 是首边，下标 $1,\dots,n$ 是余下各边。将 $u,v,a,b$ 同除以 $Z_K(0)$。树上边角增量独立，每条后继边的 $q$ 子树荷为 $-1,0,1$，重数分别是 $1,2,1$，各边独立选择。故

$$
\begin{aligned}
\sum_S u^2&=\prod_{i=1}^n(2+2c_i^2),\qquad
\sum_S a^2=c_0^2\prod_{i=1}^n(1+2c_i^2+d_i^2),\\
\sum_S a u&=\sum_S b u=c_0\prod_{i=1}^n(3c_i+c_i d_i),\qquad
\sum_S ab=c_0^2\prod_{i=1}^n(2c_i^2+2d_i).
\end{aligned}
$$

于是对应的比值

$$
\frac{(\sum_S p_x^2 ab)(\sum_S(u^2+a^2))}{(\sum_S p_x a u)(\sum_S p_x b u)}
\le 2\prod_{i=1}^n\frac{(2+2c_i^2)(2c_i^2+2d_i)}{(3c_i+c_i d_i)^2}.
$$

当边强度趋于零时 $d_i/c_i^2\to1/2$，单边因子趋于 $2/3$。所以可取统一弱正耦合使上界随 $n$ 指数趋零。该例保留了逆向子集的全部平均。它没有排除在走步及径向参数一起求和后成立的比较。
