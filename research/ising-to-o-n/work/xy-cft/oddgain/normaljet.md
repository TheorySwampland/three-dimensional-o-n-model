# 平面磁词读出每一级偶法向磁后裔

**研究推导，待复核。** 取[平面磁词子空间](../operator/normal.md#平面磁词的径向子空间) $\mathcal P$，$\Pi=\{x_3=0\}$，$\vartheta$ 为该平面的空间反射。固定一份共形不动场。在磁径向空间，记 $M$ 为一枚实色磁场，$m=[M(0)]$，二点为 $|x-y|^{-2\Delta}$。则
$$
             \boxed{\qquad P_3^{2n}m\in\mathcal P
                               \qquad(n=0,1,\ldots).\qquad}        \tag{1}
$$
这些态在平面上任意有限个互离点插入、同其它平面磁点或已得有限能态共同准备仍在 $\mathcal P$。尤其对于单位球内任一张互离位置表，允许任意颜色 $M_j$，有
$$
       \boxed{\quad
          \left[\prod_j\{M_j(x_j)+M_j(\vartheta x_j)\}\right]
                                                       \in\mathcal P
            \quad}                                                  \tag{2}
$$
只须各次展开都互离。证明只用 $1/2<\Delta<1$、最低层为两色磁态、酉界、[平面上已得的应力分量](../operator/normal.md)及真应力 Ward。没有要求三维高初级避开 $\Delta$ 加整数的共振。

## 取可能丢失的法导数

零级在平面上。设已知 $2p$ 级，$0\le p<n$，$n\ge1$。记 $E_{\mathcal P}$ 为正交投影，
$$
            W=(1-E_{\mathcal P})P_3^{2n}m,\qquad
            \lambda=\frac{\|W\|^2}{(2n)!}.
$$
$\mathcal P$ 约化伸缩、平面正交及反射。切向升降算子在有限带上也保留 $\mathcal P$。事实上在严格内盘的平面词上作平移或特殊共形运动，变化后的点仍在平面。微分后逐带取投影即可，因带上作用有界且只移一个能级，见[截带生成元](../stress/radial.md#截能生成元)。由伴随也保留正交补。

所以 $W$ 的能量是 $\Delta+2n$，在平面 $O(2)$ 及 $\vartheta$ 下都不变。此外 $K_aW=0$，$a=1,2$，因为 $K_aP_3^{2n}m$ 是 $P_aP_3^{2n-2}m$ 的倍数，按归纳在 $\mathcal P$ 内。将 $W$ 作为径向外端，记号 $W(\infty)$ 用反演图，允许它不是三维初级。由平移的升降式，配对满足
$$
            \langle W(\infty)M(y)\rangle=\lambda\, y_3^{2n}.
                                                                    \tag{3}
$$
确实 $[M(y)]=e^{y\cdot P}m$ 在有限带可逐项读取，切向导数配对为零，法向 $2n$ 阶恰读出 $\|W\|^2$。

研究分离核
$$
       F_{ij}(x,y)=\langle W(\infty)T_{ij}(x)M(y)\rangle .
$$
有限位置可任取，先缩到单位球，再用齐次性。它对 $x,y$ 同时伸缩时次数为 $2n-3$。

## 共同的五次分母

写 $z=x-y$，以 $K_3$ 移去 $y$，则
$$
     F_{ij}(x,y)=
         \sum_{k=0}^{2n}\frac{y_3^k}{k!}
                    \langle K_3^k W,T_{ij}(z)M(0)\rangle .         \tag{4}
$$
更高阶降元为零，因为剩余能量已为负。第 $k$ 个矩阵元关于 $z$ 的齐次次数是 $m_k-3$，其中 $m_k=2n-k$。能量 $\Delta+m_k$ 的自旋至多 $m_k$。事实上正自旋母态给自旋 $j$ 时能量至少 $j+1$，标量母态须平移至少 $j$ 次，而最低非真空能量为 $\Delta$。自旋 $m_k$ 的部分只能来自磁塔。

将 $z/|z|$ 的方向按球谐展开，最高次数至多 $m_k+2$，因为一端张量自旋至多 $m_k$、另一端是应力的自旋二。空间中心反演使球谐次数与 $k$ 同奇偶。于是
$$
                  |z|^5 F_{ij}(x,y)=N_{ij}(x,y)                   \tag{5}
$$
是次数 $2n+2$ 的齐次多项式。具体地，第 $k$ 项乘 $|z|^5$ 后次数为 $m_k+2$，每个次数较低的球谐都补 $z^2=z\cdot z$ 的整数次幂。因而模多项式 $z^2$，只有各 $k$ 的最高球谐能贡献，即只有 $W$ 在磁塔的投影能贡献。其余三维初级即使共振也不改变该余类。

## 由磁三点确定最高项

令 $c_0=-3\Delta/(8\pi)$。下面的等号在多项式模 $z^2$ 意义下成立，
$$
         N_{ij}(x,y)\equiv
             c_0\, z_i z_j\,\lambda
               \int_0^1 (y_3+s z_3)^{2n}\,d\beta(s),\qquad
                \beta=\operatorname{Beta}(1/2,\Delta-1/2).        \tag{6}
$$
只在这里使用复零向量，亦可完全按多项式计算。

由上节，只需在 $W$ 的磁塔投影上证明。该层的配对均可由一枚远处同色磁点 $M(w)$ 在无穷远展开取有限阶系数而得，因为在反演图取 Taylor 系数正张成全部磁后裔。另一色与此三点配对为零。对同色用[应力三点公式](../stress/diagonal.md#非零性与-ward)，
$$
  \langle M(w)T_{ij}(x)M(y)\rangle
   = c_0 \frac{|w-y|^{1-2\Delta}}{|w-x|\,|z|}
         \operatorname{STF}_{ij}
             \left\{\left(\frac{z}{|z|^2}
                        -\frac{x-w}{|x-w|^2}\right)^{\otimes 2}\right\}.
$$
乘 $|z|^5$ 后，模 $z^2$ 只余
$$
                      c_0 z_i z_j\frac{|w-y|^{1-2\Delta}}{|w-x|}.
$$
依次取远点反演图的有限阶系数时每一项均为 $x,y$ 的多项式，故可直接模 $z^2$。再用
$$
       \frac{|w-y|^{1-2\Delta}}{|w-x|}
         \equiv\int_0^1 |w-(y+s z)|^{-2\Delta}\,d\beta(s)
                                                      \pmod{z^2}.
$$
确实在 $z^2=0$ 的级数里两边除去 $|w-y|^{-2\Delta}$，剩下 $(1-t)^{-1/2}$ 与 $(1-st)^{-\Delta}$ 的平均，$t=2(w-y)\cdot z/|w-y|^2$。逐次幂比较只需 $\int s^k d\beta=(1/2)_k/(\Delta)_k$。取回 $W$ 的线性组合，用 (3) 得 (6)。

## 平面上的两枚常数

令 $x=(x_1,x_2,0),\ r=|x|,\ y=u e_3$，以下 $a,b=1,2$。则
$$
    F_{ab}(x,u e_3)=u^{2n}
       \left\{\frac{c x_a x_b}{(r^2+u^2)^{5/2}}
                      +\frac{A\delta_{ab}}{(r^2+u^2)^{3/2}}\right\},
       \qquad
          c=c_0\lambda\,\frac{(\Delta-1/2)_{2n}}{(\Delta)_{2n}}.    \tag{7}
$$
确实 $F_{ab}$ 关于 $u$ 为偶。在 $u=0$ 处的每个 $2p<2n$ 阶导数为零，因为 $T_{ab}$ 和 $P_3^{2p}m$ 已在 $\mathcal P$，在平面分离点的乘积由[多槽准备](../operator/normal.md#平面磁词的径向子空间)也在 $\mathcal P$。故 $N_{ab}$ 被 $u^{2n}$ 整除。次数只余二，平面正交协变给 $x_a x_b$、$r^2\delta_{ab}$ 和 $u^2\delta_{ab}$。用 (6) 模 $r^2+u^2$ 比较，前一项的系数恰为 (7) 的 $c$，后两项只能给 $\delta_{ab}(r^2+u^2)$ 的倍数。由迹零，
$$
    F_{33}(x,u e_3)=-u^{2n}
        \left\{\frac{c r^2}{(r^2+u^2)^{5/2}}
                         +\frac{2A}{(r^2+u^2)^{3/2}}\right\}.      \tag{8}
$$

## 平移和特殊共形给出相反的号

取 $u>0$。将 $v$ 分别取为 $e_3$ 和 $2x_3 x-|x|^2 e_3$，令 $\sigma_v=\operatorname{div}v/3$。在上半球 $|x|<R,\ x_3>0$，对 $y=\pm u e_3$ 分别取 $F_{ij}v_j$ 的向外通量。按[应力的局部共形 Ward](../pairball/exterior.md#一枚物理标量的欧氏-ward)，右边在 $y=u e_3$ 时为
$$
       -\{v(y)\cdot\nabla_y+\Delta\sigma_v(y)\}\lambda y_3^{2n} ,
$$
在 $y=-u e_3$ 时为零。可先在 $M(y)$ 旁取小球，其外用零散度。$W$ 只是固定的外测，不对它施加初级变换。也可用上节的磁后裔及各其它塔的径向外测，以正隙逼近逐个作 Ward 配对。

两个半球等式相加，取 $R\to\infty$ 展开的常数项。外半球面贡献的常数之和为零。确实 $v$ 次数为 $b=0,2$ 时，外面通量是 $R^{2n-1+b}$ 乘关于 $u/R$ 的解析函数，两种号相加只剩偶次幂，而 $2n-1+b$ 为奇数。底盘的外法向为 $-e_3$，速度在该盘为 $e_3$ 或 $-r^2 e_3$，(8) 在两种号相同。于是
$$
 \begin{aligned}
      \int_{\mathbb R^2} F_{33}(x,u e_3)\,d^2x
                                      &=n\lambda u^{2n-1},\\
     \operatorname{fp}_{R\to\infty}
       \int_{|x|<R}(-r^2)F_{33}(x,u e_3)\,d^2x
                                      &=(n+\Delta)\lambda u^{2n+1}.
 \end{aligned}                                                       \tag{9}
$$
这里 $\operatorname{fp}$ 只指常数项。第一项普通收敛，第二项仅有线性发散。

以 $r=u t$ 代入 (8)。第一行两积分的径向量为 $2/3,1$，第二行的两个有限部为
$$
       \operatorname{fp}\int_0^\infty
             \frac{t^5\,dt}{(1+t^2)^{5/2}}=-\frac83,\qquad
       \operatorname{fp}\int_0^\infty
             \frac{t^3\,dt}{(1+t^2)^{3/2}}=-2 ,
$$
均可令 $v=\sqrt{1+t^2}$ 直接积分。因此 (9) 等价于
$$
       -4\pi c/3-4\pi A=n\lambda,\qquad
       -16\pi c/3-8\pi A=(n+\Delta)\lambda .
$$
消去 $A$ 得 $c=3(n-\Delta)\lambda/(8\pi)$。若 $\lambda>0$，因 $n\ge1>\Delta$，此式严格正，而 (7) 严格负。故 $\lambda=0$，即 $W=0$。归纳得到 (1)。

## 同时读多枚偶化磁点

一切给定有限阶法导数的平面乘积已由[多槽准备](../operator/normal.md#平面磁词的径向子空间)取得。取不同的切向投影，令各点独立地沿法向移开一点。径向向量关于这批位移解析，见[球内向量](../copy/fusion.md#球内向量)，亦可直接对反射平方用分离磁点核。每点加上反射像后，所有 Taylor 系数中只余每一腿都是偶法向导数的项，全在闭空间 $\mathcal P$ 中。故 (2) 先在盘面附近成立，再沿各法向同时缩放的线段解析延拓。若原先有切向投影相同但所有展开都互离的点表，先扰动切向位置，最后按分离核的径向连续性复原。得到 (2)。
