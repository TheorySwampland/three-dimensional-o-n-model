# 正底点后验在固定形状内的解析界与小球集中代价

**研究推导，待复核。** 取三维临界自由 XY 的一个伸缩不动磁聚点和一枚非平凡三次物理底荷。用[保球权](../fixed/weight.md)和[不变事件](../pulse/orbit.md)的 $\rho,u,u_z,\mathsf G,\mathcal I,\sigma$。在单位球 $B$ 上以
$$
        d\gamma(z)=\frac{d^3z}{\kappa(1-|z|^2)^3},\qquad
                         \kappa=|B|
$$
作双曲体积归一。取距原点的双曲距离 $2\operatorname{artanh}|z|$。令
$$
           Q_x(dz)=u_z(x)\,d^3z/\kappa
                        =q_x(z)\,d\gamma(z).
$$
因而 $q_x(z)=(1-|z|^2)^3 u_z(x)$。本页的 $q_x$ 只是位置密度。只在末节加入非零正调和输入。

## 结论

存在正的 $\mathcal I$ 可测函数 $L\ge1$，满足 $\int e^{c L}\,d\sigma\le C$，使 $\rho$ 几乎处处在球内有一份实解析版本的 $q_x$，且
$$
       \boxed{\quad
          \sup_{g\in\mathsf G}
            \left|\partial^\alpha_w\, q_x(gw)\big|_{w=0}\right|
                         \le C_\alpha L(x)^{3+|\alpha|}.
             \quad}                                                 \tag{1}
$$
特别
$$
  \boxed{\quad
      \sigma\left\{\sup_{z\in B} Q_x\big(B_{\rm hyp}(z,\epsilon)\big)
                                \ge b\right\}
               \le C\exp\!\left(-c b^{1/3}/\epsilon\right)
                      \quad(0<\epsilon,b<1).
        \quad}                                                      \tag{2}
$$
被测的事件保球群不变。常数在所述的三次正底荷上通用。此处的导数界对每一固定阶给出，未声称 $C_\alpha$ 作为阶数的函数有多项式界。

## 单份不变事件域上的解析半径

