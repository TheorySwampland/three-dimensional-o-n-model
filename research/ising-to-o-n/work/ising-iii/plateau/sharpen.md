# 保留单点谱余量的算子范数判据

本节改进 [channel](../../ward/flux/channel.md) 的 Ising 估计，沿用该文的符号与有限层假设。这里的范数一律为**普通算子范数**。设
$$
k=\tanh^2\gamma,\qquad g=\sinh^2\gamma,\qquad
b=\sup_x\sum_{y\sim x}|J_{xy}|.
$$
以下判据足以使 $H=-\log T$ 有该文式 (2)、(3) 的指数局域性。

任选 $0\le t<1$ 和 $h\ge0$ 使
$$
a=1+2t-\frac{2+h}{1+h}t^2,\qquad
\alpha=a-kh>0 .
$$
任选整数 $m\ge0$，由 $d_{m+1}=0$ 倒推
$$
q_j=g(1-t)(2j+1),\qquad
d_j=\frac{q_j(\alpha+d_{j+1})}{q_j+\alpha+d_{j+1}}
\qquad (j=m,m-1,\ldots,0).
$$
若
$$
\boxed{\qquad \frac{g}{2}\sinh^2(2b)< a+d_0,\qquad}
\tag{1}
$$
则结论成立。$d_0$ 可直接丢掉而只用 $a$。例如各向同性 $\beta=0.18$ 时，取 $t=1/2,\ h=2,\ m=1$。用 $\tanh\gamma=e^{-2\beta}$ 得 $0.948<g<0.949$，$0.486<k<0.487$，式 (1) 左侧小于 $1.89$，右侧大于 $2.00$。这仍没有覆盖所需的临界区域。

## 物理侧的两个负项

写 $Y=M_s W$，在 $x$ 附近 $W$ 支撑为空。按 [channel](../../ward/flux/channel.md) 式 (10) 置
$$
Y_e=(Y+Z_x Y Z_x)/2,\quad Y_o=(Y-Z_x Y Z_x)/2,\quad
E=X_x Y_e X_x,\quad O=X_x Y_o X_x .
$$
令 $\mathcal L=\sinh(\operatorname{ad} B_x)$，$\mathcal C=\cosh(\operatorname{ad} B_x)$，
$\mathcal R_x(D)=(X_x D X_x+R_x^* D R_x)/2$。则
$$
\frac12\Delta=\mathcal R_x(|\mathcal L Y|^2)
                   -|Y-\mathcal C E|^2-|\mathcal C O|^2 .
\tag{2}
$$
事实上 $\mathcal C(O^*O)=|\mathcal C O|^2-|\mathcal L O|^2$，而 $\mathcal L$ 与 $X_x,R_x$ 的左右乘对易，故 $|\mathcal L E|^2+|\mathcal L O|^2=\mathcal R_x(|\mathcal L Y|^2)$。这样两项均可直接丢弃，不必为 $O$ 另付代价。

记 $A_x=[Z_x,Y]$，$M=\max_{y\sim x}\|A_y\|$。由 $\|[B_x,Y]\|\le b M$ 和幂级数，
$$
\Delta\le K I,\qquad K=\tfrac12\sinh^2(2b)M^2 .
\tag{3}
$$

## Pauli 正项的联合使用

记 $U=N_s W$，$\mathcal D=N_0$，
$u=(s+\operatorname{ad}\log T)/2$，
$r=[\widetilde R_x,U]$，$z=[\widetilde Z_x,U]$，$p=[\widetilde X_x,U]$，$\Lambda=|r|^2+|z|^2+|p|^2$。由 [channel](../../ward/flux/channel.md) 式 (6)、(8)，
$$
\begin{aligned}
 \Lambda+\mathcal D(|A_x|^2)&=\mathcal D(\Delta)\le K I,\\
 \cosh(u)A_x&=-\sinh\gamma\,r,\qquad
 \sinh(u)A_x=\cosh\gamma\,z .
\end{aligned}
\tag{4}
$$

