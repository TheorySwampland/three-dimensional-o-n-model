# 零集附近的弱原函数误差严格高于一次

**局部引理，待复核。** C186 用 [C185](radial.md#结论) 的限制解析 $f$、$p=|f|$ 和零集 $Z$。设实 $C^1$ 一形式 $\alpha$ 在较大球满足
$$
                     |\alpha|+|\mathrm d\alpha|\le C p .            \tag{1}
$$
不要求 $\alpha$ 本身可定义。取 $K$ 内部的一个零点，以下在其小邻域作结论。若 $f$ 恒零，取原函数为零。

## 结论

有局部 Lipschitz 函数 $U$ 和 $\delta>0$，使 $U|_Z=0$，并且
$$
 \boxed{\begin{aligned}
      |U(x)|&\le C p(x)^{1+\delta},\\
    \left|U(y)-U(x)-\int_{\gamma}\alpha\right|
                    &\le C\int_\gamma p^{1+\delta}\,d\ell
 \end{aligned}}                                                     \tag{2}
$$
对小邻域中连接 $x,y$ 的每条可求长路 $\gamma$ 均成立。特别可用直线段。和[以原点作一次收缩](../arrival/select.md#解析配对给长度)相比，这里即使 $p$ 比到所选基点距离的任意幂都小，仍保留对 $p$ 的严格幂余量。

## 备好各层内以可变零点为底的路径

用 [Valette 定理 5.5、注 5.6 及命题 5.8](https://arxiv.org/pdf/2110.05759#page=24) 对参数 $z\in Z$ 取以下三个可定义子族的共同环境平凡化，
$$
   \{(v,f(z+v)):|v|\le\tau_0\},\qquad
                  \{(v,0):v\in\mathbb R^r\},\qquad \{0\}.
$$
$\tau_0$ 如 C185，$r$ 为底空间维数。把相应的参数片加入该页的分层要求。对每一参考纤维，按 [Valette 的定理 3.4.1 及注 3.4.2](https://guillaume-valette.u.matinf.uj.edu.pl/images/articles/subanalytic.pdf#page=102) 作共同径向收缩。参考收缩在空间变量上一致 Lipschitz，时间参数 $s\in[0,1]$ 的速度至多为初始模的常数倍。从零点到恒等，保持上述图与零平面。由平凡化共轭并投回原坐标，如[法向收缩](../relative/finite.md#法向收缩)所述。

具体地，记
$$
 r_j(x)=\operatorname{dist}(x,Z_j),\qquad
                  t_j(x)=\min(1,\operatorname{dist}(x,Z_{j+1})).
$$
在本节固定 $j$，简写 $r'=r_j(x)$，$t'=t_j(x)>0$。当 $r'\le c (t')^N$ 且 $N$ 充分大、$c$ 充分小时，距 $x$ 最近的 $z\in Z_j$ 唯一且在 $S_j$，最近点投影局部 Lipschitz。确实 $Z_j$ 离 $Z_{j+1}$ 至少 $t'/2$ 的部分是光滑层内紧集，通常欧氏管状邻域有共同正半径。可取半径还保证该投影的局部导数至多二，按最近点条件和导数条件的可定义性及 [C185 的门槛](radial.md#将门槛放到各层上)，半径下界为 $c (t')^{N_1}$。选择 $N>N_1$ 即可。此处 $z$ 落在哪个分支在局部不变。

在 $z$ 的图中对 $(x-z,f(x))$ 作上述收缩，记移回 $z$ 的底点路径为 $R_s(x)$。有共同有限 $A$ 使
$$
 \begin{aligned}
 R_0(x)&=z,\qquad R_1(x)=x,\\
 |\partial_sR_s(x)|&\le C(t')^{-A}r',\qquad
                   \operatorname{Lip}_{\rm loc}(R_s,x)\le C(t')^{-A},\\
                 p(R_s(x))&\le C(t')^{-A}p(x).                    \tag{3}
 \end{aligned}
$$
说明常数。对各层离前沿至少 $t'/4$ 的紧部，在环境的固定紧球内，两向平凡化对参数和空间的共同 Lipschitz 常数按可定义上确界至多 $C(t')^{-A_1}$。可分别对一个方向及其逆用定理的联合版本，或者对逆族再用命题 5.7 细分参数片。固定点零使参考纤维中的起始距离至多 $C(t')^{-A_1}r'$，故随 $N$ 增大可保证共轭操作始终在所用固定球内。初始速度和局部 Lipschitz 同样只多固定个常数的乘积。将 $(x-z,f(x))$ 和 $(x-z,0)$ 同时收缩，后者落在零平面，得到最后一行。$A$ 独立于随后增大的 $N$。在 $p(x)=0$ 时整条路均为零点。

## 一层附近的局部原函数

定义
$$
        U_j(x)=\int_0^1\alpha(R_s(x))[\partial_s R_s(x)]\,ds.
$$
它在所有 $p=0$ 的定义点为零。用点态误差记号
$$
      \mathfrak d(H;x)=\limsup_{x'\to x}
             \frac{|H(x')-H(x)-\alpha(x)[x'-x]|}{|x'-x|}.
$$
只要 $H$ 局部 Lipschitz，点态上盖 $\mathfrak d(H;x)\le h(x)$ 即给任意可求长路上对应的积分误差，沿弧长参数逐点使用微分即可，无须假设路避开不可微点。

按[运动线段计算 (6)](../isolation/weighted.md#同时收缩)，用直线段连接 $R_s(x)$ 和 $R_s(x')$。底边在两枚零点之间，其积分为 $O_{x}(|x'-x|^2)$，由 $\alpha$ 在底点为零即够。沿两条竖边有 (3)，带的横向宽度至多 $C(t')^{-A}|x'-x|$。在整个带上用 (1) 及 $p$ 的 Lipschitz 性，令 $x'\to x$，得
$$
 |U_j(x)|+\mathfrak d(U_j;x)
                 \le C (t')^{-3A}r'\,p(x).
$$
同一计算给局部 Lipschitz 性。指数可增大一次以覆盖所有层。取固定 $N>6A+2$，同时满足上述管状及 C185 的短路门槛。缩 $c$ 后，凡
$$
                  r_j(x)<10c\,t_j(x)^N,\qquad t_j(x)>0              \tag{4}
$$
均有
$$
            |U_j(x)|+\mathfrak d(U_j;x)\le C\,p(x)r_j(x)^{1/2}.      \tag{5}
$$

## 从小维层往外拼接

按 $j=m,m-1,\ldots,0$ 递降，构造 $H_j$ 在 $Z_j$ 的一份开邻域内，局部 Lipschitz，凡 $p=0$ 均取零，并有
$$
               |H_j(x)|+\mathfrak d(H_j;x)
                        \le C p(x) r_j(x)^{\delta_j},
                    \qquad \delta_j>0.                             \tag{6}
$$
在末层取 $U_m$ 即可。假定已有 $H_{j+1}$。令 $\chi$ 在 $[0,1]$ 为一，在参数不小于二时为零，取光滑截断，在 $t'>0$ 处写
$$
        \lambda(x)=\chi\big(r'/(c(t')^N)\big),\qquad
               H_j=\lambda U_j+(1-\lambda)H_{j+1}.
$$
$t'=0$ 处取零。只在相应权非零时使用各函数。只要 $r'$ 充分小，$1-\lambda\ne0$ 就有 $t'\le C (r')^{1/N}$，所以确在 $H_{j+1}$ 的定义域内。由 (5) 及归纳假设立得值上盖，$\delta_j=\min(1/2,\delta_{j+1}/N)$ 即可。在 $r'=0$ 处，$p(x')\le C r_j(x')$ 给出可微且导数为零。余下的点态误差只须看过渡带
$$
                     c(t')^N\le r'\le2c(t')^N ,
$$
此处 $\operatorname{Lip}_{\rm loc}(\lambda,x)\le C/r'$。

取 $Z_j$ 的最近点 $z$。用 [C185](radial.md#结论) 的短路从 $x$ 到某个零点，留在 $\overline B(z,r')$，高度 $p\le p(x)$，长度至多 $C r'$。全路距 $Z_j$ 至多 $r'$，$t_j$ 与 $t'$ 之差至多 $2r'$。取共同 $c$ 足够小，使全路满足 (4) 并在 $H_{j+1}$ 的定义域中。两份函数在路终点取零。沿路将两份点态误差积分，真实一形式的积分相消，于是
$$
         |U_j(x)-H_{j+1}(x)|
           \le C r' p(x)\big((r')^{1/2}+(t')^{\delta_{j+1}}\big)
           \le C r' p(x) (r')^{\delta_j}.                           \tag{7}
$$
故权的导数只消耗这一份 $r'$，仍得 (6)。这一步若仅用长度为 $C(t')^{-A}r'$ 的共轭收缩路，未必有正幂剩余。以上估计在 $Z_j$ 外给出局部 Lipschitz 及共同有界的点态上盖，在 $Z_j$ 上有零导数。由沿线段的一维上导数不等式，整个邻域局部 Lipschitz。归纳完成。

对 $H_0$ 在 $K$ 内部缩邻域，按[到零层的短路 (1)](../arrival/resolve.md#在一份图内先到零层)有 $r_0(x)\le C p(x)^\theta$，$\theta>0$。代入 (6) 并取 $\delta=\theta\delta_0$ 即为 (2)。
