# 稀疏报告对长波净荷的非线性预测

**研究推导，待复核。** 取[全尺度正场](field.md)上的三维临界自由 XY 磁聚点，齐次剂量 $t$ 在固定正紧段 $I$ 内。记 $N=\mathcal N_{\Phi,t}$，$\lambda=t p_\Phi'(t)$，$\rho=\rho_\Phi(t)>0$ 为[真实刚度 (3)](field.md#零动量与二阶矩)。写
$$
       Q(f)=\sum_{(x,\sigma)\in N}\sigma f(x),
                  \qquad f_R(x)=f(x/R)
$$
其中 $f$ 为实光滑紧支。两号以同一固定概率 $p$ 独立留取，$\mathcal H_p$ 给出所有留取点的位置及标号，$q=1-p$。

## 结论

存在非增函数 $\rho(p)$，使
$$
 \boxed{\begin{aligned}
   \lim_{R\to\infty} R^{-1} E\operatorname{Var}(Q(f_R)\mid\mathcal H_p)
          &= \rho(p)\int_{\mathbb R^3}|\nabla f|^2,\\
          q^2\rho \ \le\ \rho(p)&\le (1-c_I p^2)\rho .
 \end{aligned}}                                                    \tag{1}
$$
若 $0<p<1$，把所有报告的可测函数限为两号任意线性读数及其二范数闭包，则最小均方误差的同一极限仍是 $\rho\int|\nabla f|^2$。式 (1) 中的严格改进只须用留取表中的异号短偶极计数。尚未证明 $\rho(p)$ 在 $p\uparrow1$ 时连续。

## 未读量的能量

