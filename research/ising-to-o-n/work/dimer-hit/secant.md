# 匹配外场的两点割线及删路稳定性

以下使用[匹配表示](../sector/matching.md)中任意有限平衡二分图 $H=L\sqcup R$，边权非负，完美匹配配分函数 $Z>0$。正、负端点分别在 $L,R$。取非负测试 $f$ 在 $L$、$g$ 在 $R$，允许两侧不同。以下公式只依赖二分图。对于有限 XY 图的 Bessel 克隆近似，固定原图和测试后可逐阶取克隆极限。

## 两个外场

令

$$
P_H(q,g)=\sum_{M}\prod_{e\in M}w_e
\prod_{i\in L\text{ 未覆盖}}q_i\prod_{j\in R\text{ 未覆盖}}g_j,
\qquad u_i(q)=\partial_{q_i}\log P_H(q,g).
$$

和取所有匹配。固定 $g$，写 $P(q)=P_H(q,g)$。$q=0$ 时 $P(0)=Z$，$u_i(0)=G_{ig}$，其中 $G_{ij}=Z(H\setminus\{i,j\})/Z$，测试下标按线性求和。令 $H_\gamma$ 表示删去简单路 $\gamma$ 的全部顶点，令

$$
r_\gamma(q)=P_{H_\gamma}(q,g)/P(q),\qquad
w(\gamma)=\prod_{e\in\gamma}w_e .
$$

奇长路从 $i\in L$ 到 $j\in R$，删路余图两侧相等；偶长路从 $i\in L$ 到 $k\in L$，余图右侧多一个点。$i=k$ 的偶长路只取零长路。定义

$$
A_i(q,r)=\sum_{j\in R}\sum_{\gamma:i\to j}g_jw(\gamma)r_\gamma(q)r_\gamma(r),
\qquad
B_{ik}(q,r)=\sum_{\gamma:i\to k}w(\gamma)r_\gamma(q)r_\gamma(r).
$$

它们作为 $q,r$ 的双变量核均半正定，$B_{ik}=B_{ki}$。有

$$
u_i(q)=A_i(q,r)+\sum_k r_k B_{ik}(q,r).                               \tag{1}
$$

证明取第一份匹配在 $i$ 处固定未覆盖，去掉这个点的外场因子，第二份任意。沿从 $i$ 出发的交替路行进，第一条边必须为第二份所用。若在右端点 $j$ 停下，则 $j$ 在第一份未覆盖，带 $g_j$。若在左端点 $k$ 停下，则 $k$ 在第二份未覆盖，带 $r_k$。两份均未覆盖 $i$ 是零长情形。删路后两份余匹配独立，给出 (1)。

## 单参数的正谱

记 $P(t)=P_H(tf,g)$，$V(t)=P'(t)/P(t)$，$U=V(0)=G_{fg}$。令

$$
A(t,s)=\sum_i f_i A_i(tf,sf),\qquad
B(t,s)=\sum_{i,k}f_i f_k B_{ik}(tf,sf).
$$

对 (1) 和交换 $t,s$ 后的式作差，得到

$$
A(t,s)=\frac{t V(t)-s V(s)}{t-s},
\qquad
B(t,s)=\frac{V(s)-V(t)}{t-s}.                                        \tag{2}
$$

两式在相等参数处按连续性定义。由以下直接递推，存在 $\rho_\ell>0$ 使 $P(t)/Z=\prod_\ell(1+\rho_\ell t)$，重根重复列出。先令 $f_i,g_j$ 全正，取 $z$ 在右半平面。任意非空诱导子图 $D$ 有

$$
\frac{P_D(zf,zg)}{P_{D\setminus v}(zf,zg)}
=z h_v+\sum_{u\sim v}w_{uv}\frac{P_{D\setminus\{u,v\}}(zf,zg)}
                                      {P_{D\setminus v}(zf,zg)},
\quad h|_L=f,\ h|_R=g .
$$

按顶点数归纳，右边实部为正，且分母非零，因为右半平面的数取倒数仍留在右半平面。平衡图上 $P_H(zf,zg)=P(z^2)$，故零点全在负实轴。测试为非负时用连续性，$P(0)>0$ 排除零多项式。因此

$$
A(t,s)=\sum_\ell\frac{\rho_\ell}{(1+t\rho_\ell)(1+s\rho_\ell)},\qquad
B(t,s)=\sum_\ell\frac{\rho_\ell^2}{(1+t\rho_\ell)(1+s\rho_\ell)}.        \tag{3}
$$

按 $f,g$ 取非负权，奇路的 $\ell^2$ 向量为
$R_\gamma(t)=\sqrt{f_i g_jw(\gamma)}\,r_\gamma(tf)$。$A(t,s)$ 是这些向量的内积，故其任意阶导数的 Gram 矩阵为

$$
\frac{(-1)^{p+q}}{p!q!}
\langle R^{(p)}(0),R^{(q)}(0)\rangle=\sum_\ell\rho_\ell^{p+q+1}.
                                                                         \tag{4}
