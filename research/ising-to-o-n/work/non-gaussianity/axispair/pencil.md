# 两类场源同时限制首根的分裂

**研究推导，待复核。** 任意有限零场铁磁球面图，固定整数 $N\ge2$，允许确定半径。用实际实轴 $X,Y$，$z=(X+\mathrm iY)/\sqrt2$。对非负窗 $p,q$，将
$$
                     t\longmapsto Z(t p,q)
                         =\left\langle e^{t z_p+\bar z_q}\right\rangle
$$
的负实根的模倒数降序记作 $\gamma_j(p,q)$，空位补零。记 $\gamma=\gamma_1$。本页不需弱端或指定桥。关键是同一角场配分分别在独立荷源和实磁窗上有两种矩阵表示。若实磁窗的首根对正负两个方向给出的二维耦合过大，某个有号窗在实场上就会有配分零点。

## 结论

取 $0\le g,k\le f$，$\lambda=\gamma(f,f)>0,\ \mu=\gamma_2(f,f)$。存在绝对常数 $C$ 使
$$
 \boxed{\begin{aligned}
       \left|\sqrt{\gamma(g,g)}
                  -\frac{\gamma(g,f)}{\sqrt\lambda}\right|
               &\le C\sqrt\mu,\\
       \left|\gamma(g,k)
                  -\frac{\gamma(g,f)\gamma(k,f)}{\lambda}\right|
               &\le C\sqrt{\frac\mu\lambda}\,
                       \big(\gamma(g,f)+\gamma(k,f)\big)+C\mu .
 \end{aligned}}                                                     \tag{1}
