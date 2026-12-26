# 两半盒互补荷源的非线性增压

研究推导，待复核。三维最近邻单位球面，任意固定有限 $N\ge2$。取二次幂边长 $L$ 的偶周期立方盒，$V=L^3$。记 $\zeta=X+\mathrm iY$，$X,Y$ 为两个正交内坐标。第一格轴按 $0,\ldots,L-1$ 编号，前半盒记 $+$，后半记 $-$，半盒符号为 $\sigma$。$\beta$ 在有序集任一紧区间，$m=m_*(\beta)$，$\rho$ 为体刚度。

## 结论

对 $a,b\ge0$，记
$$
  Z_L(a,b)=\left\langle\exp\left\{
   L^{-2}\left[\sum_{+}(a\zeta_x+b\bar\zeta_x)
                  +\sum_{-}(b\zeta_x+a\bar\zeta_x)\right]
                              \right\}\right\rangle_0 .
$$
其展开系数非负。取周期一维坐标 $s\in\mathbb R/\mathbb Z$，$\sigma(s)$ 在 $[0,1/2)$ 取一，在 $[1/2,1)$ 取负一。则
$$
 \boxed{\quad
   \lim_{L\to\infty}L^{-1}\log Z_L(a,b)
      =\min_{u\in H^1(\mathbb R/\mathbb Z;\mathbb R)}
         \int_0^1\left[
              \frac\rho2|u'|^2+
                       m(a e^{-\sigma u}+b e^{\sigma u})\right] ds .
 \quad}                                                            \tag{1}
$$
特别地，两半各只用一种荷，$a>0,b=0$ 时，右端以 $x=ma$ 为自变量记作 $P_\rho(x)$。有
$$
 \boxed{\qquad
     P_\rho(x)=16\rho\kappa\tan(\kappa/4)-2\rho\kappa^2,\qquad
        \frac{2\rho\kappa^2}{\cos^2(\kappa/4)}=x,\qquad
                 0<\kappa<2\pi .
       \qquad}                                                      \tag{2}
$$
极限在 $a,b$ 的紧集上一致。这里的 $Z_L$ 直接在一个周期盒中读出，未先将此场周期重复后取体极限。公式将用于[首根相对角谱](angles.md)。

## 有限周期的场波系数