$$

偶路把 $g_j$ 换为 $f_k$，右边幂次增一。这给出了外场变动对开路的全部阶数，而不需要比较不同删路图上的关联单调性。

## 四阶亏损的幂次

记 $J=J(ff;gg)=U^2-F_{ff;gg}/2$，$F$ 是四洞配分比。由 $P'(0)=ZU$ 与 $P''(0)=ZF_{ff;gg}/2$ 得 $J=-V'(0)=\sum\rho_\ell^2$。取 $p=q=1$ 得

$$
\boxed{\|R'(0)\|^2=\sum_\ell \rho_\ell^3
\le J^{3/2}.}                                                            \tag{5}
$$

当 $Z(H_\gamma)>0$，该路分量为 $R_\gamma(0)(G^{H_\gamma}_{fg}-U)$，已删端点的读数置零。对 $Z(H_\gamma)=0$ 的路直接用多项式定义导数，此时寄托在 $R_\gamma(0)^2$ 上的概率公式会少算非负项。故总有

$$
\int (G^{H_\gamma}_{fg}-U)^2\, d\mu_{fg}(\gamma)\le J^{3/2},
\qquad d\mu_{fg}(\gamma)=R_\gamma(0)^2.
$$

这加强了[双匹配路径极化](../sector/residue/polarization.md)的 $U J$ 界，尤其当 $J/U^2\to0$。更一般地，对 $t\ge0$ 有 $\|R(t)-R(0)\|^2\le t^2 J^{3/2}$，由 (3) 直接相减。对 $0\le t<1/\sqrt J$，将 $t$ 换成 $-t$ 后的上界为 $t^2 J^{3/2}/(1-t\sqrt J)^2$。

若 $U>0$，按 $\nu=\mu_{fg}/U$ 抽一条路，定义 $\varepsilon=J/U^2$，则

$$
\mathbb E_\nu (G^{H_\gamma}_{fg}/U-1)^2\le\varepsilon^{3/2}.
$$

在 $G_{fg}^\gamma>0$ 时，再在余图依同规则抽一条路可得到不交耦合。更确切地，取联合质量

$$
\Pi(\gamma,\eta)=
1_{\gamma\cap\eta=\varnothing}
\frac{f_i g_j f_k g_l\, w(\gamma)w(\eta)Z(H\setminus(\gamma\cup\eta))^2}{U^2Z^2}
\quad (\gamma:i\to j,\ \eta:k\to l).
$$

它的第一边缘就是 $\nu(\gamma)G^{H_\gamma}_{fg}/U$，由 (2) 在零处求一阶导数得总质量 $1-\varepsilon$。即使 $Z(H_\gamma)=0$，若 $Z(H\setminus(\gamma\cup\eta))>0$，加回 $\eta$ 的奇数位边会给余图 $H_\gamma$ 一套完美匹配，矛盾。故这里不丢质量。$\Pi$ 两边缘和原单路分布的 $L^1$ 距离均不超过 $\varepsilon^{3/4}$。这不控制 $\Pi$ 同两条独立路的联合分布距离。

## 三个正端点的对称性

保持 $g$ 不变。对 $H_P=H\setminus\gamma$ 的奇长路，记 $D_i(\gamma)=u_i(0)-G^{H_P}_{ig}$。在无完美匹配的余图上按多项式导数延拓乘积，如 (5)。则

$$
\boxed{
\int D_i D_j\,d\mu_{ag}=\tfrac12\,\partial_{q_a}\partial_{q_i}\partial_{q_j}
                  \log P_H(q,g)\big|_{q=0}.}                           \tag{6}
$$

证明在 (1) 左边先对 $q_i$ 再对 $r_j$ 求导，得
$\partial_{q_i}\partial_{r_j}A_a=-\partial_{q_i} B_{aj}$ 于零点成立。左边是所求内积，对 $i,j$ 对称；右边对 $a,j$ 对称，故对三个端点完全对称。再将 (1) 交换 $q,r$ 后相减，得
$u_a(q)-u_a(r)=\sum_k(r_k-q_k) B_{ak}(q,r)$。取 $r=0$ 对 $q_i,q_j$ 求导即给 (6)。

在 $i=j$ 时，因 $P$ 对单坐标一次，(6) 右边为 $G_{ig} J(ai;gg)$。若 $a=i$，$D_a=G_{ag}$ 在从 $a$ 出发的路上成立，同样复原一阶删路公式。式 (6) 只在一侧外源相同的情形给出正核；两侧随意混合不可直接沿用。

## 缺口

近高斯要求删一条按 $f,g$ 取样的路后，相同测试对的二点读数非常稳定。式 (5) 没有说明每个读数逐点不增。由分离路径的近原边缘分布得到独立抽样下的小相交概率仍需新估计，不能把上面的不交耦合当成近独立性。
