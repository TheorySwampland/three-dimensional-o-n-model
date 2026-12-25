# 反号损失直接控制全部两组混合响应

研究推导，待复核。在[带正交实场的 Lee–Yang 图](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)中，给一根实轴 $X$ 上的场分两组 $A,D$。把第二组改为负号，所得对数损失即使很小，也控制两组任意方向上的混合导数。控制不需要场强对数。关键是在两个复变量上反射其中一个，利用反射后零点给出的半正定测度矩阵。

## 结论

各点自旋为 $(X_i,V_i)$，$V_i\in\mathbb R^{N-1}$，整数 $N\ge2$。允许一般有限图，边作用为 $J_{ij}X_iX_j+V_i^{\mathsf T}L_{ij}V_j$，其中 $J_{ij}\ge\|L_{ij}\|_{\rm op}$，另可带 $-V_i^{\mathsf T}M_iV_i,\ M_i\succeq0$ 的单点项。记 $Z(h,k)$ 为加入 $\sum_i(h_iX_i+k_i\cdot V_i)$ 的配分。取 $A,D\ge0$、$k$ 任意实表，写
$$
          a=\log Z(A+D,k)-\log Z(A-D,k)\ge0.
$$
允许 $A,D$ 支撑重合。对指数中任意两个复线性插入 $U=\sum_i(u_iX_i+u'_i\cdot V_i)$ 和 $W=\sum_i(w_iX_i+w'_i\cdot V_i)$，要求逐点
$$
        |u_i|+\|u'_i\|\le A_i,\qquad |w_i|+\|w'_i\|\le D_i .
$$
下式期望在实场 $(A+D,k)$ 中取。$F(z,w)=\log\langle\exp(zU+wW)\rangle$ 在单位双圆盘上有全纯分支，$F(0,0)=0$。有
$$
  \boxed{\qquad
     \sup_{|z|,|w|\le r}|\partial_z\partial_w F(z,w)|
                       \le C_r a\qquad(0<r<1).
       \qquad}                                                       \tag{1}
$$
所以两组混合的协方差绝对值至多是 $C a$。若有 $p$ 个第一组插入与 $q$ 个第二组插入，各自满足所在组的逐点上界，$p,q\ge1$，联合累积量的模至多是 $C^{p+q}p!q!\,a$。的确可以先在每组内取带任意单位复相位的算术平均，用 (1) 和 Cauchy 估计两组各自重复的情形，再在全部相位上取每个插入都用一次的系数，代价不超过 $p^p q^q/(p!q!)$。

这允许极不齐次的纵场和任意混号的横场。给某些点加 $-T\|V_i\|^2$ 再送 $T$ 到无穷，便包括[额外的第一色 Ising 点](../interface/terminal.md)。在两组都没有接入的点上，不需要假设横场有任何一致界。

## 反射比较

在统一的复坐标中用 $x_i=(\mathrm i h_i,k_i)$，正锥指每个点都满足 $\operatorname{Im}x_{i0}>|\operatorname{Im}x'_i|$。先令 $A,D$ 处处严格正。将 $x$ 写成 $x^0+b(z)+c(w)$。其中 $x^0=(0,k)$ 实，$b$ 对应 $(A+zu,zu')$，$c$ 对应 $(D+ww_\bullet,ww'_\bullet)$，这里 $w_\bullet$ 是场表。则两张表 $b,c$ 在各自单位盘内落在正锥。记 $P$ 为配分在 $x$ 下的函数。

由[球面 Lee–Yang 逼近](../../../ising-to-o-n/work/continuity/cone-source.md)，$P$ 由在正锥中无零点的多项式局部一致逼近，自身也在那里无零点。对每对参数有
$$
       |P(x^0+\overline{b(z)}+c(w))|
                      \le |P(x^0+b(z)+c(w))|.                       \tag{2}
$$
事实上先把多项式限制在 $x^0+\operatorname{Re} b(z)+t\operatorname{Im} b(z)+c(w)$。根只能在闭下半平面，比较 $t=-\mathrm i$ 与 $\mathrm i$ 的各个根距离即可，再取极限。原积分在 $x$ 下为实系数，因为 $X$ 的总次数必须为偶数。因此也可将 (2) 左边的共轭改放到 $c$。取 $z=w=0$ 时，对数差即为 $a$。

## 有零点时仍能取混合导数

写
$$
       G(z,w)=\log|P(x^0+b(z)+c(w))|,\qquad
       H(z,w)=\log|P(x^0+\overline{b(z)}+c(w))|,\qquad g=G-H .
$$
$G$ 是全纯函数的实部，$H$ 在 $(\bar z,w)$ 中是全纯函数模的对数。后者在原点有限。故 $g\ge0$ 且分别超调和。使用两次平均值不等式，对于任意 $s<1$，
$$
                \int_{|z|,|w|<s} g\,d^2z\,d^2w\le\pi^2s^4 a .
                                                                    \tag{3}
$$
下面的导数按分布取。因 $H$ 在 $(\bar z,w)$ 中多重次调和，有
$$
       2|\partial_z\partial_w H|
            \le\partial_{\bar z}\partial_z H+\partial_w\partial_{\bar w} H
            =-\tfrac14(\Delta_z+\Delta_w)g.                        \tag{4}
$$
这里左边是复测度的全变差。可直接将 $H=\log|Q|$ 换成 $\tfrac12\log(|Q|^2+\epsilon)$ 后微分，得到半正定 Hermite 矩阵，两个对角之和控制两倍非对角元的模。送 $\epsilon\downarrow0$ 即得 (4)。局部可积性也由 (3) 得到。

固定 $r<s<1$。在 $|z_0|,|w_0|\le r$ 处用两个以该点为心的光滑径向概率密度的乘积 $\phi$，各半径小于 $(s-r)/2$，二阶导数界只依赖 $s-r$。因 $2\partial_z\partial_w G=\partial_z\partial_w F$ 全纯，在该点的值等于对 $\phi$ 的平均。拆成 $g$ 和 $H$，用 (4) 后把其余导数移到 $\phi$，得到
$$
       |F_{zw}(z_0,w_0)|
        \le 2\int g|\partial_z\partial_w\phi|
               +\tfrac14\int g|(\Delta_z+\Delta_w)\phi|
        \le C_{r,s}a .
$$
取 $s=(1+r)/2$ 即是 (1)。在有零场的位置可先给两组各增加小的正场。双圆盘内无零点性用 Hurwitz 与原点正值保留，混合导数也局部一致收敛。

## 四组场

在[四组场](../interface/cone-source.md)的全正赋值下，记 $Y_A=\sum_i A_i Y_i$ 等。则
$$
      |\operatorname{Cov}(Y_A,Y_D)|+
      |\operatorname{Cov}(X_B,X_C)|\le C(a+b).                       \tag{5}
$$
这里也允许两对中的分量分别任意替换，第一对用 $X$ 正场反号，第二对用 $Y$ 正场反号。结论在全正点附近每一对的两个源上沿任意允许复扰动一致成立。它尚不涉及一个来自 $A$、另一个来自 $C$ 的插入。