对任意单位向量 $\xi$，简记 $r_0=\|r\xi\|$，$z_0=\|z\xi\|$，$p_0=\|p\xi\|$。有
$$
\langle \widetilde R_x\xi,\Lambda\widetilde R_x\xi\rangle
\ge r_0^2+(r_0-z_0)^2+(r_0-p_0)^2.
\tag{5}
$$
因为 $r=\widetilde Z_x p+z\widetilde X_x=-\widetilde X_x z-p\widetilde Z_x$，每个 Pauli 交换子都与相应的 Pauli 算子反对易。故 $\|p\widetilde R_x\xi\|=\|p\widetilde Z_x\xi\|\ge |r_0-z_0|$，$\|z\widetilde R_x\xi\|=\|z\widetilde X_x\xi\|\ge |r_0-p_0|$，而 $\|r\widetilde R_x\xi\|=r_0$。

以 $1-t$ 与 $t$ 加权 (4) 第一式在 $\xi$ 与 $\widetilde R_x\xi$ 的值，第二项的 $\mathcal D(|A_x|^2)$ 直接舍弃。对 $p_0$ 配平方得
$(1-t)p_0^2+t(r_0-p_0)^2\ge t(1-t)r_0^2$。
对 $z_0$ 先加 $h z_0^2$ 再配平方得
$(1-t+h)z_0^2+t(r_0-z_0)^2\ge(t-t^2/(1+h))r_0^2$。
因而
$$
 K I\ge a|r|^2-h|z|^2+(1-t)\mathcal D(|A_x|^2).
\tag{6}
$$
这里保留了任意向量上的算子序。两侧再作用 $\mathcal D$，用
$\mathcal D(|\cosh(u)A_x|^2-|\sinh(u)A_x|^2)=|A_x|^2$，可得
$$
g K I\ge a|A_x|^2+\alpha\,\mathcal D(|\sinh(u)A_x|^2)
                +g(1-t)\mathcal D^2(|A_x|^2).
\tag{7}
$$

## 两项核的有限配方

对任一算子 $A$，有
$$
\alpha \mathcal D(|\sinh(u)A|^2)+
       g(1-t)\mathcal D^2(|A|^2)\ \ge\ d_0 |A|^2 .
\tag{8}
$$
在 $T$ 的本征基按 $A$ 的每个固定行 $i$ 分开。对列 $j,l$ 写 $u_j=(s+\log t_i-\log t_j)/2$，$v_j=\tanh u_j$，$v_l$ 同理。左侧两项乘在 $\overline{A_{ij}}A_{il}$ 上的核分别为
$$
\frac{v_j v_l}{1-v_jv_l}
 =\sum_{n\ge1}v_j^n v_l^n,\qquad
\frac{(1-v_j^2)(1-v_l^2)}{(1-v_jv_l)^2}
 =\sum_{n\ge0}(n+1)(v_j^n-v_j^{n+2})(v_l^n-v_l^{n+2}).
$$
这两式来自 $\operatorname{sech}(u_j-u_l)=\operatorname{sech}u_j\operatorname{sech}u_l/(1-v_jv_l)$。保留第一式中 $n=2,\ldots,2m+2$ 的偶数项及第二式中 $n=0,\ldots,2m$ 的偶数项。对任意测试向量 $\xi$，令 $w_a=\sum_j A_{ij}\xi_j v_j^{2a}$。对应二次型的下界为
$$
\sum_{a=0}^m\left(q_a |w_a-w_{a+1}|^2+\alpha |w_{a+1}|^2\right)
\ge d_0 |w_0|^2 .
$$
最后一步从 $a=m$ 开始配方，每步新增系数正是开头的 $d_a$。对 $i$ 求和即为 (8)。

## 空间递推

将 (8) 代入 (7)，得到
$$
 \|A_x\|^2\le
 \frac{g\,\sinh^2(2b)}{2(a+d_0)}\,
 \max_{y\sim x}\|A_y\|^2 .
\tag{9}
$$
对单点 $W$，所有距支撑至少二的 $x$ 都可使用。距支撑恰一步时，仍有 $\cosh(u)A_x=-\sinh\gamma\,r$，故 $\|A_x\|\le 2\sinh\gamma\,\|W\|$ 作为递推起点。因而在 (1) 下 $A_x$ 以与 $s$ 无关的常数指数下降。式 (3)、(4) 继续给出 $\|\Lambda_x\|^{1/2}$ 的同样结论。由 [channel 末节](../../ward/flux/channel.md#从交换子返回-h) 的单点展开、参数积分与条件迹分解，即得全体单点算子的对数交换子及能量密度的指数局域性。

这里保留的两个负项 (2) 尚未在 (3) 中定量使用。在同一范数中进一步降低常数，原则上还可利用它们和 (5) 中精确的向量关系。
