# 在半球用匀强源作相对熵的参考态

**研究推导，待复核。** 取[三球面磁制备](prepare.md)的伸缩不动磁聚点。记磁维数为 $h$，$1/2<h<3/4$，$d=3-h$，$\nu=1/d$。以 $x_0=0$ 为赤道，在赤道上取 $x_1>0$ 的完整物理半球代数 $M$，也可取另一侧或只读磁网。以 $T\ge1$ 作大参数，$cT\le U\le CT$ 为常数体源，$\eta=\xi_U$，$F(U)$ 为[三球面压强](../hitting/sphere.md)。取实源
$$
    q=U+f,\qquad
    f=0\quad\text{在 }x_0^2+x_1^2>C^2 s^2,\qquad
                  |f|\le C T s,\qquad
    s=T^{-\alpha\nu},\quad 0.999<\alpha<1.
$$
源均关于 $x_0$ 反射对称。允许不连续。另可从 $q$ 中在 $|x_0|\le C T^{-M_0}$ 附近挖开赤道，即在这条带内改成任意模长不超过 $CT$ 的实源，保持反射，记为 $q_*$。$M_0$ 取充分大固定数。以下常数可依赖本场及所设几何。

## 结论

采用[半球算子](../hitting/hemisphere.md#赤道上的磁乘子和模角)
$$
                 B=2\pi\int_{S^2}(p_1)_+ X_0(p)\,dp .
$$
以 $R_M$ 记相对真空的相对熵。对 $\xi=\xi_q$ 或 $\xi_{q_*}$，有某个 $\delta>0$ 使
$$
 \boxed{\quad
       0\le D_M(\xi\Vert\eta)
          = R_M(\xi)-U\langle\xi,B\xi\rangle+F(U)
          \le C T^{-\delta}.
                   \quad}                                           \tag{1}
$$
两侧分别成立，另一侧把 $(p_1)_+$ 改为 $(-p_1)_+$。因此对可用[单侧应力公式 (2)](charge.md#结论)的 $\xi$，
$$
        \Delta S_M(\xi)
            = (A_M-U B)[\xi]+F(U)+O(T^{-\delta}).                  \tag{2}
$$
此处对不留空带的向量仅使用 (1)，(2) 在有正宽空带的向量上即可使用。要进一步认同为只依赖 $U$ 的数，还须估计一侧应力减磁乘子的变化。

## 先换参考态

说明 (1) 的等号对任意有界实源制备成立。此节所有极限先固定 $T$。写 $B_j$ 为把 $B$ 的数值截在 $[-j,j]$，$\eta_j=\Omega_{U B_j}$ 表[有界模扰动](../hitting/araki.md#单个有界扰动)的归一向量，$Z_\zeta(V)$ 表参考向量 $\zeta$ 所给的扰动配分。由[半球公式 (5)、(6)](../hitting/hemisphere.md#有界扰动再取极限)，$\eta_j\to\eta$，$\eta$ 循环分离，$\log Z_\Omega(U B_j)\to F(U)$。任一固定有界源制备 $\xi$ 的 $R_M(\xi)$ 有限，由[球帽外制备 (1)](prepare.md#结论)，且 $B$ 的全部固定阶绝对矩也有限，直接在欧氏球面上按零场指数矩读出。

使用有界实扰动的变分式
$$
         D_M(\xi\Vert\zeta)
             =\sup_{V=V^*\in M}
                   [\langle \xi,V\xi\rangle-\log Z_\zeta(V)].
                                                                    \tag{3}
$$
$\zeta$ 循环分离。上界是[有界扰动 (1)](../hitting/araki.md#单个有界扰动)。反向可先取[同时逼近相对熵的有限输出](../cofinal/effect.md#同时实现有限张状态表) $\Phi$ 以及其矩阵上任意有界自伴 $v$。以 $V=\Phi(v)$ 代入，$\log Z_\zeta(\Phi(v))$ 不超过矩阵态 $\omega_\zeta\Phi$ 对 $v$ 的对数配分。确实前者是全部正规态上 $\rho(\Phi(v))-D_M(\rho\Vert\zeta)$ 的上确界，对每一态用相对熵的数据处理即得。矩阵上用普通相对熵变分式，允许加正则化再取极限，得 (3)。

按[改变参考态 (6)](../hitting/araki.md#改变参考态)的配分等式，在 (3) 的上确界中把测试平移 $U B_j$，得
$$
        D_M(\xi\Vert\eta_j)
                =R_M(\xi)-U\langle\xi,B_j\xi\rangle
                                        +\log Z_\Omega(U B_j).
$$
送 $j\to\infty$ 以正规态下半连续得 (1) 等号中的 $\le$。反向对任意固定 $V=V^*$，用测试 $V-U B_m$。由[参考态的配分连续性 (7)](../hitting/araki.md#改变参考态)，
$$
 \begin{aligned}
      Z_\eta(V-U B_m)
         &=e^{-F(U)}\lim_{j\to\infty}
                            Z_\Omega(U(B_j-B_m)+V),\\
      \lim_{m\to\infty}Z_\eta(V-U B_m)&=e^{-F(U)}Z_\Omega(V).
 \end{aligned}
$$
确实 $Z_\Omega(U(B_j-B_m))\to1$，相应归一向量趋于真空，对 $j\ge m\to\infty$ 同时成立，因为[角积分 (5)](../hitting/hemisphere.md#有界扰动再取极限)中的差截断受原磁迹绝对值控制并趋零。对这个参考再加 $V$，按同一配分连续性即可。在 (3) 中送 $m$ 再取 $V$ 的上确界即得等号。

## 带背景的模角制备

沿用[第一段空角的乘积](prepare.md#带第一段空角的有界乘积)的 $x_u(p)$、$B_u(g)$、$0\le u\le1/2$。背景 $\eta$ 现在已为强场态。以
$$
      W_0=\widehat X(U\mathbf1_{x_0>0}),\qquad
      [H]_0=e^{-F(U)/2}[e^{W_0}H],\qquad
      m_\eta(v)=\sup_{Y\in M',\,\|Y\|\le1}|\langle v,Y\eta\rangle| .
$$

若 $0\le u_1<\cdots<u_n\le1/2$，$X_i$ 是相应 $B_0(g_i)$ 的有界连续函数，用 $X_{i,u_i}$ 表球上转到所给角的变量，则对任一单位向量 $v$ 有
$$
       \left|\left\langle v,
                   \left[\prod_i X_{i,u_i}\right]_0\right\rangle\right|
                   \le m_\eta(v)^{2u_1}\prod_i\|X_i\| .             \tag{4}
$$
下面先在 $U B_j$ 截幅背景下证明。记
$K=\log\Delta_{M,\Omega}$，$K_j=K+U B_j$，$\Delta_j=\Delta_{M,\eta_j}$。对 $a_i=u_i-u_{i-1}$，$u_0=0$，
$$
 \begin{aligned}
     &\Delta_j^{a_1}X_1\cdots\Delta_j^{a_n} X_n\eta_j\\
     &\qquad =
       Z_\Omega(U B_j)^{-1/2}
          e^{a_1K_j}X_1\cdots e^{a_nK_j}X_n
                                    e^{(1/2-u_n)K_j}\Omega .
 \end{aligned}                                                       \tag{5}
$$
右侧可直接按各间隔的有序展开理解。确实令 $a_i$ 同乘复参数 $z$，末指数相应改成 $1/2-z u_n$。在虚轴上等式由 $K_j$ 为未归一相对模对数得到，因而 $e^{it K_j}$ 在 $M$ 上的共轭正是 $\Delta_j^{it}$ 的共轭，见[有界扰动 (3) 后](../hitting/araki.md#单个有界扰动)。右侧各因子以[有序展开 (2)](../hitting/araki.md#单个有界扰动)给出，合并全部间隙后总实部恰为 $1/2$，各间隙实部非负，故该级数在 $0\le\Re z\le1$ 的紧集绝对一致收敛。
每项沿该带解析，可先将全部磁乘子及扰动取模群的整解析平均，再用[单纯形的三线逼近](../hitting/araki.md#单个有界扰动)在紧段撤平均。该逼近在实部和恰为 $1/2$ 的面上也成立，因只需该面的顶点收敛。在虚轴上末项的展开使用原有界扰动单个向量的解析延拓，其余纯虚时间因子直接用有界扰动 Dyson 级数。故由虚轴连续边值唯一性得到 (5)。

右侧在 $z=1$ 的展开按实际模角读取，每一角插入 $X_{i,u_i}$，其余间隔插入 $U B_j$。把同一间隔内的有序积分相加，正给
$$
        Z_\Omega(U B_j)^{-1/2}
          \left[\exp\!\left(U\int_0^{1/2}[B_u(1)]_j\,du\right)
                                       \prod_i X_{i,u_i}\right].
$$
此处 $[b]_j$ 为截幅。左侧用[首个顶点的增益 (3)](prepare.md#带第一段空角的有界乘积)，只把真空改为 $\eta_j$。最后送 $j\to\infty$，$m_{\eta_j}$ 在单位球上一致收敛，右侧的磁积分由共同指数矩传递，得 (4)。

## 角向磁迹的大小

以下先取未挖空带的 $q$，置
$$
          \lambda=T^\nu s,\qquad L_0=1+\lambda^3,\qquad
          \varepsilon=T s^{(7-2h)/2}
                              =\lambda^{3-h}s^{1/2}.
$$
记 $E_0$ 为整个三球面上常数源 $U$ 加权的期望，按压强归一化。令
$$
       Z_u=B_u(f(x_u(\cdot))),\qquad
       W=\int_0^{1/2} Z_u\,du
            =\widehat X(f\mathbf1_{x_0>0}).
$$
每个 $Z_u$ 的绝对窗在 $p_1\le Cs$，点权至多 $C T s^2$。故正部和负部的各自磁插入在 $E_0$ 下均值至多 $C L_0$，零场方差至多 $C\varepsilon^2$。第一点由[匀强源下的单点均值](../hitting/sphere.md#用球面齐次性固定一枚点)，上界为 $C T^{1+h\nu}s^3=C\lambda^3$。第二点因为沿窄条的一枚固定点对另一点的弦距核 $|p-p'|^{-2h}$ 积分至多 $C s^{2-2h}$。距离小于 $s$ 用整盘积分，其外用宽 $Cs$ 的条及 $2h>1$。再乘条面积、窗权平方即得。常数可依赖所固定的 $h$。

由[正场响应的非负性和上盖](../../lee/response.md#正场与分离源)，对 $a\ge0$，
$$
                   E_0 e^{a|Z_u|}
                      \le 2\exp(C a L_0+C a^2\varepsilon^2).
                                                                    \tag{6}
$$
确实指数展开后对 $e^{\pm a Z_u}$ 逐项改用绝对窗，因非负场下全部第一色点矩非负。再对非负增量用对数配分的一阶导数和零场二阶矩上盖。这些计算可先把磁迹改为厚层，按[球迹的指数矩传递](../hitting/pulse.md#一串等距球面)取极限。

记 $\bar W=W-E_0 W$。对 $-8\le t\le8$ 有
$$
             0\le\log E_0 e^{t\bar W}\le C t^2\varepsilon^2 .
                                                                    \tag{7}
$$
同一界适用于只在部分角区间积分并减其均值，也适用于 $W$ 与其赤道镜像之和减均值。确实所加体源满足 $|f|\le C T s$，故在这段实参数上总场仍为正。二阶导数取当前背景的纵向连通二点，按上述正场不等式逐点改成零场二点及绝对窗即可。绝对窗的零场二阶范数由各角的二阶上盖相加至多 $C\varepsilon$。

令 $N=\log\|[e^{\bar W}]_0\|$。由 (7) 有 $0\le N\le C\varepsilon^2$。赤道反射和 Cauchy 给 $\|[H]_0\|\le (E_0|H|^2)^{1/2}$，故
$$
       \xi_q=[e^{\bar W-N}]_0,\qquad
               \|\xi_q-\eta\|\le C\varepsilon .                    \tag{8}
$$
最后一步只需 $E_0(e^{\bar W}-1)^2\le E_0 e^{2\bar W}-1$。

## 归一后只按小扰动制备

取 $0<b<1/8$。在 $\bar W$ 先只保留 $b\le u\le1/2$ 的积分，各角仍减去自己的 $E_0$ 均值。由 (6)，所去掉部分的四阶范数至多 $C L_0 b$。指数前后用 (7) 的四阶界，所以在 (8) 中的向量误差至多 $C L_0 b$。保留同一个 $N$。

再将余下各 $Z_u-E_0 Z_u$ 截在 $[-l,l]$，其中
$$
                    l=C_1(L_0+\sqrt{\log(1/b)}).
$$
截去后各变化的四阶范数至多 $C e^{-c l^2}$，因为 (6) 在超过 $C L_0$ 后有次高斯尾，$\varepsilon\le1$。截幅后积分的指数四阶范数至多 $C e^{C L_0}$，直接用 (6) 与角 Jensen，故 $C_1$ 足够大时，向量误差至多 $b^2$。

按 (4) 对这个截幅后的指数按次序展开，每次对单位 $v$ 的配对至多 $e^{l/2}m_\eta(v)^{2b}$。沿用[对偶分离 (5)](prepare.md#将两种误差相交)，存在 $Y_b\in M'$ 满足
$$
       \|\xi_q-Y_b\eta\|\le C L_0 b,\qquad
            \log_+\|Y_b\|\le C b^{-1}(L_0+\log(1/b)).
$$
对整数 $k>8L_0$，取 $b=L_0/k$，其余 $k$ 以零算子作制备。得
$$
      \|Y_k\|\le e^{C k^{3/2}},\qquad
                   \|\xi_q-Y_k\eta\|\le C L_0^2/k .                 \tag{9}
$$
同一条件对 $\eta$ 自己用单位算子满足。

应用[略弱制备的两态界 (3a)](../secant/branch.md#略弱的制备)，在该文只取相对熵，参考真空换成 $\eta$。所需输入只是在 $M$ 上未归一的 $Y\eta$ 态被 $\|Y\|^2$ 倍 $\eta$ 态支配，故该证明逐字保留。以 $a=3/2$、$B=C L_0^2$ 代入，并用 (8)、(9)，
$$
              D_M(\xi_q\Vert\eta)
                          \le C L_0^3\varepsilon^{1/4}
                          \le C T^{-\delta}.
$$
右侧幂以 $\nu$ 为单位至多为
$(9+3/4)(1-\alpha)-\alpha/8<0$。至此得到不挖赤道时的 (1)。

## 留下赤道空带

若 $g=q_*-q$，则 $|g|\le CT$，支撑在 $|x_0|\le C T^{-M_0}$ 上。$\widehat X(g\mathbf1_{x_0>0})$ 的零场次高斯参数至多 $C T^{1-M_0}$，先沿等 $x_0$ 切片，再用每一份二维球面的可积二点核即可。按[删去一段时的倾斜尾](prepare.md#对同一个切口的两种近似)，
$$
                       \|\xi_q-\xi_{q_*}\|\le C T^{2-M_0}.
$$
具体用 $q$ 作旧背景，指数变化在旧背景下的二阶范数至多上述量级，先保留旧配分归一，再按三角不等式换回新归一。故 $M_0$ 充分大时，[有界源的信息连续性 (2)](prepare.md#结论)使相对真空的 $R_M$ 变化小于任一预给定的负幂。两制备上 $\|B\xi\|\le CT$，仍用倾斜次高斯尾，因而 $U B$ 的期望变化也可取同一量级。由 (1) 的等号即证有空带时的上界。

特别，[球帽的细管源 (1)](../hitting/localize.md#结论)的 $U=T(\sin r)^d$，$r$ 在 $(0,\pi)$ 的固定紧段。该文的 $\lambda(z)^d-\lambda(0)^d=O(|z|)$，因此细管内的 $f$ 符合所需上盖。两侧的 (2) 同时适用，可按[纯态单片差](sphere.md#只有碰到边缘的窗口需要计费)取它们的算术平均。平均时分别使用本侧的 $B$ 和相对熵，符号均为单侧应力**减去** $U B$。
