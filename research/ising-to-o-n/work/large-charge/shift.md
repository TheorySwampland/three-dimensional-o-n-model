# 固定层数的平板比较

取三维最近邻铁磁 XY 模型，固定 $0<\beta<\infty$。横截面 $B_l=[-4l,4l]^2\cap\mathbb Z^2$，面积 $M=|B_l|$。在 $[0,n]\times B_l$ 取自由侧壁，两端分别全固定为 $0,\varphi$，记
$$
 t_n=-\left.\partial_\varphi^2\log Z_n(\varphi)\right|_{\varphi=0},
 \qquad s_n=\lim_{l\to\infty}t_n/M .
$$
按[平板极限](slab.md)，$s_n>0$ 递减且 $s_n\le\beta/n$。在全格自由穷竭的齐次纵场 $h>0$ 中写
$$
 K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h,\qquad
 V_h(t)=h^2\sum_{x\in\mathbb Z^3}K_h(x)(1-\cos(tx_1)).
$$
所有长度均为格点间距。以下 $c,C$ 只依赖 $\beta$，带下标时另依赖该参数。

## 结论

任取整数 $d\ge1$ 和偶数 $n=2m\ge20d$。有
$$
 \boxed{\displaystyle
 s_n\le \frac C{z^2}
 \left(s_{n-10d}+ e^{2z}d V_{\sqrt{s_n}/d}(1/d)\right)
 \qquad(z\ge2).}                                                     \tag{1}
$$
特别对每个固定 $A\ge1$，
$$
 \boxed{\displaystyle
 s_{n-10d}\le A s_n
 \ \Longrightarrow\
 d V_h(1/d)\ge c_A\min\{s_n,h^2d^2\}\quad(h>0).}                       \tag{2}
$$
与[固定比例的盒比较](lower.md)相比，决定损失的是平板缩短 $10d$ 层的代价。可以固定 $d$，让 $n/d$ 任意大。这里不假设纪录条件。

## 辅助横向边界

证明中把 $B_l$ 的相对边接成方环面，接边仍取 $\beta$，轴向不接。以 $s_n^{(l)}$ 表示此时的单位面积端曲率，有 $s_n^{(l)}\to s_n$。同一论证允许在**固定有限时间区间**内将两组整层软场的相对角曲率从横向环面换回自由侧壁，误差除以面积趋零。

确实，记两标签的相对角配分为 $Z(\varphi)$，曲率为 $T$。由[相对角乘积](../lee/phase/angle.md)，逐因子展开 $\log(1-p(1-\cos\varphi))$，$0\le p\le1/2$，得
$$
 \log(Z(0)/Z(\varphi))=\tfrac12 T\varphi^2+O(T\varphi^4)
 \qquad (|\varphi|\le1).
$$
固定端也可用无穷强场极限，或用紧邻层的等效场。$T/M$ 在两种边界下一致有界，固定端用均摊，有限软场用其中一组的单位面积总场强上界。增删闭合边对每个实角对数配分的影响至多为 $\beta$ 乘所改边数，即固定时间区间下的 $O(l)$。两边相减，除以 $M\varphi^2$，先令 $l\to\infty$ 再令 $\varphi\to0$ 即得断言。

## 切一层迫使混合曲率大

在环面柱中将端面去除，换成第一层与末层强度 $\beta$ 的场 $u,v$。令 $\lambda=\sqrt{s_n}$，加场 $w$ 在 $m,m+1$ 两层各为 $\lambda$。在任一指定有限图上记
$$
 \mathsf T(a,b)=a^\mathsf T K_{a+b}b,\qquad
 K_c(i,j)=\langle\sin\theta_i\sin\theta_j\rangle_c,\qquad
 D_l=M^{-1}(\mathsf T(u,w)+\mathsf T(v,w)).
$$
$D_l$ 中两项分别只放所写的两组场，普通边全强。用到[相位单调性](../lee/phase/rayleigh.md)及[横向核比较](../lee/response.md)，即 $\mathsf T$ 对增边和增加任一组场不减，$K$ 非负且随非负纵场增加逐项不增。

把 $m$ 与 $m+1$ 之间的全部边强度改成 $b\in[0,\beta]$，记
$$
 F(b)=M^{-1}u^\mathsf T K_{u+v+w}v,\qquad
 U=K_{u+v+w}u,\qquad W=K_{u+v+w}v.
$$
有 $F(0)=0$。由 $\mathsf T(u,v+w)\ge\mathsf T(u,v)$ 及去掉 $v$ 后对误差项的比较，$F(\beta)\ge s_n^{(l)}-D_l$。对所有 $b$，分别去掉对端场，再恢复普通边，得 $w^\mathsf T(U+W)\le M D_l$。横向平移对称使切口两层每一点均有 $U_i+W_i\le D_l/\lambda$。对每条切口边 $ij$ 用[双端导数界 (2)](derivative.md)，导数上界为 $(U_i W_j+U_j W_i)/M$。积分得到
$$
 s_n^{(l)}\le D_l+2\beta D_l^2/\lambda^2,\qquad
 \liminf_{l\to\infty}D_l\ge c s_n .                                  \tag{3}
$$

## 只向内移动有限层

