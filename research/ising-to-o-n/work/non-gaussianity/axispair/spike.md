# 额外首根的两腿必须由背景二点逐对支付

**研究推导，待复核。** 任意有限零场铁磁球面图，整数 $N\ge2$，允许确定半径，实轴 $X,Y$ 已含实际半径。这里用 $z=(X+\mathrm iY)/\sqrt2$，故 $V(h,k)=\langle X_hX_k\rangle=\langle z_h\bar z_k\rangle$。本页比较一列图上实角的曲率。所得限制用于[真实桥的全部前缀](prefix.md)，不要求初图两色负关联。

## 两个方向上的结论

取两枚非负窗 $h,k$，可随图改变。假设对其任意固定实线性组合 $g$，在相同序列上
$$
        \left\langle e^{X_g}\right\rangle
               \longrightarrow e^{B(g,g)/2}
                     \big(1+a\,L(g)^2/2\big).                       \tag{1}
$$
$B$ 为有限对称半正定型，$L$ 为实线性泛函，$L(h),L(k),a\ge0$。则
$$
             \boxed{\qquad a L(h)L(k)\le16 B(h,k).\qquad}           \tag{2}
$$
[两枚正平方的判据 (4)](../largefield/boost.md#平面平方的判据) 已有绝对常数界，假设两轴配分取同一形状。这里给显式常数，不必另设两根轴的联合分布收敛。通常由特征函数非负密度得到 $aL(g)^2\le(2/N)B(g,g)$，见[首根方向 (3)](../spur/direction.md#结论)。即使 $B(h,h),B(k,k)$ 很大，(2) 也只支付交叉量。

## 由同轴恢复两轴

记 $Z(p,q)=\langle e^{z_p+\bar z_q}\rangle$。下面证明在复紧集上一致有
$$
          Z(p,q)\longrightarrow
                 e^{B(p,q)}\big(1+a L(p)L(q)\big)                   \tag{3}
$$
其中 $p,q$ 是 $h,k$ 的复线性组合，右边双线性延拓。假如已知 (3)，可直接跳到下一节。

在有限图上，$Z(t p,q)$ 对 $p,q\ge0$ 有[负实根乘积](../duplicate/interpolate.md#同一对窗的无碰撞概率)。把模倒数降序记作 $\gamma_j(p,q)$，没有的位置补零。若 $p,q\le u=h+k$，则
$$
            \gamma_j(p,q)\le\gamma_j(u,u)
                    \quad\text{对每个 }j .                          \tag{4}
$$
只须增加第一组源，另一组交换后相同。在[稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)上，$Z(xp+y(u-p),q)$ 是非负系数的二元实稳定多项式，常数项取一。因此可写为 $\det(I+xH+yK)$，其中 $H,K$ 实对称半正定。这里用[三元行列式表示](../fock/pencil.md#两块的谱)于齐次化，沿 $x=y=1$ 的最高次方向取定号，允许次数为零。因 $Z(tu,q)$ 只有负根，行列式的常数阵也正定，再作合同归一。故 (4) 的第一组比较就是 $H\preceq H+K$ 的逐个特征值比较。取逼近极限用紧集收敛及 Hurwitz。并且
$$
       \gamma_1(h,q)+\gamma_1(k,q)-\gamma_2(u,q)
              \le\gamma_1(u,q)\le\gamma_1(h,q)+\gamma_1(k,q).
                                                                    \tag{5}
$$
下界在两张矩阵的首特征向量张成的至多二维空间上求迹。对任意两枚非负窗之和也一样。

由 (1) 用 $g=\sqrt{2t}\,u$，$Z(t u,u)\to e^{t B(u,u)}(1+t a L(u)^2)$，先对 $t\ge0$，再用系数非负和实轴有界性传至复紧集。因此 $\gamma_2(u,u)\to0$。对任意固定非负组合 $p,q$ 可用常数倍 $u$ 放大，故第二枚及以后倒根的平方和趋零，因为一次和至多为有界的 $V(p,q)$。这个有界性和极限 $V(p,q)\to B(p,q)+a L(p)L(q)$ 由同轴式在零点求导后极化得到。

按 (5) 及非负齐次性，第一倒根在两组中分别渐近可加。交换两组不变，所以由三份对角量 $h,h$、$k,k$、$h+k,h+k$ 已经确定
$$
                     \gamma_1(p,q)\to a L(p)L(q).
$$
其余全部因子的对数在固定紧集上可换为一次项，误差由倒根平方和支付，因而有 (3) 的非负实版本。$Z$ 的非负系数使其在复紧集上一致有界，实开集唯一确定正规族的极限，得到 (3)。

## 实角二阶导数

把非负实场腿分为两组，在 $X$ 轴上的强度表分别为 $c,d$，允许两表支撑重合。第二组转到 $\theta$，置
$$
       D(\theta)=-\log
        \frac{\langle e^{X_c+\cos\theta X_d+\sin\theta Y_d}\rangle}
             {\langle e^{X_{c+d}}\rangle}.
$$
在 $0<\theta\le\pi$ 有
$$
           \boxed{\qquad
                 D''(\theta)\le\frac{D(\theta)}{1-\cos\theta}.
                \qquad}                                            \tag{6}
$$
沿用[实角一阶界](../harmonic/aperture.md#实角代价的一阶界)的条件圆周论证，保留二阶导数。给定平面外坐标，记相应负对数比为 $D_\lambda$，$V_\lambda=D_\lambda''(0)$。由[对向扭转的平方和式](../../walsh/finite/opposite.md#任意相位)有 $D_\lambda''(\theta)\le V_\lambda$，又由[两端全角范围 (4)](../../walsh/finite/opposite.md#两端全角范围)有 $D_\lambda(\theta)\ge(1-\cos\theta)V_\lambda$。第二式也可用[角场界 (1)](../../../../phase-diagram/work/rootwave/phasefield.md#结论)。若 $\nu$ 为零角含场律下的平面外边缘，$d\nu_\theta=e^{D(\theta)-D_\lambda(\theta)} d\nu$，则
$$
    D''(\theta)=\nu_\theta D_\lambda''(\theta)
                        -\operatorname{Var}_{\nu_\theta}D_\lambda'(\theta),
       \qquad
       \nu_\theta D_\lambda(\theta)\le D(\theta)
$$
最后一项是相对熵非负。合并即得 (6)。只在有限图求导，取极限可沿实角局部的配分函数及其前两阶导数收敛传递。

## 反向场附近的选择

$B(h,k)\ge0$，因为在 (3) 的非负方向上 $Z(t h,k)\ge1$ 对所有 $t\ge0$ 成立。以下设 $a L(h)L(k)>0$。取两组场腿 $c=t h/L(h),\ d=t k/L(k)$，写 $b=B(h,k)/(L(h)L(k))$。先固定 $t>0$，由 (3) 取极限，(6) 仍成立，且
$$
     D_t(\theta)=b t^2(1-\cos\theta)
                +\log\frac{1+2a t^2}{1+a t^2(1+\cos\theta)} .
$$
确实正负源分别为 $(c+e^{-\mathrm i\theta}d)/\sqrt2$ 和其共轭。取 $\theta_t=\pi-\sqrt{6/a}/t$。先对 $\theta$ 微分，再送 $t\to\infty$，
$$
   \frac{D_t''(\theta_t)}{t^2}\longrightarrow
      -b-\frac a4+\frac{6a}{16}=-b+\frac a8,\qquad
   \frac{D_t(\theta_t)}{t^2(1-\cos\theta_t)}\longrightarrow b .
$$
代入 (6) 得 $a\le16 b$，即 (2)。这里用到任意大但固定的实场，未交换两个极限。
