# 磁二点、角流和应力的长波读数

**研究推导，待复核。** 取三维最近邻零场自由 XY 在 $\beta_\chi$ 的[方差单位全格距极限 W](../xy-cft/uniqueness.md#结论)，将每个实磁分量的二点系数定为一。记 $\Delta,C_J,C_T$ 为[同一场](joint.md)的 Ward 单位。Fourier 变换用 $e^{-ik\cdot x}$，正向变换不带 $2\pi$ 因子。以下应力二点扣除只指定真空核。

## 原格自旋

取 $q(x)=E[s_0^1s_x^1]$，$q_n=q(ne_1)$。令 $a>0,\ R=\lfloor1/a\rfloor$。由[磁二点渐近 (4)](../xy-cft/normalization.md#标度和指数)和[位置差商](../ward/flux/chart.md)，任意 $0<c<C<\infty$、任意固定多指标 $\alpha$ 上有
$$
 \sup_{c\le |ax|\le C}
  \left|\frac{a^{-|\alpha|}}{q_R}\nabla^\alpha q(x)
            -\left.\partial^\alpha |y|^{-2\Delta}\right|_{y=ax}\right|
                \longrightarrow0 .                                 \tag{1}
$$
$\nabla$ 取单位格差。特别 $q(x)=|\!x\!|^{-2\Delta}\ell(|x|)(1+o(1))$，$\ell(r)=r^{2\Delta}q_{\lfloor r\rfloor}$ 正且慢变。点积二点加倍。这里没有将 $\ell(r)$ 认作常数，纯幂振幅需要[格距微分的积分条件](../ising-ii/mesh.md)。每个 $q_n>0$，亦可取[两倍距离之比](measurement.md#自旋和角流)读出 $\Delta$。

还有无未知常数的长波版。在 Brillouin 区把 $\widehat q$ 先作周期分布，离开零频率有光滑密度，满足
$$
 \boxed{\qquad
      \frac{a^3}{q_R}\widehat q(ak)
       \longrightarrow
          2^{3-2\Delta}\pi^{3/2}
           \frac{\Gamma(3/2-\Delta)}{\Gamma(\Delta)}
                             |k|^{2\Delta-3}
      \quad\text{在 }C^\infty_{\rm loc}(\mathbb R^3\setminus\{0\}).
       \qquad}                                                       \tag{2}
$$
确实对光滑二幂环 $|x|\asymp l$，(1) 给 $|\nabla^\alpha q(x)|\le C_\alpha l^{-|\alpha|}q_l$。先对 $k$ 取 $m$ 阶导数，再在 $|k_i|\gtrsim |k|$ 处对 $x_i$ 作 $N$ 次格点分部求和。因 $|1-e^{iak_i}|\gtrsim a|k|$ 于 $ak\in[-\pi,\pi]^3$，这一环对左侧的贡献至多
$$
       C_{m,N}(al)^{3+m}(q_l/q_R)
                              (1+al|k|)^{-N} .
$$
$al\le1$ 时由[两侧幂 (1)](../xy-cft/aperture/kernel.md)可用 $q_l/q_R\le C(al)^{-3/2}$，原点格胞另估即可。$al\ge1$ 时比值有界，取 $N>3+m$。故近、远两尾都可一致去掉，中间由 (1) 作 Riemann 求和，得到 $|x|^{-2\Delta}$ 的分布 Fourier 变换在非零处的限制。常数由
$|x|^{-2\Delta}=\Gamma(\Delta)^{-1}\int_0^\infty t^{\Delta-1}e^{-t|x|^2}dt$
作 Gaussian 变换即得。相同分部求和在固定周期的非零频率处证明光滑。正定性给有限正谱测度，原点没有原子，因为空间平均的方差由 $q(x)\to0$ 可知趋零。

## 应力的横面平均

取[常数定标的固定六对张量](investigation.md#固定格点模板的实时间强收敛) $Z$，$a^{-3} Z\to T^E$。写 $Z_A=A:Z$，$A,C$ 为对称无迹矩阵，
$$
     K_{A,C}(x)=E[Z_A(0)Z_C(x)],\qquad
     L_{A,C}(y)=C_T |y|^{-6} A:(I_y C I_y),\quad
     I_y=1-2\widehat y\widehat y^{\mathsf T}.
$$
固定模板中心反演偶，故 $K$ 为偶函数。由[分离核和差商](unit.md)，$a^{-6}K(x)-L(ax)$ 在任意正距紧环上一致趋零，且 $|\nabla^\alpha K(x)|\le C_\alpha(1+|x|)^{-6-|\alpha|}$。这两项同样适用于任意两份满足上述分离极限的固定居中模板。令
$$
     P_k=1-\widehat k\widehat k^{\mathsf T},\qquad
     \Pi_k C=P_k C P_k-\tfrac12\operatorname{tr}(P_k C)P_k .
$$
按[横面积分][ising]的计算，在 $t\ne0$、$|e|=1$ 有
$$
        \int_{e^\perp} L_{A,C}(x+te)\,d^2x
                    =\frac{\pi C_T}{4|t|^4} A:\Pi_e C .             \tag{3}
$$

为验证，转到 $e=e_3$，取 $A=C$ 并分为绕轴的三个实正交类型。将角因子 $A:A-4|A n|^2+4(n^t A n)^2$ 以 $n=\widehat{x+te}$ 的方位角平均。写 $v=|n_3|$，横面极坐标的剩余权为 $2\pi C_T |t|^{-4} v^3\,dv$。在
$$
    D=\operatorname{diag}(1,-1,0),\quad
    (e_1 e_3^t+e_3e_1^t)/2,\quad
    N=\operatorname{diag}(-1/2,-1/2,1)
$$
上，三个平均依次是 $2v^4,\ 3v^2/2-2v^4,\ 3/2-9v^2+9v^4$。后两项按该权积分为零，第一项给 $\pi C_T/(2|t|^4)$。旋转正交性与极化即给 (3)。

置 $S_A(n)=\sum_{x\cdot e_3=n} K_{A,A}(x)$。以 $1/n$ 为格距对横面求和，六次界控制远尾，故
$$
     \frac{S_D(n)}{n^2 K_{D,D}(n e_3)}\to\frac\pi4,\qquad
              \frac{S_N(n)}{S_D(n)}\to0 .                           \tag{4}
$$
分母最终严格正，因为 $n^6 K_{D,D}(n e_3)\to2C_T$，$n^4 S_D(n)\to\pi C_T/2$。同一对角族同时乘任意非零固定因子也有 (4)。对半径一的键差族据此使用时只须相应投影非零。

## 两个局部扣除

固定光滑紧支测试 $h$，记
$$
      R_h(y)=\tfrac12(h(y)+h(-y))-h(0)
                           -\tfrac12 y^t D^2h(0)y .
$$
$K$ 的零阶和二阶绝对矩都有限。则
$$
           a^{-3}\sum_x K_{A,C}(x)R_h(ax)\longrightarrow
                           \int L_{A,C}(y)R_h(y)\,d^3y .             \tag{5}
$$
确实 $R_h=O(|y|^4)$ 于原点附近，在无穷远为 $O(1+|y|^2)$。近尾 $|ax|\le\epsilon$ 至多 $C\epsilon$，远尾 $|ax|\ge M\ge1$ 至多 $C/M$，中段直接取极限。对光滑紧支的联合测试 $F(y,y')$，逐个 $y$ 取 $h(z)=F(y,y+z)$ 后以格胞体积求和即得联合版本，误差界只用共同紧集和有限阶导数。两项扣除的系数分别为 $a^{-3}\widehat K(0)$ 和 $(2a)^{-1}\sum_x x_i x_j K(x)$，各自依赖微观模板。

取 $h(y)=e^{-ik\cdot y}$，同一估计及 (3) 给
$$
 \boxed{\quad
     \frac{\widehat K_{A,C}(ak)-\widehat K_{A,C}(0)
              +\frac{a^2}2\sum_x(k\cdot x)^2 K_{A,C}(x)}{a^3}
         \longrightarrow \frac{\pi^2 C_T}{24}|k|^3 A:\Pi_k C .
          \quad}                                                     \tag{6}
$$
在零频率两侧取零。因为 $\int_0^\infty(\cos t-1+t^2/2)t^{-4}dt=\pi/12$，两次分部积分后用 $\int_0^\infty(1-\cos t)t^{-2}dt=\pi/2$ 即得。收敛对 $k$ 的紧集一致，避开零时还可取任意固定阶频率导数。从三阶起的导数在远尾按 (2) 的光滑分环和格点分部求和处理，$|ax|\asymp u\ge1$ 的第 $m\ge3$ 阶导数每环至多 $C u^{m-3}(1+u|k|)^{-N}$。近尾在导数后仍由 Taylor 消去至四次，$m>4$ 时直接用 $u^m$。前三个阶数 $m=0,1,2$ 的远尾直接用绝对矩。

取 (6) 在 $2k$ 与 $k$ 的差，权分别为一和负四，即得不用单算二阶矩的公式
$$
   \frac{\widehat K_{A,C}(2ak)-4\widehat K_{A,C}(ak)
                                +3\widehat K_{A,C}(0)}{a^3}
           \longrightarrow\frac{\pi^2 C_T}{6}|k|^3 A:\Pi_k C .
                                                                    \tag{7}
$$
若把 $Z_A$ 换成一枚未除单位的固定 $X$，其分离极限为 $-L_X T(A)$，则 (5)–(7) 右端乘 $-L_X$。假设 $X$ 也关于中心反演偶。另一端同样可单独替换。于是 (7) 能用与已定标模板的交叉项读取有号投影，自相关时只读到平方。

## 正向键流的一个扣除

同一格距下按真实键中点取 Fourier 相位。置
$$
    Q_{ij}(k)=\sum_x e^{-ik\cdot(x+(e_j-e_i)/2)}
                         E[j_i(0)j_j(x)],\qquad
       \tau=\beta_\chi G(e_1),\quad G(x)=2q(x).
$$
由[原格流分离核](noether.md)，格点协方差的 $m$ 阶差分为 $O((1+|x|)^{-4-m})$，故上式绝对收敛。中心反演将两键均反向，按中点取相位后正弦部分为零。对 $j_i(0)$ 做[紧支角变分](../ising-iii/current.md#单流与全部磁阶的共同极限)，取逐格有界且截断半径趋于无穷的平面波 $e^{-ik\cdot x}$，由绝对收敛得
$$
         \sum_j Q_{ij}(k)\sin(k_j/2)=\tau\sin(k_i/2).
$$
令 $k$ 沿各坐标趋零得 $Q(0)=\tau I$。因此 [S21 的二流源扣除](insertion.md#多流的相位源)正是去掉这一常数。长波极限为
$$
    \boxed{\qquad
           a^{-1}\big(Q(ak)-\tau I\big)
                       \longrightarrow -\frac{\pi^2 C_J}{2}|k|P_k .
           \qquad}                                                  \tag{8}
$$
在零频率取零。和 (5) 同理，$\cos(k\cdot y)-1$ 在原点的二次消去及远处有界性足以配对四次核 $C_J I_y/|y|^4$。取 $e=\widehat k$，此核在 $e^\perp+te$ 上的二维积分为 $\pi C_J P_k/(2t^2)$，法向分量消失，直接作极坐标积分即可。于是 (8) 得证。紧集一致性和非零频率处的任意阶差商也由同一分环估计得到。这里横向符号为负，与纯相位源导数是整数流特征函数二阶导数的约定相容。

[ising]: https://github.com/TheorySwampland/research-atlas-cache/blob/cb5552ea1fdc63ee1d7e33581e3c5fee4f462329/problem/0013-three-dimensional-ising-limit/attempt/20261216-stress-observable/covariance.md