令 $H=\lambda/d$。将 $D_l$ 中每个硬端分别视为时间 $0$ 的固定层，必要时反射时间。其对应的 $w$ 位于 $m$ 和 $m\pm1$。用相位单调性把图扩大到 $[-4n,4n]$，硬层用实场趋于无穷实现。固定层另一侧的积分与相对角无关。记
$$
 I=[m-2d,m+2d],\qquad J=[m-2d,m-d-1],
 \qquad a_S=H\mathbf1_{S\times B_l}.
$$
记 $b_0$ 为硬层标签，$U_I=K_{b_0+a_I} b_0$，用极限解释。把 $a_I$ 加到软标签，再在核中去掉 $w$，则
$$
 M^{-1}\mathsf T(b_0,w)\le M^{-1}\mathsf T(b_0,a_I)
 +\lambda\sum_{i\in\operatorname{supp}_t w} U_I(i),                     \tag{4}
$$
右侧 $U_I(i)$ 取第 $i$ 层任一点，$\operatorname{supp}_t w$ 只计时间坐标。

对 $i$ 如上，任取 $y\in J$，令 $r=i-y$。有 $1\le r\le2d+1$ 且 $J+r\subset I$。将软场减到 $a_{J+r}$，将 $r,2n+r$ 两层都固定到硬标签，均只会增大 $U_I(i)$。理由是对任意硬、软场 $b,a$，
$$
 K_{b+a}b=\langle\cos\theta\rangle_{b+a}-K_{b+a}a .
$$
左式给出减软场的比较，右式由 Ginibre 和横向核比较给出增硬场的比较，见[固定盒缩小](budget.md)。截断并平移后，右端点总在 $2n$，故所得上界是同一个 $[0,2n]$ 上、硬标签为 $b_0+b_{2n}$、软场为 $a_J$ 时在 $y$ 的硬响应。对 $y$ 平均，由 $|J|=d$ 得
$$
 \lambda U_I(i)\le M^{-1}\mathsf T(b_0+b_{2n},a_J)
 \le M^{-1}\big(\mathsf T(b_0,a_J)+\mathsf T(b_{2n},a_J)\big).            \tag{5}
$$
末步在两项的核内分别去掉另一硬场。以上缩小没有使用响应对增大体积的单调性。

## 反射与单频率

(4)–(5) 中每一对都只有一个硬层 $b$ 和一条宽至多 $5d$ 的软带 $a$，最近距离至少 $m-2d$。从硬层向软带走 $m-5d$ 层作格点反射面 $\vartheta$，由相位单调性把时间区间补至关于该面对称的有限区间，例如向两侧各取 $10n$。于是
$$
 M^{-1}\mathsf T(b,\vartheta b)=s_{n-10d}^{(l)} .
$$
两固定层外侧的配分与它们的相对角无关。软带和镜像相隔至少 $6d$。由[单侧虚偏移反射 (5)、(7)](arm.md)，
$$
 z^2\mathsf T(a,b)\le C\mathsf T(b,\vartheta b)
                     + C e^{2z}\mathsf T(a,\vartheta a),\qquad z\ge2.   \tag{6}
$$
此处只用给定中间层后两半条件独立，故允许横向环面。具体地，把虚角全放在软带，条件积分作 Cauchy 比较，软带的自反射项付 $2z$，硬层项只付零角混合压强。混合压强至多为 $2\log(2)$ 倍曲率，而偏移 $x$ 的对数增量在 $x^2\mathsf T/2$ 与 $(\cosh x-1)\mathsf T$ 之间。可先取有限硬场再令其趋于无穷。

最后有
$$
 \limsup_{l\to\infty}M^{-1}\mathsf T(a,\vartheta a)
 \le C d V_H(1/d).                                                     \tag{7}
$$
先按前述边界比较去掉横向闭合边。在轴向取 $f(t)=(1-\operatorname{dist}(t,\operatorname{supp}_t a)/d)_+$，以 $f_l(x)=f(x_1)\mathbf1_{B_l}(x_\perp)$ 作相位速度。两软带速度恰为 $1,0$。固定 $l$，扩到大自由盒并补齐全盒场 $H$，由相位单调性与 [Ward 二次型](../lee/phase/rayleigh.md)，在全格极限有上界
$$
 \frac{H^2}{2M}\sum_{u,x} K_H(x)(f_l(u+x)-f_l(u))^2 .
$$
这里已除以面积，取极限可用[固定正场的统一尾界](../lee/screen.md)。对每个 $x$，内层关于 $u$ 的和除以 $M$ 后趋于 $\sum_t(f(t+x_1)-f(t))^2\le C d\min(1,x_1^2/d^2)$，且一致至多 $C d$，故可由 $\sum_x K_H(x)<\infty$ 控制收敛。对 $0\le t\le1/d$ 平均 $1-\cos(tx_1)$，所得下界为 $c\min(1,x_1^2/d^2)$。由[轴向谱](frequency.md)，$V_H(t)$ 在 $[0,\pi]$ 不减，这证明 (7)。

将 (4)–(7) 代入 (3) 即得 (1)。若 $s_{n-10d}\le A s_n$，取只依赖 $A,\beta$ 的固定大 $z$ 吸收第一项，得 $d V_H(1/d)\ge c_A s_n$。由[场强比较](lower.md)，$V_h(t)$ 随 $h$ 不减而 $V_h(t)/h^2$ 不增，故得 (2)。全部横向极限都在固定 $n,d$ 下取完，未把正场趋零与体积极限交换。