先说明[慢变场的变分式](../thermal/texture.md#结论)在单个周期盒上的基点系数。给定常数 $t>0$，$h=t/L^2$，齐次场 $h e_X$ 取向 $X$。对固定个整数频率 $p_i\in2\pi\mathbb Z$，$k_i=p_i e_1/L$，以及固定内坐标 $b_i$，记
$$
        S_i=\sum_x e^{\mathrm i k_i\cdot x}s_x^{b_i},\qquad
        C_j(h)=\frac{h^{j-1}}{V}\kappa_h(S_1,\ldots,S_j).
$$
对图中场 $h(e_X+g(x_1/L))$ 的系数，在 $g=0$ 按 $j$ 个标号的场波各求一次导数，$L^{-1}\log Z$ 的相应系数是 $t C_j$。则 $t C_j$ 收敛到
$$
   \underset{|n(s)|=1}{\operatorname{stat}}\int_0^1
                 [m t(e_X+g)\cdot n-\rho |n'|^2/2]\,ds              \tag{3}
$$
在 $n=e_X$ 附近的驻值的同一系数。常数项极限为 $mt$。这里用 $Z$ 表示有场配分除以无场配分，实向量的点积在复变元下双线性延拓。恒定方向的驻值解释同[变分式系数](../thermal/texture.md#变分式的系数)，用 $e_X$ 附近唯一光滑分支。三维泛函若只在第一坐标有场波，该分支在其余两坐标恒定。

为证系数收敛，取 $h_+=L^{-2+\theta}$，$\theta>0$ 可按所求最高阶数取得充分小。用 $h$ 从 $h_+$ 降到 $t/L^2$，上式中 $t$ 同时改成 $hL^2$。零阶由[有限场磁化估计 (5)](../thermal/finite.md#在有限图直接估谱导数)和 $|\partial_h\log Z|\le V$ 得到，在 $L^{-2-\theta}$ 以下花 $O(L^{-\theta})$。一阶由同一磁化估计给出。其余只看合计动量零的表。取 $a_x$ 为当前场的自旋均值，
$$
       B_j=\partial_{g_1}\cdots\partial_{g_j}
                       (2V)^{-1}\sum_x a_x\cdot a_x\big|_{g=0}.
$$
按[沿均值微分](../thermal/motion.md#单位长度给出的微分)的定义，第一次场波微分把上式变成 $V^{-1}\sum_x e^{\mathrm i k_1\cdot x}(\mathcal V a_x)^{b_1}$，故[有限尺寸式 (4)](../thermal/passage.md#单枚频带与均值方向)给出
$$
       |B_j|\le C L^{-1+O_j(\theta)+\epsilon}.
$$
在整段上 $M=\langle X_0\rangle_h=m+O(L^{-1+3\theta})$，所需的 $C_j$ 一致有界。后者直接用[锥管无零性](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)在场波参数的固定小圆盘上控制对数，实部上界 $C Vh$，再对数求导即可。

由平方的乘法法则，
$$
 B_j=M(h\partial_h-j+1)C_j+
        \frac12\sum_{\varnothing\ne I\subsetneq[j]}
                     \sum_b C(I,b) C(I^c,b),                        \tag{4}
$$
其中 $C(I,b)$ 为 $I$ 中各腿另加一枚抵消动量、分量为 $b$ 的系数。给定最高阶，反复分组所需的合计动量只有有限种，因为每次都只合并原表的标号，允许重复同阶的一腿分组。驻值系数除以 $hL^2$ 满足同一式，$M$ 换成 $m$，$B_j$ 换成零，由 $|mn|^2=m^2$ 即得。它们同样一致有界，因为缩放频率 $k_i/\sqrt h$ 有界。此处 (4) 对 $j=2$ 也可用，保留二次项即可。

在上端由[体量比较](../thermal/motion.md#体量与插值规则)和[场波系数 (2)](../thermal/texture.md#结论)，误差为 $O_\epsilon(L^{-1+\theta/2+\epsilon})$。确实 $L\sqrt{h_+}=L^{\theta/2}$，取定 $\theta$ 后有限周期和体量之差小于任意负幂。对 (4) 的有限个方程在 $\log h$ 上使用 Grönwall 不等式，因 $M$ 一致离零且右侧多项式在所用有界集上一致 Lipschitz，放大至多 $L^{C_j\theta}$。取 $\theta,\epsilon$ 足够小即证固定阶系数收敛。这里没有将无限体积的变分式越过有限尺寸尺度直接套用。

## 沿横场方向延拓

固定 $t>0$，先取实三角多项式 $f$，$|f|\le1$。在实场 $t L^{-2}X$ 上添 $\mathrm i t w L^{-2} f(x_1/L)Y$。按锥管无零性，$L^{-1}$ 乘对数配分比可从零全纯延拓到 $|\operatorname{Re}w|<1$。紧集上实部的上界一致，故为正规族。其在零点附近的唯一可能极限由上节给出。在 (3) 代入
$$
             n=(\cosh u,\mathrm i\sinh u,0,\ldots,0)
$$
即为
$$
        \min_u\int_0^1
          [\rho |u'|^2/2+m t(\cosh u-w f\sinh u)]\,ds
                                     \qquad(-1<w<1,\ w\text{ 实}).
                                                                    \tag{5}
$$
说明此处最小值的使用。近零解由隐函数定理给出，其余内坐标因对称性为零。上式对实 $u$ 的二阶变分在 $|w|<1$ 时一致正定，势的二阶导数至少 $m t(1-|w|)$。因此每个实 $w$ 有唯一最小点，且沿整段实解析。可在周期 $H^1$ 到其对偶上写 Euler 方程，利用一维 $H^1$ 嵌入连续函数及二阶变分同构。故 (5) 通过解析延拓与每一个正规子列极限相合。

将 $f$ 改为跳跃函数 $\sigma$，用其 Fejér 平均 $f_n$ 逼近。对实 $|w|<1$，对应的两类荷源系数均非负。记一般两张非负源 $p,q$ 的对数配分比为 $D(p,q)$。则
$$
     0\le D(p+d,q)-D(p,q)\le D(d,q)
                    \le 2\sqrt{\sum_i d_i\,\sum_j q_j}
                                     \qquad(d\ge0).                 \tag{6}
$$
中间用[同荷二阶微分非正](../response/thinning.md#单表比较)，从 $p$ 与从零沿同一射线积分。最右侧先按全局荷平衡将两张源反向缩放，再用 $|\zeta_i|\le1$。另一组同理。以逐点最大表为中介，(6) 给出两个 $L^{-1}\log Z$ 之差至多为 $C_t$ 乘 $f_n-\sigma$ 的格点平均绝对值的平方根。先令 $L$ 趋无穷再令 $n$ 增长，代价趋零。(5) 右侧也收敛，因为各最小点的 $H^1$ 范数一致有界。取 $t=a+b,\ w=(a-b)/t$，即得 (1) 的内部。

由 (6)，有限图结论关于 $a,b$ 直至零有一致的 $1/2$ 阶连续模。右端当 $b\downarrow0,\ a>0$ 时仍然收敛到边界最小值，两个半区各有相反符号的指数势，梯度范数有界时它们共同控制常数方向。也可直接用内部最小值不小于边界下确界，再代入任一固定的边界测试。完全无场时双方为零。对 $\beta$ 趋向有序内点的序列，所有上界和场波极限仍然成立，故有前述一致性。

## 半盒内的显式方程

令 $x=ma>0$。在 $b=0$，最小点唯一，满足 $u(s+1/2)=-u(s)$，$u(1/2-s)=u(s)$。故在 $[0,1/2]$ 解
$$
            -\rho u''=x e^{-u},\qquad
                  u(0)=u(1/2)=0 .
$$
令 $0<\kappa<2\pi$ 是 (2) 中唯一正解，则
$$
              u(s)=2\log\frac{\cos(\kappa(s-1/4))}
                                   {\cos(\kappa/4)}
$$
符合此式，按反号平移延伸即得周期解。两半上的被积函数各为 $4\rho\kappa^2\sec^2(\kappa(s-1/4))-2\rho\kappa^2$ 或其平移，积分给 (2)。还得到
$$
 \begin{aligned}
         P_\rho'(x)&=2\sin(\kappa/2)/\kappa,\\
         P_\rho(x)&=x-x^2/(96\rho)+O_\rho(x^3)
                                    &&(x\downarrow0),\\
         P_\rho(x)&\sim 8\sqrt{2\rho x} &&(x\to\infty).
 \end{aligned}
$$