在除以 $W$ 的图中，$\|u\|_2=1$，$u_w=e^{w\cdot P}u$。对字 $I=(i_1,\ldots,i_n)$ 记 $P_I=P_{i_1}\cdots P_{i_n}$，空字为恒等。由[升一带的算子范数 (2)](../copy/cylinder.md#生成元)，
$$
                \|P_Iu\|_2\le (n+3)!/3! .
$$
取固定充分小的 $c_0>0$，例如 $1/12$。则
$$
         A=\sum_{n\ge0}\frac{c_0^n}{n!}
                     \sum_{|I|=n}|P_Iu|,\qquad
                   \int A^2\,d\rho\le C .
$$
在 $|w_j|<c_0$ 的复多圆盘上，$u_w(x)$ 的级数可逐角绝对读取，由 $A(x)$ 控制，实点时与原二阶向量相同。

用 $Tf=\int_{\mathsf G} U_g f\,dg$ 作群平均，$dg$ 从球心推到 $\gamma$。由[不变事件的换元 (3)](../pulse/casimir.md#延拓和紧性)，$M=(T A^2)^{1/2}$ 满足
$$
                        \int M^2 d\sigma\le C .
$$
固定几乎处处的 $x$，有 $\int_{\mathsf G}|U_g A(x)|^2dg=M(x)^2$。对几乎处处 $g$，由[标量底态的保球变换 (2)](../fixed/weight.md#积分与保测变换)，
$$
              q_x(g w)=(1-|w|^2)^3(U_g u_w)(x)                  \tag{3}
$$
在实小立方体的几乎处处成立。这只需 Fubini，用联合可测的群作用版本，或对级数各系数使用强连续的二阶作用。右侧在复多圆盘以 $1-\sum w_j^2$ 作延拓，由 $C U_g A(x)$ 上盖。

对任意 $g_0$，在 $g_0 K$ 内，$K$ 为一份固定的单位元紧邻域，能选到上述 $g$，使 $U_g A(x)\le C M(x)$。确实该区域的 Haar 体积固定，用二阶平均即可。邻域选成使 $g^{-1}g_0$ 都将零附近的一份更小复多圆盘送入 (3) 的多圆盘内。这由 Möbius 变换的有理式及单位元附近的连续性得到，半径与 $g_0$ 无关。故对某个固定 $d>0$，$q_x(g_0w)$ 在 $|w_j|<d$ 有由 $C M(x)$ 控制的全纯延拓。各实局部解析版本在重叠处一致，因它们在实开集几乎处处都代表原密度。可先取可数覆盖再将其它图拼入。由是得到全球的实解析版本。它处处非负，因为几乎处处非负。

## 用总积分一替代大系数

给 $q_x(g_0w)$ 选上述多圆盘的一个小固定比例实立方体 $[-d',d']^3$，将幂级数按各变量分别截到 $n$，得到多项式 $P$。由 Cauchy 上盖，
$$
       \sup_{[-d',d']^3}|q_x(g_0w)-P(w)|
                                          \le C M(x)2^{-n}.
$$
取 $n=\lceil C_1\log(2+M(x))\rceil+|\alpha|$，使右边至多一。由于 $\gamma$ 不变，$\int q_x d\gamma=1$，且 $q_x\ge0$，有 $\int_{[-d',d']^3}|P|\,dw\le C$。同时所需 $\alpha$ 阶导数在原点未被截断改变。

具体地令
$$
       R(\theta)=P\big((d'\sin\theta_j)_{j=1}^3\big)
                                           \prod_{j=1}^3\cos^2\theta_j .
$$
各次不超过 $n+2$。按正弦换元，三维环面上的绝对积分至多 $C$；一个余弦作雅可比，另一个只用绝对值至多一。故各 Fourier 系数均由常数上盖。在原点求任意固定阶导数，逐项估计得到
$$
                 |\partial^\alpha R(0)|
                              \le C_\alpha (n+2)^{3+|\alpha|}.
$$
除去余弦并在原点用反正弦换元，同一界对 $\partial^\alpha P(0)$ 成立。取 $L=1+\log(2+M)$ 即得 (1)，指数矩由 $M$ 的二阶界给出。

对于 (2)，用半径 $\epsilon\le1$ 的双曲球体积至多 $C\epsilon^3$，得
$$
            \sup_z Q_x(B_{\rm hyp}(z,\epsilon))
                                           \le C\epsilon^3 L(x)^3 .
$$
左端是保球不变函数，由位置密度等变且可取可数稠密球心。将 $L$ 的指数矩用于此式，即得 (2)。

## 任意位置点的高矩

群轨道上给定 $\mathcal I$ 后还有
$$
              T(u^p)\le (C L^3)^{p-1}\qquad (1\le p<\infty).
$$
确实 $u=q_x(0)\le C L^3$，$L$ 不变而 $Tu=1$。特别对 $u\,d\rho$ 下的非负随机变量 $u$，
$$
                  \int u\,\exp(c u^{1/3})\,d\rho\le C .             \tag{4}
$$
同式对任一 $\ell_g^3 u_{g0}$ 替换 $u$ 后成立，其中 $\ell_g=1-|g0|^2$。因为这是 $U_g u$，且 $\rho$ 保测。

## 读数在大球形状上的损失

在[两份后验](../pulse/counterpart.md#结论)中，$B_N\,d\rho$ 限于不变事件域的密度为 $m_N$。对任意 $A\ge1$，有
$$
 \begin{aligned}
  &\Pr_{B_N d\rho}
       \left\{\sup_z Q_x(B_{\rm hyp}(z,\epsilon))\ge b,\,
                                                   m_N\le A\right\}\\
  &\hspace{25mm}\le C A\exp(-c b^{1/3}/\epsilon).
 \end{aligned}                                                     \tag{5}
$$
例如对充分小的固定 $c_1>0$，在 $\epsilon\downarrow0$ 时，可以将 $b=1/2$ 且 $A=e^{c_1/\epsilon}$ 的这项一致排除。如果 $Q$ 在某个极限样本上是球内单点，沿该样本就须在越来越小的双曲尺度上通过 (5) 的大值部分。这里只给出必要代价，不排除该分支。实际 $m_N$ 本可在其自身概率下极大，不能把 $\sigma$ 下的固定指数矩直接当成 $m_N d\sigma$ 下的一致矩。