令 $\kappa_0=t^2 K_t$，其中 $K_t$ 是物理正场的第二分量协方差位移测度。由[单份实色配对](dependence.md#同时翻转一组标号)或有向阶乘矩，
$$
       \operatorname{Var}Q(g)
         =\frac12\int dx\int\kappa_0(du)
                           [g(x+u)-g(x)]^2 =:\mathcal E(g).         \tag{2}
$$
确实同一枚贡献 $\lambda\int g^2$，异枚贡献负横核，$\int\kappa_0=\lambda$。由二阶矩，$R^{-1}\mathcal E(f_R)\to\rho\int|\nabla f|^2$。

以 $\bar L_p(dx,dy)=E\operatorname{Cov}(Q(dx),Q(dy)\mid\mathcal H_p)$ 表平均条件协方差双测度。在紧集上它是两份局部有限有号测度之差，由点数二阶矩保证。已读部分在条件下固定。由[条件核 (1)](reveal.md#条件核和非负性)，
$$
        q\lambda\,dx\,\delta_x(dy)-\bar L_p(dx,dy)
                        = dx\,\kappa_p(d(y-x))
$$
其中 $\kappa_p$ 非负、旋转不变、总质量至多 $q\lambda$。具体先对有限小格的未读计数和有限组已读计数使用该文。递增加细并放大已读范围后，条件二阶配对按条件期望的二范数收敛传递。任意有限读数区间的分割上，元素非负且行和有界。由平移不变性在 $(x,y-x)$ 坐标第一槽分离出 Lebesgue 测度，再用共同旋转不变性即得上述表示。

故条件方差等于用 $\kappa_p$ 替代 (2) 中的 $\kappa_0$ 后，再加
$(q\lambda-\int\kappa_p)\int g^2$。取非零 $g=f_R$，总方差上盖为 $O(R)$，而后项按 $R^3$ 放大，所以质量差为零。将前项除以 $R$，用 Fatou 及旋转不变性知 $\kappa_p$ 有有限二阶矩。再按
$\int|g(x+u)-g(x)|^2dx\le |u|^2\int|\nabla g|^2$
用支配收敛，得到 (1) 的极限，其中
$$
                   \rho(p)=\tfrac12\int u_1^2\,\kappa_p(du).
$$
较低留取率由较高留取率再独立抽样给出，故 $\rho(p)$ 非增。

## 两种直接比较

下界在原格的单份实色配对上最简单。给出全部开路、无号端点及留取位置，再给已留取端点的标号。未读的每对端点若都未留取，其方向仍独立公平，给条件方差贡献两端 $g$ 值之差的平方。其它路可以完全读出标号。平均即为 $q^2\mathcal E(g)$，少给资料时误差只会变大。传极限可先对任一有界区内的有限已读分格作预测，用[局部全变差及计数矩](cloud.md#局部全变差)传递任意有界读数的均方下界。再扩张这类预测即得全部报告下的下界。

线性预测时，留取两号的无号和部分与所有净荷正交，由同时反号。将留取净荷对 $a/p$ 积分，按给定真表后的独立抽样，有
$$
       E\left|Q(g)-Q_{\rm 留}(a/p)\right|^2
               =\mathcal E(g-a)+\frac{q\lambda}{p}\int a^2.          \tag{3}
$$
对 $0<p<1$，令 $L g(x)=\int[g(x)-g(x+u)]\kappa_0(du)$。由对称性和二阶矩有 $\|L f_R\|_2\le C_I\|\nabla^2 f_R\|_2=O_f(R^{-1/2})$。因此 (3) 相对 $\mathcal E(f_R)$ 的最大改进至多
$p\|L f_R\|_2^2/(q\lambda)=O_{p,f,I}(R^{-1})$。

同一线性比较适用于整片全读的环带。给 $B_{2R}\setminus B_R$ 内全部点和标号，预测 $Q(\mathbf1_{B_R})$。取 $g_R$ 在 $B_R$ 为一、在 $B_{2R}^c$ 为零的平滑截断，直接用已知环带里的 $-Q(g_R\mathbf1_{B_R^c})$。误差至多 $\mathcal E(g_R)\le C_I R$。该容量上界没有说明全读环带后的误差趋零。

## 一枚短偶极与净荷的一阶矩

取两个固定不交小球，中心为 $\pm d e_1/2$，半径 $d/10$，$0<d<1/4$。用 $\psi_+,\psi_-$ 表各球内径向光滑概率密度。对真表取
$$
        F=N_+(\psi_+)\,N_-(\psi_-),\qquad
          \mu(dz)=\operatorname{Cov}(F,Q(dz)).
$$
则 $\mu$ 质量为零，有有限二阶绝对矩，而且当 $d$ 足够小时
$$
                        \int z\,\mu(dz)=b e_1,\qquad b\ge c_I>0 .  \tag{4}
$$
方向由保轴旋转给出。为证其余断言，把重合枚和互异枚分开。重合枚给
$$
      (t/2)^2\int dx\,dy\,\psi_+(x)\psi_-(y)
               W_t(x+,y-)\,[\delta_x-\delta_y].
$$
$W_t$ 是[阶乘矩 (6)](cloud.md#局部全变差)除以 $(t/2)^2$ 的密度。由 Ginibre，$W_t$ 至少是零场点积，后者在这里至少 $c_I d^{-2\alpha}$，用了[严格下幂 (1)](field.md#全尺度单位)。故这一部分第一轴矩至少 $c_I d^{1-2\alpha}$。

互异枚部分的二阶绝对矩连同总变差至多 $C_I$，与 $d$ 无关。确实对原格齐次 $h=tH_s$，物理两端对应格点 $v_1,v_2$，置 $Z=z_{v_1}\bar z_{v_2}$，有
$$
   \big|\langle Z(z_y-\bar z_y)\rangle_h\big|
       \le2 M(h)[K_h(y,v_1)+K_h(y,v_2)] .                            \tag{5}
$$
按[实场单腿抽取](../../large-charge/fieldpair.md#实场下的单腿抽取)从 $y$ 出发，接到场端的路径在两种号下逐路抵消，接到指定异号端的余图还留一枚标签，均值至多 $M(h)$。所以按互异枚的权，所需上盖除两腿测试及其 $(t/2)^2$ 外为
$$
       \frac{h}{2a_s^2}\sum_y(1+|y|^2/s^2)
              \big|\langle Z(z_y-\bar z_y)\rangle_h\big|
                      \lesssim_I M(h)^2/a_s^2\lesssim_I1,
$$
用了[指数行和 (5)](absorb.md#正密度的真实质量)。固定 $d$ 先传有界窗再放大。总质量为零也可直接由关于两端中点反射位置并同时取标号反号得到。由于 $2\alpha>1$，可固定一个共同小 $d$ 使第一项严格胜出，证得 (4)。

## 非线性改进

把 (4) 的小球沿三条轴旋转，平移到 $k\in\mathbb Z^3$，并在留取表中读相应的偶极计数 $F^{(p)}_{k,j}$。作统计量
$$
         A_R=\sum_{k,j}(\partial_j f)(k/R)
                         [F^{(p)}_{k,j}-E F^{(p)}_{k,j}].
$$
给定真表后，偶极的期望是原计数乘 $p^2$。由 (4) 的零质量、第一矩及二阶绝对矩，Taylor 展开给
$$
       \operatorname{Cov}(A_R,Q(f_R))
             =p^2 b R^2\left(\int|\nabla f|^2+o(1)\right).
$$
另一方面
$$
       \operatorname{Var} A_R
                  \le C_I p^2 R^3\left(\int|\nabla f|^2+o(1)\right).
$$
同一中心处两个偶极相乘至少需要两枚已留取点，故局部二阶矩至多 $C_I p^2$。不同中心的球不交，协方差恰为真表对应协方差乘 $p^4$，后者由[半空间界 (2)](activity.md#整个半空间的最大相关系数)逐行绝对可和。对平移矩阵用行和上盖，再用 Riemann 和即得。对 $A_R$ 作最小二乘，改进量至少为协方差平方除以方差。$\rho$ 在 $I$ 内有统一上界，故得到 (1)。
