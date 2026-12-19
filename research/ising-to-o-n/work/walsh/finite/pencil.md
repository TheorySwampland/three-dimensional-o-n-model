# 有符号纵向背景下的中心化压强界

## 结论

考虑有限铁磁 XY 图，$s_i=(X_i,Y_i)$ 是单位圆自旋，先验为独立 Haar 概率。纵向背景 $h=(h_i)$ 可以是**任意实向量**。记其下期望为 $\langle\cdot\rangle_h$，横向核为 $K_h(i,j)=\langle Y_iY_j\rangle_h$，纵向均值为 $m_i(h)=\langle X_i\rangle_h$。取任意 $v\ge0$，$X_v=\sum_i v_iX_i$，$Y_v=\sum_i v_iY_i$。则对任意实 $s,t$，
$$
 \boxed{\quad
 \log\left\langle \exp\!\left[s(X_v-v^{\mathsf T}m(h))+tY_v\right]\right\rangle_h
 \le \frac{s^2+t^2}{2}\,v^{\mathsf T}K_h v .
 \quad}                                                         \tag{1}
$$
若只用纵向扰动，则对任意有符号 $b\in\mathbb R^V$，
$$
 \boxed{\quad
 \log\frac{Z(h+b)}{Z(h)}
 \le b^{\mathsf T}m(h)+\tfrac12|b|^{\mathsf T}K_h|b| .
 \quad}                                                         \tag{2}
$$
$|b|$ 为逐点绝对值。特别是在正背景上施加非正补偿 $-v$，可用背景本身的横向核，因而也可由零场核放大。这里不要求补偿后的场保留符号。

还有零点比较。设 $L_\theta=\cos\theta\,X_v+\sin\theta\,Y_v$，$\alpha_j$ 为 $z\mapsto\langle e^{z L_\theta}\rangle_h$ 的复零点，按重数计算。则
$$
 \sum_j|\alpha_j|^{-2}\le v^{\mathsf T}K_hv,\qquad
 |\kappa_{2r,h}(L_\theta)|\le
 (-1)^{r+1}\kappa_{2r,h}(Y_v),\qquad r\ge1 .                      \tag{3}
$$
对 $X_b$ 同样成立，右端取 $v=|b|$。这些是单方向结论，不要求不同扰动具有同一个行列式表示。

## 荷变量与二元实稳定性

使用多项式逼近以避免对无限维行列式作假设。给场项写为
$$
 \frac12\sum_i(p_i e^{\mathrm i\theta_i}+q_i e^{-\mathrm i\theta_i}).
