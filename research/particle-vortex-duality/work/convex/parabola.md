# 磁源一次与热源二次的共同极限

**研究定理，推导待复核。** 原 GG 齐次处方，固定任意实质量 $t$。用[有向全周期压强](directional.md#结论) $p(t,H,U)$，记 $p(t,H)=p(t,H,0)=P(t)+G(t,H)$。$U$ 为只读热场 $T$ 的任意实 Lipschitz 柱函数，可线性增长，也可取[连续局部作用](survey.md#连续局部作用)允许的热场函数。$T$ 始终使用同一个无源加法中心。所有 $H\in\mathbb R^3$ 都用真实磁通周期，单位 $2\pi$。

## 联合放大的不等式

对每个整数 $k\ge1$ 有
$$
 \boxed{\quad
    p(t+k^2u,kH,k^2U)-P(t)
                  \ge k^2\big[p(t+u,H,U)-P(t)\big].
         \quad}                                                     \tag{1}
$$
事实上在原环面质量 $t$ 处，置 $Z$ 为增加 $u$ 和有向作用 $U$ 所给的指数，含中心校正。$Z$ 只依赖全体最细格模长 $\rho$。置 $X$ 为恒源 $H$ 的磁指数，$M_\rho(a)=E_t[e^{a X}\mid\rho]$。按[双副本和差式](../gauge/duplicate.md#和差核)在两份完全相同的固定模长上使用[整数增幅 (2)](../guard/moderate.md#整数增幅)，有 $M_\rho(k)\ge M_\rho(1)^{k^2}$。因此
$$
         E_t e^{k^2 Z+k X}
           \ge E_t (e^Z M_\rho(1))^{k^2}
           \ge (E_t e^{Z+X})^{k^2} .
$$
取对数除以物理体积，按先热力学后去格距的次序得 (1)。这是对原真实周期和的比较。没有要求加 $U$ 后的模长边缘保持正相关，也没有把给定模长的角积分当作独立各盒的乘积。

## 联合极限

对任意 $u,H,U$ 及其任一固定有限维参数族，
$$
 \begin{aligned}
       F_a(u,H,U)&=a^{-2}[p(t+a^2u,aH,a^2U)-P(t)],\\
       \boxed{\quad\Gamma_t(u,H,U)
          =\lim_{a\downarrow0}F_a(u,H,U)
          =\inf_{a>0} F_a(u,H,U) .\quad}                            \tag{2}
 \end{aligned}
$$
收敛在有限维参数紧集上一致。$\Gamma_t$ 联合凸，磁变量偶，且
$$
        \Gamma_t(c^2u,cH,c^2U)=c^2\Gamma_t(u,H,U)
                          \qquad(c>0).
$$

确实令 $\mathcal K_0=\mathcal K(t,0,0)$。其中每个磁均值为零。由[经验率的变分式](affine.md#恒源与指定密度)有
$$
          F_a(u,H,U)\ge \max_{\mu\in\mathcal K_0}
                                     \{u r_\mu+\mu[U]\}.
$$
另一方面 $F_a\le F_{ka}$，故 $0<a<1$ 取 $k=\lceil 1/a\rceil$ 即有关于参数紧集的共同上界。由凸性，各 $F_a$ 在更小紧集等度 Lipschitz。对任意 $b>0$，$a\downarrow0$ 取 $k=\lfloor b/a\rfloor$，得 $\limsup F_a\le F_b$。用共同连续性即证 (2)。

## 热密度截面

先取 $U=0$，记 $r_\pm=P'_\pm(t)$，$\sigma(t)=c_e^2 w_{t+}$，$|n|=1$。对 $r\in[r_-,r_+]$ 置
$$
     \lambda_t(r)=2\inf_{u\in\mathbb R}
                          \big\{\Gamma_t(u,n,0)-ur\big\}.
$$
按旋转对称不依赖 $n$。有
$$
    \boxed{\quad
         \Gamma_t(u,H,0)=
           \max_{r_-\le r\le r_+}
                 \left\{ur+\tfrac12\lambda_t(r)|H|^2\right\}.
         \quad}                                                     \tag{3}
$$
$\lambda_t$ 连续、凹、不减，且
$$
          c_e^2 w_{t-}\le\lambda_t(r_-)\le\lambda_t(r)
                          \le\lambda_t(r_+)=\sigma(t) .             \tag{4}
$$
在 $P$ 可微或两端 Maxwell 留数相同的质量，这已给出完整的 (3)。在一般折点只据此得下界，特别 $\lambda_t$ 至少为两端真实留数乘 $c_e^2$ 的直线插值。

证明如下。令 $f(u)=\Gamma_t(u,n,0)$。在右半轴，
$$
                     f(u)=r_+u+\sigma(t)/2 .
$$
因为 $G(t+a^2u,a n)/a^2$ 由质量序夹在 $t$ 和 $t+\delta$ 的对应商之间，用[精确二次项及右连续性](../guard/equality.md#结论)即得。对 $u<0$，
$$
       r_-u+c_e^2w_{t-}/2\le f(u)\le r_-u+\sigma(t)/2 ,
$$
上界仍由质量序，下界用[左端真实真空的支撑式](joint.md#联合支撑式)。
故有限凸函数 $f$ 只有 $[r_-,r_+]$ 内的支撑斜率。用一元支撑直线和 (2) 的齐次性得 (3)，$H=0$ 时直接用 $P$ 的单侧导数。$\lambda_t$ 是仿射函数的下确界，有限凹且上半连续，在两个端点也由凹性得连续。求下确界只需 $u\le0$，故不减，(4) 亦得证。

特别令 $t_a=t+a^2u_a$，$u_a\to u$，按[质量移动后的真实压强](constant.md#结论)有
$$
       \lim_{a\downarrow0}a^{-2}G(t_a,aH)
             =\Gamma_t(u,H,0)-\max(r_-u,r_+u).
                                                                    \tag{5}
$$
对于 $u\ge0$，右端恒为 $\sigma(t)|H|^2/2$。对 $u<0$，随 $u$ 不减且凸，从 $u\to-\infty$ 时的 $\lambda_t(r_-)|H|^2/2$ 升至 $u=0$ 的右端数值。前者在 $H\ne0$ 时直接由下确界和齐次性得出。这里的左端取法不同于先固定较低质量再送源的取法，未认定 $\lambda_t(r_-)=c_e^2w_{t-}$。

## 切态的选取

令 $a\downarrow0$，$(u_a,H_a)\to(u,H)$。在 $(t+a^2u_a,aH_a)$ 取任意切态 $\mu_a$，则
$$
             (r_{\mu_a}, B_{\mu_a}/a)
                        \in\partial_{u,H} F_a(u_a,H_a,0).
$$
因而两份读数有界，每个聚点都满足
$$
   \boxed{\quad
         (r,B)=\big(r,\lambda_t(r)H\big),\qquad
         r\in\arg\max_{[r_-,r_+]}
                    \{u r+\tfrac12\lambda_t(r)|H|^2\} .
             \quad}                                                \tag{6}
$$
这是凸函数局部一致收敛的次梯度夹逼。具体在 (3) 中取方向导数得到极大点处梯度的凸包。如果 $H\ne0$，全部极大点构成区间，$\lambda_t$ 在其上仿射，故该凸包就是 (6) 所写集合。$H=0$ 时第二坐标为零，也成立。

反向，(6) 每一点均可沿趋向该参数的 $(u_a,H_a)$ 实现。事实上在变参数 $y$ 上极小化
$$
           F_a(y,0)-(r,B)\cdot y+\tfrac12|y-(u,H)|^2 .
$$
由共同仿射下界可将极小点限制在固定紧集，极限的唯一极小点为 $(u,H)$，故原极小点趋于它。用极小点的次梯度条件及[真实切态的斜率公式](selection.md#导数公式)即可得到所需序列。这里不声称沿完全不动的 $(u,H)$ 也能取遍整个区间。

当 $u>0$，(6) 只能取 $r=r_+$。原切态在 $\mathcal M$ 的所有聚点均属 $\mathcal K_0$，因变动质量和磁源可在基线按[线性局部读数](survey.md#物理约束及归一)实现，变分式的近极大点落在同一紧子水平集。由[零源端点刚性](selection.md#可微点与热端点)，整份局部联合律遂趋于 $t+$ 真空。若 $r_-=r_+$，对全部 $u$ 也有同一结论。$u=0,H\ne0$ 时可能的热密度正是 $\lambda_t$ 取最大值的区间，此处允许 $o(a^2)$ 的质量修正及 $o(a)$ 的磁源修正。