$$
若 $\mu\ge\lambda/4$，只用[逐根单调 (4)](spike.md#由同轴恢复两轴)即得。下文设 $\mu<\lambda/4$。

## 两个矩阵

在[两荷稳定多项式逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)上算。取两向键权相同的逼近，因此交换两类源不变，且每个单项式配平。将常数项归一为一。略去逼近下标，先用该多项式自身的倒根 $\lambda,\mu$，取充分靠后使首根简单。它们趋向真实配分的两枚倒根。以下仅到排除实场零点时须区别逼近和原配分。

第一，沿一侧源有
$$
      Z(x g+y(f-g),f)=\det(I+x A+y B),\quad A,B\succeq0 ,
$$
见[首根的可加性比较 (5)](spike.md#由同轴恢复两轴)。记 $d_0$ 为 $\gamma(f+t g,f)$ 在 $t=0$ 的导数。$A+B$ 的最大本征值为 $\lambda$，单位本征向量记作 $u$，于是
$$
        d_0=u^\top A u,\qquad
                   d_0\le\gamma(g,f)\le d_0+\mu .                   \tag{2}
$$
上界将 $A^{1/2}$ 的列按 $u$ 及其正交补分开，在另一边作平方求和，正交补上 $A$ 的压缩至多为 $\mu I$。

第二，置 $v=xg+y(f-g)$，取实磁窗的特征多项式
$$
           Z(\mathrm i v,\mathrm i v)
               =\det\big(I+K (x D+y(I-D))\big),
                       \qquad K=K^\top,\quad 0\preceq D\preceq I .  \tag{3}
$$
这时不要求 $K$ 定号。确实左侧在 $x,y$ 上实稳定，偶性来自总荷配平。齐次化后沿最高次的正方向用[三元行列式表示](../fock/pencil.md#两块的谱)，使两个变量的系数阵之和为 $I$。两系数阵均半正定，由最高次齐次部在正象限无零点可见。再将可逆常数阵提出，取其逆为 $K$。

当 $x=y=t$，配平使左侧成为 $Z(-t^2 f,f)$。故 $K$ 有两枚简单本征值 $\rho,-\rho$，$\rho=\sqrt\lambda$，其余本征值的模至多 $r=\sqrt\mu$。将首两维列在前面，
$$
            K=\rho J\oplus K_0,\qquad
            J=\operatorname{diag}(1,-1),\qquad \|K_0\|\le r.
$$
$D$ 在首两维的压缩恰为
$$
                  D_{11}=\begin{pmatrix}d&c\\c&d\end{pmatrix},
                    \qquad d=d_0/\lambda,\quad |c|\le d.           \tag{4}
$$
事实上在 $f+t g$ 上，两枚有号本征值为 $\pm\sqrt{\gamma(f+t g,f+t g)}$，由 (3) 在 $K(I+t D)$ 上求导，导数分别是原本征值乘对应的 $D$ 对角元。又首根简单使 $\gamma$ 在 $(f,f)$ 附近的两个参数上解析，交换对称给对角线导数 $2d_0$，即得 (4)。

## 把对角元同时消去

取有号窗 $g-d f$，其磁场矩阵为 $K(D-d I)$。按首两维与其余维分块，此矩阵等于
$$
       \begin{pmatrix}
           \rho\begin{pmatrix}0&c\\-c&0\end{pmatrix}
                 &\rho J D_{12}\\
           K_0 D_{21}&K_0(D_{22}-d I)
       \end{pmatrix}.
$$
由 $D^2\preceq D$ 得 $\|D_{12}\|^2\le 2d$。下面证明沿任一逼近子列的数值极限，
$$
                          \rho^2 c^2\le C(\rho r d+r^2).            \tag{5}
$$
这里 $\rho,r$ 已取原配分值，$d,c$ 可取任一共同数值聚点。

若 (5) 对充分大绝对常数失败，沿该列充分靠后令 $b=\rho|c|>0$，则 $b>4r$，且 $b^2>32\rho r d$。考察以 $\mathrm i b$ 为心、半径 $b/2$ 的圆。在特征参数 $z$ 上先消去右下块，逆阵范数至多 $4/b$。两非对角块给左上块的校正至多 $8\rho r d/b<b/4$。未经校正的左上块为正规阵，在此圆上到谱的距离至少为 $b/2$。故将两非对角块从零连续放回的过程中圆上始终没有特征值。圆内恰有一枚，按重数计。

特征值关于虚轴对称，因为 (3) 在该有号窗上仍为实偶多项式。圆内唯一的这枚必为纯虚数 $\mathrm i b'$，其中 $b/2<b'<3b/2$。所以该逼近在 $v=(\mathrm i/b')(g-d f)$ 处的 (3) 为零。反设使 $b$ 沿该列有正底，取子列 $d,b'$ 收敛，便给真实配分的实场零点
$$
               \left\langle e^{-\sqrt2 X_{g-d f}/b'}\right\rangle=0 ,
$$
与正性矛盾。这里没有把多项式逼近在有号实场上的正性当作已知。

## 回到正窗

$\sqrt{\gamma(g,g)}$ 是 $D^{1/2} K D^{1/2}$ 的最大非负本征值，空表按零。去掉 $K_0$ 至多使它改变 $r$。余下的秩至多二，其两个可能非零的本征值为 $\pm\rho\sqrt{d^2-c^2}$，由 $J D_{11}$ 直接求得。因此过逼近极限后
$$
                \left|\sqrt{\gamma(g,g)}-\rho d\right|\le C r .
$$
确实 $\rho d\le r$ 时直接成立，否则 (5) 给 $\rho c^2/d\lesssim r$。用 (2) 即得 (1) 首行。

最后对 $g+k$ 使用首行，取 $2f$ 作包络。按[逐根比较及两项和 (4)–(5)](spike.md#由同轴恢复两轴)，
$$
 \begin{aligned}
     \gamma(g+k,f)&=\gamma(g,f)+\gamma(k,f)+O(\mu),\\
     \gamma(g+k,g+k)&=\gamma(g,g)+2\gamma(g,k)+\gamma(k,k)+O(\mu).
 \end{aligned}
$$
将三份开方比较各自平方，交叉项误差至多 $C\sqrt{\mu/\lambda}(\gamma(g,f)+\gamma(k,f))+C\mu$，相减即得 (1) 第二行。