$$
原背景取 $p=q=h$。令 $\mathcal Z_n(p,q)$ 是[带荷源的 Lee–Yang 逼近](../../lee/response.md#单点谱表示)，即单点取
$\prod_{k=1}^n(1+p_i q_i/j_{0,k}^2)$，再对各边作用
$\exp(2J_{ij}(\partial_{p_i}\partial_{q_j}+\partial_{q_i}\partial_{p_j}))$。
这里 $j_{0,k}$ 是零阶 Bessel 函数 $J_0$ 的正零点。该逼近具有实系数，所有荷变量实部严格为正时无零点，且各单项式的两类荷总次数相等。配分函数与各固定阶导数在复紧集上一致收敛。特别对任意实 $h$，充分大 $n$ 有 $\mathcal Z_n(h,h)>0$。

更一般地取 $v^+,v^-\ge0$，置 $v=v^++v^-$，$b=v^+-v^-$。定义
$$
 F_n(a,c)=
 \frac{\mathcal Z_n(h+a v^++c v^-,\ h-c v^+-a v^-)}
      {\mathcal Z_n(h,h)} .
$$
这是二元实稳定多项式，即当 $\operatorname{Im} a,\operatorname{Im} c>0$ 时无零点。确实，若 $v_i>0$ 在每点成立，则第一组变量的虚部严格为正，第二组严格为负。把第一组乘 $-\mathrm i$、第二组乘 $\mathrm i$ 不改多项式值，却使两组的实部均严格为正。允许零分量时先作正逼近再用 Hurwitz，$F_n(0,0)=1$ 排除恒零。此步骤未使用背景 $h$ 的符号。

取 $a=c=z$ 时，极限是 $\langle e^{\mathrm i zY_v}\rangle_h$。取 $a=z,c=-z$ 时，极限是 $\langle e^{zX_b}\rangle_h$。若 $v^-=0$，更一般地取
$a=e^{-\mathrm i\theta}z,\ c=-e^{\mathrm i\theta}z$，极限恰为 $\langle e^{z L_\theta}\rangle_h$。一般 $v^\pm$ 时同一代入给 $\cos\theta\,X_b+\sin\theta\,Y_v$，故 (1) 还允许纵向系数单独换号，甚至可取任意 $|b_i|\le v_i$。

## 对称行列式与收缩

由 [Borcea 与 Brändén 的二元实稳定行列式定理，Theorem 1.13](https://arxiv.org/pdf/math/0606360#page=7)，存在同阶实对称矩阵 $A,B,C$，其中 $A,B$ 半正定，使
$$
 F_n(a,c)=\frac{\det(C+a A+c B)}{\det C}.
$$
常数项非零保证 $C$ 可逆，不要求 $C$ 正定。以下暂略矩阵对 $n$ 的依赖。令
$$
 P=A+B,\qquad D=P^{1/2}C^{-1}P^{1/2},\qquad
 Q=P^{-1/2}(A-B)P^{-1/2}
$$
其中逆根只在 $P$ 的像空间取，在核上置零。由 $-P\preceq A-B\preceq P$ 有 $Q$ 为自伴收缩，$P^{1/2} Q P^{1/2}=A-B$。因而
$$
 U_\theta=\cos\theta\,Q-\mathrm i\sin\theta\,\operatorname{Id}
$$
也是收缩。由 $\det(I+AB)=\det(I+BA)$，
$$
 F_n(z,z)=\det(I+z D),\qquad
 F_n(e^{-\mathrm i\theta}z,-e^{\mathrm i\theta}z)=\det(I+z D U_\theta).
                                                                    \tag{4}
$$
注意 $D$ 是实对称矩阵，而 $D U_\theta$ 一般不是正规矩阵。记后者的特征值为 $\lambda_j$。酉 Schur 三角化后保留对角项即有
$$
 \sum_j|\lambda_j|^2
 \le \|D U_\theta\|_{\rm HS}^2
 \le \operatorname{Tr}D^2
 =-\left.\frac{d^2}{dz^2}\log F_n(z,z)\right|_{z=0}
 \longrightarrow v^{\mathsf T}K_hv .                              \tag{5}
$$
由 $\log|1+w|\le\operatorname{Re}w+|w|^2/2$ 对 (4) 右式各因子求和。一次项是沿此直线的对数一阶导数的实部，极限在实方向为 $\cos\theta\,b^{\mathsf T}m(h)$。取极限得到任意实 $s,t$ 的加强式
$$
 \log\langle e^{s(X_b-b^{\mathsf T}m(h))+t Y_v}\rangle_h
 \le \tfrac12(s^2+t^2)v^{\mathsf T}K_hv,\qquad |b_i|\le v_i .
                                                                    \tag{6}
$$
其中 $s=r\cos\theta,t=r\sin\theta$。这包括 (1)、(2)。

(4) 的非零特征值是零点的负倒数。对边界不经过极限零点的任一有界圆盘，用一致收敛和零点计数将 (5) 传到该盘内，再扩盘得到 (3) 第一式。又由 Schatten Hölder 不等式，
$$
 |\operatorname{Tr}(D U_\theta)^{2r}|
 \le \|D U_\theta\|_{2r}^{2r}\le\operatorname{Tr}D^{2r}.
$$
对 (4) 取对数比较 $2r$ 阶导数，注意横向直线带有 $\mathrm i^{2r}=(-1)^r$，即得 (3) 第二式。

## 补偿的下界

任取 $h\ge0$ 和顶点集 $F$，记 $P(h)=\log(Z(h)/Z(0))$，
$$
 \mathcal C_F(h)=P(h)-\inf_{v\ge0,\ \operatorname{supp} v\subset F}P(h-v).
$$
由 (2) 沿每条非负射线优化，得到
$$
 \mathcal C_F(h)\ \ge\
 \tfrac12\sup_{\substack{v\ge0,\ \operatorname{supp}v\subset F\\v\ne0}}
 \frac{(v^{\mathsf T}m(h))^2}{v^{\mathsf T}K_hv}.                 \tag{7}
$$
它和[补偿总价的上界](opposite.md#分隔面的总价)可合用。若 $F$ 只含分隔两源的单点，则由[单点扭转上界](site.md)有
$T(u,v)\le(5/8)\mathcal C_F(u+v)$。对于一般分隔面，(7) 只给出一个确定二次型，不能直接把[条件 Ising 补偿](separator.md)中期望内的随机最优值换成此上确界。

## 双向压强与逐阶矩

同一表示还给一个不作二次放大的比较。仍取 $|b|\le v$，$L=s X_b+tY_v$，$r^2=s^2+t^2$。则
$$
 \boxed{\quad
 \langle e^L\rangle_h\langle e^{-L}\rangle_h
 \le \langle e^{rY_v}\rangle_h^2 .
 \quad}                                                         \tag{8}
$$
左侧第二因子也可把 $-tY_v$ 换成 $tY_v$。若加撇表示同背景的独立副本，则对每个整数 $k\ge1$，
$$
 \left\langle(L-L')^{2k}\right\rangle_h
 \le r^{2k}\left\langle(Y_v-Y'_v)^{2k}\right\rangle_h .             \tag{9}
$$

证明在 (4) 中记 $B_*=D U_\theta$，左右两边的对称乘积沿参数 $z$ 分别对应
$$
 \det(I-z^2 B_*^2),\qquad \det(I+z^2D^2).
$$
对第一多项式的 $2k$ 次系数取绝对值，至多为
$\sum_{|J|=k}\prod_{j\in J}|\lambda_j|^2$。把 $B_*$ 酉三角化，所有 $k$ 阶主子式的模方之和即该量，不超过所有 $k$ 阶子式的模方之和。由 Cauchy–Binet，后者等于 $\det(I+z^2 B_* B_*^*)$ 的 $2k$ 次系数。因 $B_* B_*^*\preceq D^2$，按特征值逐个比较给出所需系数支配。取极限即得 (9)，再对非负级数求和得 (8)。

在 $h\ge0$ 时还可用两分量幅度的正关联。给定 $|Y_i|$ 后，$\langle e^{h\cdot X}\rangle$ 和 $\langle e^{r Y_v}\rangle$ 的条件值分别是坐标不增和不减的函数，两组符号条件独立，故
$\langle e^{rY_v}\rangle_h\le Z(rv)/Z(0)$。取 $s=1,t=0,v=|b|$，得到
$$
 Z(h+b)Z(h-b)\le Z(h)^2\left(\frac{Z(|b|)}{Z(0)}\right)^2 .        \tag{10}
$$

若 $F=\{x\}$ 分隔非负源 $u,v$ 且避开两者，则 (7) 及[两源角度比较](../../lee/phase/angle.md)进而给
$$
 P(u+v)-P(u)-P(v)
 \le 2\log(2)\,T(u,v)
 \le \frac{5\log2}{4}\,\mathcal C_F(u+v)
 \le \mathcal C_F(u+v).
$$
这在单分隔点上给出分隔面补偿的压强结论。

## 一个带方向的 Ward 型微分界

仍在任意实背景 $h$ 下，$|b|\le v$。记 $K=\operatorname{Var}_h(Y_v)$、$C_b=\operatorname{Var}_h(X_b)$，$\partial_b$ 是将背景改为 $h+q b$ 后对 $q$ 在零处的导数。则
$$
 \boxed{\qquad
 |\partial_b K|^2
 \le \frac{K-C_b}{3}\,\big[-\kappa_{4,h}(Y_v)\big] .
 \qquad}                                                         \tag{11}
$$
当 $h=t v,\ b=v$ 时为等式。特别地，横向四阶缺口或方差之差很小时，横向核在这些纵向方向上的变化受到抑制。

证明用 (4) 中同一对 $v^\pm=(v\pm b)/2$。把纵向和纯虚横向两个变量同时保留，则
$$
 F_n(q+z,-q+z)=\det(I+D(q Q+z I)).
$$
对 $\log F_n$ 取相应导数，$K,C_b,\partial_b K,-\kappa_{4,h}(Y_v)$ 依次是下列量的极限，
$$
 \operatorname{Tr}D^2,\quad
 -\operatorname{Tr}[(DQ)^2],\quad
 -\operatorname{Tr}[(DQ+QD)D^2],\quad
 6\operatorname{Tr}D^4 .
$$
由于 $Q$ 为自伴收缩，
$$
 \|DQ+QD\|_{\rm HS}^2
 =2\operatorname{Tr}(D^2Q^2)+2\operatorname{Tr}[(DQ)^2]
 \le 2\operatorname{Tr}D^2+2\operatorname{Tr}[(DQ)^2].
$$
对第三个迹与 $D^2$ 用 Cauchy–Schwarz，取极限得 (11)。在 $h=t v$，$b=v$，由整体旋转有 $\langle X_v\rangle_{tv}=tK$，以及
$$
 C_b=K+t\partial_v K,\qquad
 \kappa_{4,tv}(Y_v)=3(\partial_v K)/t\qquad(t\ne0).
$$
后式也可将 $\log Z((t v)\, e_1+(s v)\, e_2)$ 写成沿 $\sqrt{t^2+s^2}\,v$ 的纵向压强作四阶展开。代入即取等，$t=0$ 用连续性。

由 $\langle Y_v^4\rangle_h\ge K^2$，有 $-\kappa_{4,h}(Y_v)\le 2K^2$。因此对 $v\ne0$，(11) 还给
$$
 \left|\frac1{\sqrt{v^{\mathsf T}K_{h+b}v}}
             -\frac1{\sqrt{v^{\mathsf T}K_hv}}\right|
 \le \frac1{\sqrt6}\qquad (|b_i|\le v_i).                         \tag{12}
$$
只须沿 $h+q b$ 对 $K^{-1/2}$ 积分，横向方差由有限图的满支撑严格为正。该结论比较同一非负测试在两个任意实背景的读数，并未把任意带符号测试的方差与零场逐点比较。

## 两个分量分别变号

给定所有横向幅度和纵向符号后，横向符号仍服从零场铁磁 Ising。因此 $|w_i|\le v_i$ 时，对每个 $k\ge0$ 有条件期望比较
$$
 \mathbb E[Y_w^{2k}\mid X]\le\mathbb E[Y_v^{2k}\mid X],
$$
由偶次展开和 Griffiths 非负性，奇次则均为零。这不受 $h$ 的符号影响。因此 (6) 左端的 $Y_v$ 可替换为任意 $Y_w$，只需 $|b|,|w|\le v$。同样，(9) 左端可改用 $L=sX_b+tY_w$，先给定两份的纵向坐标，再展开横向差的偶次矩即可。随之 (8) 也作同样推广。这里未把有符号横向权用到 (3)、(11) 的右侧。

例如有一组方向不必平行的实向量增量 $d_i=(b_i,c_i)$，置 $a_i=|d_i|$。取 $s=t=1$，得到
$$
 \log\left\langle
 e^{\sum_i d_i\cdot(s_i-\langle s_i\rangle_h)}
 \right\rangle_h \le a^{\mathsf T}K_h a .
$$
同一方向时 (1) 的右端有更小的常数 $1/2$。

## 绝对值的必要性

式 (2) 的右端一般不能把 $|b|$ 改为 $b$。取两点一条边，耦合 $J>0$，零背景，$b=(1,-1)$。两角差 $\delta\in[-\pi,\pi]$ 密度正比于 $e^{J\cos\delta}$。平均共同转角有
$$
 \langle X_b^2\rangle_0=\mathbb E(1-\cos\delta),\qquad
 \langle X_b^4\rangle_0=\tfrac32\,\mathbb E(1-\cos\delta)^2 .
$$
当 $J\to\infty$，$\sqrt J\,\delta$ 依矩收敛至标准正态。这由 $1-\cos\delta\ge2\delta^2/\pi^2$ 和换元后的支配收敛直接得到。故
$$
 J^2\kappa_{4,0}(X_b)\longrightarrow
 \tfrac32\cdot\tfrac34-3\cdot\tfrac14=\tfrac38>0.
$$
而 $b^{\mathsf T}K_0 b=\langle X_b^2\rangle_0$。在上述方向乘小实参数，正四次项就会违反去掉绝对值的二次上界。
